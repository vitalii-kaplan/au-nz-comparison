#!/usr/bin/env python3
"""Build a local, double-anonymous CMS reviewer package."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

CMS = Path(__file__).resolve().parents[1] / "article_cms"
REVIEW = CMS / "submission/reviewer"


def replace_once(text: str, pattern: str, replacement: str) -> str:
    """Require the expected manuscript section before replacing it."""
    result, count = re.subn(pattern, lambda _: replacement, text, flags=re.MULTILINE)
    if count != 1:
        raise ValueError(f"Expected one match for {pattern!r}, found {count}.")
    return result


def reviewer_source(source: str) -> str:
    source = replace_once(source, r"^\\author\*?\{[^\n]+\}\n\\email\{[^\n]+\}\n", "")
    source = replace_once(source, r"^\\begin\{center\}\n[^\n]*ORCID[^\n]*\n\\end\{center\}\n", "")
    source = replace_once(
        source,
        r"^\\subsection\{Research repository\}\n\n[^\n]+\n\n",
        "",
    )
    source = replace_once(
        source,
        r"^The reproducibility workflow uses [^\n]+",
        r"The reproducibility workflow uses the archived Country-to-Visa source tables and the "
        r"\texttt{all-sectors} configuration \citep{Kaplan2026CountryToVisaDataset}. "
        r"The rebuild prepares the annual counts, harmonises origin labels, and runs the analyses "
        r"before generating the manuscript tables and figures. It records software versions, "
        r"checksums of analytical inputs and outputs, and the full country-specific results.",
    )
    source = replace_once(
        source,
        r"^\\subsection\*\{Availability of data and materials\}\n[^\n]+\n\n",
        "",
    )
    source = replace_once(
        source,
        re.escape("Additional file~5 gives the full estimates, intervals, tests and decision totals at each threshold."),
        "Additional file~5 gives the full estimates, intervals, tests and decision totals at each threshold. "
        "The harmonised annual decision counts used for these analyses are tabulated in Additional file~6.",
    )
    source = replace_once(
        source,
        r"^\\subsection\*\{Competing interests\}\n[\s\S]*?(?=^\\subsection\*\{AI use)",
        "",
    )
    source = replace_once(
        source,
        r"^\\usepackage\{pgfplots\}\n",
        "",
    )
    source = replace_once(
        source,
        r"^\\pgfplotsset\{compat=1\.18\}\n\\usepgfplotslibrary\{groupplots\}\n",
        "",
    )
    source = replace_once(
        source,
        r"^\\begin\{document\}",
        r"\hypersetup{pdfauthor={}}" "\n\n" r"\begin{document}",
    )
    figures = re.findall(r"\\input\{(figures/[\w-]+)\}", source)
    for figure in figures:
        width = r"0.78\linewidth" if figure.endswith("/approval_rate_concordance") else r"\linewidth"
        source = replace_once(
            source,
            re.escape(r"\input{" + figure + "}"),
            r"\includegraphics[width=" + width + "]{" + figure + ".pdf}",
        )
    if len(figures) != 7 or len(set(figures)) != 7 or "Kaplan2026AUNZComparisonRepository" in source:
        raise ValueError("Check the figure count and repository references in the review copy.")
    return source


def run(command: list[str], cwd: Path) -> None:
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{' '.join(command)} failed:\n{result.stdout}\n{result.stderr}")


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="cms-review-") as temporary:
        stage = Path(temporary)
        latex = stage / "latex"
        supplementary = stage / "additional-files"
        (latex / "tables").mkdir(parents=True)
        (latex / "figures").mkdir()
        supplementary.mkdir()
        manuscript = reviewer_source((CMS / "manuscript.tex").read_text(encoding="utf-8"))
        (latex / "manuscript.tex").write_text(manuscript, encoding="utf-8")
        bibliography = replace_once(
            (CMS / "bibliography.bib").read_text(encoding="utf-8"),
            r"^@misc\{Kaplan2026AUNZComparisonRepository,\n[\s\S]*?^\}\n\n",
            "",
        )
        (latex / "bibliography.bib").write_text(bibliography, encoding="utf-8")
        for filename in ("sn-jnl.cls", "sn-basic.bst"):
            shutil.copy2(CMS / filename, latex / filename)
        for filename in re.findall(r"\\input\{(tables/[\w-]+)\}", manuscript):
            shutil.copy2(CMS / f"{filename}.tex", latex / f"{filename}.tex")
        for filename in re.findall(r"\\includegraphics\[[^\]]+\]\{(figures/[\w-]+\.pdf)\}", manuscript):
            shutil.copy2(CMS / filename, latex / filename)
        csvs = sorted((CMS / "supplements").glob("additional-file-*.csv"))
        if len(csvs) != 6:
            raise ValueError("Expected six supplementary CSVs.")
        for csv_path in csvs:
            shutil.copy2(csv_path, supplementary / csv_path.name)
        data_guide = (CMS / "supplements/README.md").read_text(encoding="utf-8")
        data_guide = replace_once(data_guide, re.escape("[Manuscript](../manuscript.pdf) · "), "")
        data_guide = replace_once(data_guide, re.escape(" [Reproduction instructions](../README.md#reproduce-the-cms-analysis)"), "")
        (supplementary / "data-guide.md").write_text(data_guide, encoding="utf-8")
        build = stage / "build"
        build.mkdir()
        run([
            "latexmk", "-pdf", "-silent", "-interaction=nonstopmode", "-halt-on-error",
            f"-outdir={build}", "manuscript.tex",
        ], latex)
        log = (build / "manuscript.log").read_text(encoding="utf-8", errors="replace")
        if re.search(r"undefined (?:references|citations)", log):
            raise ValueError("The reviewer PDF has unresolved references or citations.")
        shutil.copy2(build / "manuscript.pdf", stage / "manuscript.pdf")
        expected_files = {
            path.relative_to(stage)
            for directory in (latex, supplementary)
            for path in directory.rglob("*")
            if path.is_file()
        } | {Path("manuscript.pdf")}
        existing_files = {
            path.relative_to(REVIEW)
            for path in REVIEW.rglob("*")
            if path.is_file() and path.name != ".DS_Store"
        }
        unexpected = existing_files - expected_files
        if unexpected:
            listing = ", ".join(map(str, sorted(unexpected)))
            raise ValueError(f"Move unrelated files out of the reviewer directory: {listing}")
        archive = shutil.make_archive(str(stage / "anonymised-manuscript"), "zip", root_dir=latex)
        shutil.copytree(latex, REVIEW / "latex", dirs_exist_ok=True)
        shutil.copytree(supplementary, REVIEW / "additional-files", dirs_exist_ok=True)
        shutil.copy2(stage / "manuscript.pdf", REVIEW / "manuscript.pdf")
        shutil.copy2(archive, REVIEW.parent / "anonymised-manuscript.zip")

    print(REVIEW)


if __name__ == "__main__":
    main()
