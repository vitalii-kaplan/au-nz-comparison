# Data Preparation and Article Reproduction

The scripts in this directory reproduce the CMS manuscript and the published preprint. Statistical calculations are in `src/`. The publication generators transform verified results into LaTeX tables and PGFPlots figures.

## End-to-end command

After downloading and selectively extracting the source files described in the [data README](../data/README.md), run the CMS rebuild from the repository root:

```sh
python3 scripts/reproduce_article.py --au-scope all-sectors --build-pdf
```

This mode prepares and harmonises the Australian offshore primary decisions in all seven sectors and the pooled NZ inputs. It runs the analysis in an isolated workspace, saves results under `data/results/cms-all-sectors/`, and regenerates the CMS tables, figures and `article_cms/manuscript.pdf`. The [CMS rebuild instructions](../article_cms/README.md#reproduce-the-cms-analysis) list the checks and result paths.

To reproduce the published preprint, use the Higher Education default:

```sh
python3 scripts/reproduce_article.py --run-tests --build-pdf
```

The default build writes `article/article.pdf`. The repository-wide `--run-tests` suite includes checks that use the prepared inputs and results from the preprint pipeline. Use `--skip-preparation` when the prepared tables for the requested scope already exist and correspond to the current source inputs.

Use `--au-scope six-course-sectors` to reproduce the six-sector analytical results and publication inputs in `data/results/cms-six-sector/`. The six-sector review PDF is [archived with Draft 01](../article_cms/review/draft-01.md). For `--skip-preparation`, supply the prepared source-label tables from a previous run or prepare them with `python3 -m scripts.prepare_australia --au-scope all-sectors` or the six-sector equivalent.

## Preparation scripts

- `prepare_new_zealand.py` builds and validates the four annual New Zealand source-label tables and their pooled table.
- `prepare_australia.py` filters the Australian source to the study population, reconstructs calendar years, aggregates decisions, and records a preparation audit.
- `extract_un_m49.py` extracts the English UN M49 table from the preserved official overview page.
- `check_country_names.py` harmonizes every annual AU/NZ table and constructs the pooled normalized tables only after annual normalization.

## Article publication generators

The main pipeline runs these generators after the statistical results pass and before the reproducibility manifest is consolidated:

- `generate_article_comparability_outputs.py` produces the comparability table.
- `generate_article_analysis_outputs.py` produces the descriptive and matched-origin tables and figures.
- `generate_article_concordance_country_outputs.py` produces the concordance and country-specific tables and figures.
- `generate_article_model_outputs.py` produces the pooled origin-adjusted model table and probability figure.
- `generate_article_sensitivity_outputs.py` produces the minimum-denominator sensitivity tables and figure.

These five generators produce exactly the seven tables and seven figures imported by the manuscript. They verify the relevant analysis manifests and output hashes before writing publication artifacts.

The seven-sector CMS rebuild applies the journal's table formatting when it copies the generated tables into `article_cms/tables/`. After rebuilding, run `python3 scripts/export_cms_figures.py` to export the current figure inputs as standalone vector PDFs beside their LaTeX sources in `article_cms/figures/`. The export uses pdfLaTeX, PGFPlots and the `standalone` class.

Run `python3 scripts/export_cms_supplements.py` to regenerate the CMS additional CSVs from the seven-sector preparation audit and verified artifact manifest. The export selects the pooled model, joins threshold decision totals to the sensitivity estimates, and gives the harmonised origin-by-year input columns reader-facing names. See the [additional file upload order](../article_cms/SUBMISSION.md#additional-file-upload-order) and the [supplementary data guide](../article_cms/supplements/README.md).

To regenerate only publication artifacts after a successful analysis run:

```sh
python3 scripts/generate_article_comparability_outputs.py
python3 scripts/generate_article_analysis_outputs.py
python3 scripts/generate_article_concordance_country_outputs.py
python3 scripts/generate_article_model_outputs.py
python3 scripts/generate_article_sensitivity_outputs.py
```
