#!/usr/bin/env python3
"""Export the supplemental CSVs for the pooled seven-sector CMS manuscript."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "data/results/cms-all-sectors"
SUPPLEMENTS = ROOT / "article_cms/supplements"
POOLED_MODEL = "pooled_country_fixed_effects"


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def verified_result(manifest: dict[str, dict[str, str]], relative_path: str) -> Path:
    record = manifest[relative_path]
    path = RESULTS / relative_path
    if record["status"] != "verified" or hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
        raise ValueError(f"Unverified CMS result: {path}")
    return path


def write_rows(name: str, rows: list[dict]) -> None:
    with (SUPPLEMENTS / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def sector_rows() -> list[dict]:
    audit = json.loads(
        (RESULTS / "data/support/australia-all-sectors-preparation-audit.json").read_text(encoding="utf-8")
    )
    sectors = audit["sector_totals"]
    total = audit["combined"]["total_applications_legacy_decision_total"]
    if (
        audit["status"] != "passed"
        or len(sectors) != 7
        or set(sectors) != set(audit["filters"]["sector"])
        or sum(row["decisions"] for row in sectors.values()) != total
        or sum(row["grants"] for row in sectors.values()) != audit["combined"]["number_approved"]
        or sum(row["refusals"] for row in sectors.values()) != audit["combined"]["number_declined"]
        or any(row["grants"] + row["refusals"] != row["decisions"] for row in sectors.values())
    ):
        raise ValueError("The seven-sector preparation audit did not reconcile.")
    return [
        {
            "australian_sector": sector,
            "grants": row["grants"],
            "refusals": row["refusals"],
            "decisions": row["decisions"],
            "share_of_pre_harmonisation_decisions_percent": f"{100 * row['decisions'] / total:.6f}",
            "grant_rate_percent": f"{100 * row['grants'] / row['decisions']:.6f}",
        }
        for sector, row in sectors.items()
    ]


def main() -> None:
    manifest = {
        row["path"]: row
        for row in read_rows(RESULTS / "data/results/manifests/artifact_manifest.csv")
    }
    origin_results = verified_result(manifest, "data/results/country_tests/country_specific_effects_and_tests.csv")
    diagnostics = verified_result(manifest, "data/results/models/model_diagnostics.csv")
    influence = verified_result(manifest, "data/results/models/influential_observations.csv")
    sensitivity = verified_result(manifest, "data/results/robustness/sensitivity_analysis_summary.csv")
    threshold_counts = verified_result(manifest, "data/results/robustness/threshold_population_counts.csv")
    annual_data = verified_result(manifest, "data/prepared/comparison/destination_country_year.csv")

    sectors = sector_rows()
    diagnostics_rows = [row for row in read_rows(diagnostics) if row["model"] == POOLED_MODEL]
    influence_rows = [row for row in read_rows(influence) if row["model"] == POOLED_MODEL]
    thresholds = {row["threshold_min_decisions_each"]: row for row in read_rows(threshold_counts)}
    sensitivity_rows = []
    for row in read_rows(sensitivity):
        counts = thresholds[row["threshold_min_decisions_each"]]
        sensitivity_rows.append({
            **row,
            "included_origin_pairs": counts["included_pairs"],
            "included_au_decisions": counts["included_au_decisions"],
            "included_nz_decisions": counts["included_nz_decisions"],
        })

    origin_rows = read_rows(origin_results)
    if len(origin_rows) != 177 or len({row["country"] for row in origin_rows}) != 177:
        raise ValueError("Expected 177 distinct matched origins in the CMS results.")
    if not diagnostics_rows or not influence_rows or not sensitivity_rows:
        raise ValueError("A CMS supplement has no records.")

    annual_rows = [
        {
            "destination_code": row["destination_code"],
            "destination_country": row["destination_country"],
            "year": row["year"],
            "origin_country": row["country"],
            "positive_decisions": row["number_approved"],
            "negative_decisions": row["number_declined"],
            "decision_total": row["decision_total"],
            "approval_rate": row["approval_rate"],
        }
        for row in read_rows(annual_data)
    ]

    SUPPLEMENTS.mkdir(parents=True, exist_ok=True)
    write_rows("additional-file-1-australian-sector-totals.csv", sectors)
    shutil.copyfile(origin_results, SUPPLEMENTS / "additional-file-2-origin-specific-results.csv")
    write_rows("additional-file-3-model-diagnostics.csv", diagnostics_rows)
    write_rows("additional-file-4-influential-observations.csv", influence_rows)
    write_rows("additional-file-5-minimum-decision-sensitivity.csv", sensitivity_rows)
    write_rows("additional-file-6-harmonised-decision-counts.csv", annual_rows)


if __name__ == "__main__":
    main()
