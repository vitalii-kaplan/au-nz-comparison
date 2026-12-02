"""Build the CMS six-sector sensitivity tables from the original AU input."""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from math import isclose
from pathlib import Path
from statistics import mean, median

from scripts.check_country_names import (
    DEFAULT_ALIASES, DEFAULT_M49, read_aliases, read_m49, resolve_label,
)
from scripts.prepare_australia import (
    DEFAULT_INPUT, PROJECT_ROOT, REQUIRED_SOURCE_COLUMNS, SIX_COURSE_SECTORS, TARGET_YEARS,
    calendar_year, combine_annual_rows, make_prepared_rows,
    parse_nonnegative_integer, sha256, write_csv as write_country_table,
)
from src.analysis_02_build_tables import (
    MATCHED_COUNTRY_COLUMNS, MATCHED_COUNTRY_YEAR_COLUMNS,
    indexed, matched_row, read_csv_rows, write_csv,
)

SECTORS = SIX_COURSE_SECTORS
BASELINE = SECTORS[0]
PERIOD = "2022-2025"
PREPARED = PROJECT_ROOT / "data/prepared"
OUTPUT = PROJECT_ROOT / "data/results/robustness/au-six-sector"
AUDIT = PROJECT_ROOT / "data/support/au-six-sector-audit.json"
COUNTS = ("Number approved", "Number declined", "Total applications")


def extract() -> tuple[dict, Counter]:
    cells = defaultdict(lambda: [0, 0, 0])
    funnel = Counter()
    with DEFAULT_INPUT.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if REQUIRED_SOURCE_COLUMNS.difference(reader.fieldnames or []):
            raise ValueError("Missing Australian source columns")
        for line, row in enumerate(reader, 2):
            funnel["source_rows"] += 1
            if row["client_location"] != "Outside Australia":
                continue
            funnel["outside_rows"] += 1
            if row["applicant_type"] != "Primary":
                continue
            funnel["outside_primary_rows"] += 1
            year = calendar_year(row["financial_year_of_decision"], row["month"], line=line)
            if year not in TARGET_YEARS:
                continue
            funnel["outside_primary_period_rows"] += 1
            sector = row["sector"]
            if sector not in SECTORS:
                continue
            funnel["selected_rows"] += 1
            country = row["citizenship_country"].strip()
            grants, refusals, total = (
                parse_nonnegative_integer(row[column], field=column, line=line)
                for column in ("grant_total", "refused_total", "total")
            )
            if not country or not total or grants + refusals != total:
                raise ValueError(f"Invalid selected source cell at line {line}")
            source_rate = row["computed_grant_rate"].strip()
            if source_rate and not isclose(
                float(source_rate), grants / total, rel_tol=0, abs_tol=1e-12
            ):
                raise ValueError(f"Source grant rate does not reconcile at line {line}")
            values = cells[year, sector, country]
            values[0] += grants
            values[1] += refusals
            values[2] += total
    if {(year, sector) for year, sector, _ in cells} != {
        (year, sector) for year in TARGET_YEARS for sector in SECTORS
    }:
        raise ValueError("Missing selected year-sector combinations")
    return cells, funnel


def normalise(cells: dict) -> tuple[dict, dict, list[dict], dict]:
    m49, aliases = read_m49(DEFAULT_M49), read_aliases(DEFAULT_ALIASES)
    annual = {year: defaultdict(lambda: [0, 0, 0]) for year in TARGET_YEARS}
    baseline = {year: defaultdict(lambda: [0, 0, 0]) for year in TARGET_YEARS}
    sectors = defaultdict(lambda: [0, 0, 0])
    exclusions = []
    for (year, sector, label), values in sorted(cells.items()):
        mapping = resolve_label("Australia", label, m49, aliases)
        country = mapping["canonical_country"]
        for index, count in enumerate(values):
            sectors[sector][index] += count
            if country:
                annual[year][country][index] += count
                if sector == BASELINE:
                    baseline[year][country][index] += count
        if not country:
            exclusions.append(dict(
                year=year, sector=sector, label=label, status=mapping["normalization_status"],
                grants=values[0], refusals=values[1], decisions=values[2],
            ))
    annual_rows = {year: make_prepared_rows(annual[year]) for year in TARGET_YEARS}
    baseline_rows = {year: make_prepared_rows(baseline[year]) for year in TARGET_YEARS}
    for year in TARGET_YEARS:
        expected = indexed(read_csv_rows(
            PREPARED / f"australia/student_visa_decisions_{year}-m49.csv"
        ))
        actual = indexed(baseline_rows[year])
        if expected.keys() != actual.keys() or any(
            int(expected[name][key]) != actual[name][key]
            for name in actual for key in COUNTS
        ):
            raise ValueError(f"Failed to reproduce original AU baseline for {year}")
    return annual_rows, baseline_rows, exclusions, sectors


def paired(au: dict, nz: dict, period: str | int, annual: bool = False) -> list[dict]:
    return [matched_row(c, period, au[c], nz[c], annual=annual) for c in sorted(au.keys() & nz.keys())]


def verify_baseline(rows: list[dict], path: Path) -> None:
    expected = read_csv_rows(path)
    if len(expected) != len(rows):
        raise ValueError("Canonical matched table has different coverage")
    for actual, reference in zip(rows, expected):
        for column in MATCHED_COUNTRY_COLUMNS:
            if column in {"country", "period"}:
                match = actual[column] == reference[column]
            elif column.endswith(("approval_rate", "au_minus_nz")):
                match = isclose(float(actual[column]), float(reference[column]), rel_tol=0, abs_tol=1e-15)
            else:
                match = int(actual[column]) == int(reference[column])
            if not match:
                raise ValueError(f"Canonical matched table differs at {actual['country']}: {column}")


def summarise(rows: list[dict]) -> dict:
    differences = [float(row["rate_difference_au_minus_nz"]) for row in rows]
    return dict(
        matched_origins=len(rows), mean_gap_pp=100 * mean(differences),
        median_gap_pp=100 * median(differences),
        au_higher=sum(d > 0 for d in differences),
        nz_higher=sum(d < 0 for d in differences),
        equal=sum(d == 0 for d in differences),
    )


def main() -> None:
    baseline_audit = json.loads((PROJECT_ROOT / "data/support/australia-preparation-audit.json").read_text())
    source_hash = sha256(DEFAULT_INPUT)
    if source_hash != baseline_audit["source_sha256"]:
        raise ValueError("Australian source digest differs from the original research audit")
    cells, funnel = extract()
    annual, baseline, exclusions, sectors = normalise(cells)
    new = indexed(combine_annual_rows(annual))
    old = indexed(combine_annual_rows(baseline))
    nz = indexed(read_csv_rows(PREPARED / f"new-zealand/student_visa_decisions_{PERIOD}-m49.csv"))
    original = paired(old, nz, PERIOD)
    expanded = paired(new, nz, PERIOD)
    original_path = PREPARED / f"comparison/matched_country_{PERIOD}.csv"
    verify_baseline(original, original_path)
    fixed = [row for row in expanded if row["country"] in old]
    if len(fixed) != len(original) or not old.keys() <= new.keys():
        raise ValueError("Six-sector table lost baseline coverage")
    sector_total = sum(c[2] for c in sectors.values())
    for index, (column, excluded_key) in enumerate(zip(COUNTS, ("grants", "refusals", "decisions"))):
        if sum(row[column] for row in new.values()) + sum(row[excluded_key] for row in exclusions) != sum(c[index] for c in sectors.values()):
            raise ValueError(f"Counts do not reconcile for {column}")
    sector_rows = [
        dict(sector=s, grants=g, refusals=r, decisions=d,
             decision_share_percent=100 * d / sector_total, grant_rate_percent=100 * g / d)
        for s, (g, r, d) in sorted(sectors.items())
    ]
    annual_matches = []
    for year, rows in annual.items():
        nz_year = indexed(read_csv_rows(PREPARED / f"new-zealand/student_visa_decisions_{year}-m49.csv"))
        annual_matches.extend(paired(indexed(rows), nz_year, year, annual=True))
        write_country_table(rows, OUTPUT / f"student_visa_decisions_{year}-m49.csv")
    write_country_table(list(new.values()), OUTPUT / f"student_visa_decisions_{PERIOD}-m49.csv")
    write_csv(OUTPUT / f"matched_country_{PERIOD}.csv", MATCHED_COUNTRY_COLUMNS, expanded)
    write_csv(OUTPUT / "matched_country_year.csv", MATCHED_COUNTRY_YEAR_COLUMNS, annual_matches)
    write_csv(OUTPUT / "sector_summary.csv", list(sector_rows[0]), sector_rows)
    by_origin = [
        dict(country=c, original_au_decisions=old[c]["Total applications"] if c in old else "",
             six_sector_au_decisions=new[c]["Total applications"],
             original_au_grant_rate=old[c]["Approval rate"] if c in old else "",
             six_sector_au_grant_rate=new[c]["Approval rate"],
             change_pp=100 * (new[c]["Approval rate"] - old[c]["Approval rate"]) if c in old else "")
        for c in new
    ]
    write_csv(OUTPUT / "comparison_by_origin.csv", list(by_origin[0]), by_origin)
    au_summary = {
        key: dict(origins=len(table), decisions=sum(r[COUNTS[2]] for r in table.values()),
                  grants=sum(r[COUNTS[0]] for r in table.values()))
        for key, table in (("original", old), ("six_sector", new))
    }
    audit = dict(source_sha256=source_hash, baseline_matched_sha256=sha256(original_path),
                 sectors=SECTORS, years=TARGET_YEARS, filters=dict(client_location="Outside Australia", applicant_type="Primary"),
                 funnel=funnel, exclusions=exclusions, raw_decisions=sector_total,
                 au=au_summary, new_au_origins=sorted(new.keys() - old.keys()),
                 new_matched_origins=sorted({r["country"] for r in expanded} - old.keys()),
                 original=summarise(original), six_sector_fixed=summarise(fixed),
                 six_sector_rematched=summarise(expanded),
                 output_sha256={path.name: sha256(path) for path in sorted(OUTPUT.glob("*.csv"))})
    AUDIT.write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
