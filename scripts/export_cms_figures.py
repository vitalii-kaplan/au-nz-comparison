#!/usr/bin/env python3
"""Compile each figure used in the CMS manuscript to a standalone vector PDF."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path


CMS = Path(__file__).resolve().parents[1] / "article_cms"
PREAMBLE = r"""
\documentclass[border=2pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{groupplots}
\begin{document}
\setlength{\textwidth}{166mm}
\setlength{\linewidth}{\textwidth}
"""


def build_figure(source: Path, stage: Path) -> Path:
    figure = source.read_text(encoding="utf-8")
    if r"\begin{minipage}" in figure:
        figure = "\\begin{minipage}{\\textwidth}\n" + figure + "\\end{minipage}\n"
    wrapper = stage / source.name
    wrapper.write_text(PREAMBLE + figure + "\\end{document}\n", encoding="utf-8")
    result = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", wrapper.name],
        cwd=stage,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    if result.returncode:
        raise RuntimeError(f"{source.name} failed to compile:\n{result.stdout}")
    return wrapper.with_suffix(".pdf")


def main() -> None:
    manuscript = (CMS / "manuscript.tex").read_text(encoding="utf-8")
    figures = re.findall(r"\\input\{(figures/[\w-]+)\}", manuscript)
    if not figures or len(figures) != len(set(figures)):
        raise ValueError("Expected distinct figure inputs in the CMS manuscript.")
    with tempfile.TemporaryDirectory(prefix="cms-figures-") as directory:
        stage = Path(directory)
        pdfs = [build_figure(CMS / f"{figure}.tex", stage) for figure in figures]
        for figure, pdf in zip(figures, pdfs):
            destination = CMS / f"{figure}.pdf"
            shutil.copy2(pdf, destination)
            print(destination.relative_to(CMS))


if __name__ == "__main__":
    main()
