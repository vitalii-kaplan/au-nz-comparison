#!/usr/bin/env python3
"""Reproduce the article from the selectively extracted source data."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if __package__:
    from .prepare_australia import ALL_SECTOR_SCOPE, BASELINE_SCOPE, SIX_SECTOR_SCOPE
else:
    from prepare_australia import ALL_SECTOR_SCOPE, BASELINE_SCOPE, SIX_SECTOR_SCOPE


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_INITIAL_INPUTS = (
    ROOT / "data/original/australia/student_visa_grant_rates_2005_2026-02-28.csv",
    ROOT / "data/original/new-zealand/student_visa_decisions_2022.csv",
    ROOT / "data/original/new-zealand/student_visa_decisions_2023.csv",
    ROOT / "data/original/new-zealand/student_visa_decisions_2024.csv",
    ROOT / "data/original/new-zealand/student_visa_decisions_2025.csv",
    ROOT / "data/original/reference/un-m49-overview.html",
    ROOT / "data/reference/country_aliases.csv",
)
PREPARATION_MODULES = (
    "scripts.prepare_new_zealand",
    "scripts.prepare_australia",
    "scripts.extract_un_m49",
    "scripts.check_country_names",
)
CMS_RESULTS = {
    SIX_SECTOR_SCOPE: "cms-six-sector",
    ALL_SECTOR_SCOPE: "cms-all-sectors",
}


def require_initial_inputs() -> None:
    missing = [path.relative_to(ROOT) for path in REQUIRED_INITIAL_INPUTS if not path.exists()]
    if missing:
        listing = "\n".join(f"- {path}" for path in missing)
        raise FileNotFoundError(
            "Required source inputs are missing. Follow data/README.md to download "
            f"and selectively extract them:\n{listing}"
        )


def run(command: list[str], *, cwd: Path = ROOT) -> None:
    print(f"+ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def format_cms_table(name: str, contents: str) -> str:
    """Apply journal presentation rules to the CMS copy of a generated table."""
    contents = re.sub(r"(?<=\d),(?=\d{3}(?:\D|$))", "", contents)
    if name == "country_specific_results.tex":
        contents = contents.replace(
            "Largest displayed country-specific AU-minus-NZ differences among countries with at least 50 decisions in each destination",
            "Largest approval-rate differences by applicant origin",
        )
        contents = contents.replace(
            "Country & AU $n$ & NZ $n$",
            "Origin & AU decisions & NZ decisions",
        )
        contents = contents.replace(
            "Notes: The complete table contains all",
            "Notes: The table shows the ten largest absolute differences among origins "
            "with at least 50 recorded decisions in each destination. The full analysis includes all",
        )
    return contents


def reproduce_cms(*, au_scope: str, skip_preparation: bool) -> None:
    """Run the existing analysis in a workspace containing only CMS inputs."""
    output = ROOT / "data/results" / CMS_RESULTS[au_scope]
    with tempfile.TemporaryDirectory(prefix="au-nz-cms-") as directory:
        stage = Path(directory)
        for name in ("src", "scripts"):
            shutil.copytree(ROOT / name, stage / name, ignore=shutil.ignore_patterns("__pycache__"))
        for relative in ("data/reference", "data/original/reference"):
            shutil.copytree(ROOT / relative, stage / relative)
        shutil.copy2(ROOT / "data/schema.json", stage / "data/schema.json")
        if skip_preparation:
            for source, destination in (
                (f"australia/{au_scope}", "australia"),
                ("new-zealand", "new-zealand"),
            ):
                prepared = ROOT / "data/prepared" / source
                if not prepared.is_dir():
                    prepared = output / "data/prepared" / destination
                shutil.copytree(prepared, stage / "data/prepared" / destination)
        else:
            require_initial_inputs()
            for country in ("australia", "new-zealand"):
                (stage / "data/original" / country).symlink_to(ROOT / "data/original" / country, target_is_directory=True)
            run([
                sys.executable, "-m", "scripts.prepare_new_zealand",
                "--reference", str(ROOT / "tests/data/inz_student_visa_decisions_2022-2025.csv"),
            ], cwd=stage)
            run([
                sys.executable, "-m", "scripts.prepare_australia",
                "--au-scope", au_scope,
            ], cwd=stage)
            au = stage / "data/prepared/australia"
            for prepared in (au / au_scope).glob("*.csv"):
                shutil.copy2(prepared, au / prepared.name)
        run([sys.executable, "-m", "scripts.check_country_names"], cwd=stage)
        run([sys.executable, "-m", "src.analysis_15_run_pipeline"], cwd=stage)

        # The original pipeline's article-relative paths resolve inside the
        # staging tree. Keep that layout with the CMS analytical outputs.
        for relative in (
            "data/results", "data/prepared", "data/support", "data/original/reference",
            "data/reference", "article/tables", "article/figures",
        ):
            shutil.copytree(stage / relative, output / relative, dirs_exist_ok=True)
        for relative in ("data/schema.json", "src/analysis_config.json"):
            target = output / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(stage / relative, target)
        if au_scope == SIX_SECTOR_SCOPE:
            return
        for kind in ("tables", "figures"):
            for asset in sorted((stage / "article" / kind).glob("*.tex")):
                contents = asset.read_text(encoding="utf-8")
                if kind == "tables":
                    contents = format_cms_table(asset.name, contents)
                if asset.name == "country_difference_forest.tex":
                    contents = contents.replace(r"width=0.84\textwidth", r"width=0.68\textwidth")
                if asset.name == "pooled_standardized_probabilities.tex":
                    contents = contents.replace(r"0.49\textwidth", r"0.48\textwidth")
                    contents = contents.replace(r"width=0.88\linewidth", r"width=0.86\linewidth", 1)
                (ROOT / "article_cms" / kind / asset.name).write_text(contents, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skip-preparation",
        action="store_true",
        help="reuse existing prepared inputs and begin with the analysis pipeline",
    )
    parser.add_argument(
        "--run-tests",
        action="store_true",
        help="run the complete unittest suite after reproducing the outputs",
    )
    parser.add_argument(
        "--build-pdf",
        action="store_true",
        help="compile the manuscript for the selected Australian scope with latexmk",
    )
    parser.add_argument(
        "--au-scope",
        choices=(BASELINE_SCOPE, *CMS_RESULTS),
        default=BASELINE_SCOPE,
        help="select the published preprint, historical six-sector analysis, or current CMS analysis",
    )
    args = parser.parse_args()
    if args.build_pdf and args.au_scope == SIX_SECTOR_SCOPE:
        parser.error("The six-sector review PDF is archived at article_cms/review/draft-01.pdf")
    return args


def main() -> int:
    args = parse_args()
    cms = args.au_scope in CMS_RESULTS
    if cms:
        reproduce_cms(au_scope=args.au_scope, skip_preparation=args.skip_preparation)
    else:
        if not args.skip_preparation:
            require_initial_inputs()
            for module in PREPARATION_MODULES:
                run([sys.executable, "-m", module])
        run([sys.executable, "-m", "src.analysis_15_run_pipeline"])

    if args.run_tests:
        run([sys.executable, "-m", "unittest", "discover", "-s", "tests"])
    if args.build_pdf:
        command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error"]
        if cms:
            with tempfile.TemporaryDirectory(prefix="au-nz-cms-pdf-") as directory:
                run([*command, f"-outdir={directory}", "manuscript.tex"], cwd=ROOT / "article_cms")
                shutil.copy2(Path(directory) / "manuscript.pdf", ROOT / "article_cms/manuscript.pdf")
        else:
            run([*command, "article.tex"], cwd=ROOT / "article")

    print("Article reproduction completed successfully.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, subprocess.CalledProcessError) as error:
        print(f"Reproduction failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
