# Comparative Migration Studies submission workspace

## Purpose and status

See the [submission guide](SUBMISSION.md) for the requirements checked on 3 December 2026 and the current preparation sequence.

CMS received version 1.0 on **4 December 2026**. The portal shows **technical check** in progress. The receipt and PDF comparison are recorded locally in `submission/RECEIPT.md`.

This directory is reserved for preparing the matched-origin article for submission to *Comparative Migration Studies* (CMS), Springer Nature journal 40878. It is separate from `../article/`, which remains the source of record for the published preprint and its reproducible publication artifacts.

The [LaTeX working draft](manuscript.tex) and its [PDF](manuscript.pdf) use the official December 2024 Springer Nature template with double spacing, page and line numbers, and alphabetical author–year references. The author-identified draft includes the CMS declarations. The six [simulated reviews](review/round-01-reviewer-report.md) of frozen Draft 01 and the [author response](review/round-01-author-response.md) are recorded. The current draft is within the word limit. The anonymous review copy and editor-facing drafts are in the [local submission files](SUBMISSION.md#local-submission-files).

Build locally from this directory with `latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex`. The draft carries local copies of the bibliography and the figure and table inputs. The reference and class files come from the [official Springer Nature template package](https://www.springernature.com/gp/authors/campaigns/latex-author-support). The clean build was verified with TeX Live 2024. CMS specifies TeX Live 2021 for its submission system.

For initial submission, CMS lists editable LaTeX as an accepted main manuscript format and asks for the relevant editable sources. Its submission system compiles a PDF for review. The guidelines discuss resupplying editable files when non-editable files are used. Follow the LaTeX source upload route and check the upload fields when preparing the final package. [CMS submission guidelines](https://link.springer.com/journal/40878/submission-guidelines)

Journal requirements were checked on 2 December 2026. Recheck the instructions before submission.

The CMS working draft covers all seven Australian sectors, including Foreign Affairs or Defence, and includes a sourced [sector crosswalk](nz-sector-evidence.md). The analyses cover 177 matched origins.

## Reproduce the CMS analysis

From the repository root, extract the archived [Country-to-Visa dataset](https://doi.org/10.5281/zenodo.21446641) as described in the [data instructions](../data/README.md). The rebuild uses Python 3.10 or newer, base R via `Rscript`, and a TeX installation with pdfLaTeX, BibTeX, PGFPlots, and `latexmk`. The [prepared-table schema](../data/schema.json) defines the legacy `Total applications` field as the sum of recorded positive and negative decisions.

```sh
python3 scripts/reproduce_article.py --au-scope all-sectors --build-pdf
```

The command produces `article_cms/manuscript.pdf` and the following results under `data/results/cms-all-sectors/`.

| Generated file within that directory | What to verify |
| --- | --- |
| `data/prepared/comparison/matched_country_2022-2025.csv` | 177 origins with decisions in both destinations |
| `data/results/paired/matched_difference_summary.csv` | `mean_difference` rounds to 11.52 percentage points after multiplying by 100 |
| `data/results/country_tests/country_specific_effects_and_tests.csv` | The complete estimates and adjusted tests for all 177 origins |
| `data/results/manifests/artifact_manifest.csv` | Numerical and publication artifacts with their SHA-256 checksums. Paths are relative to the seven-sector output directory. |

Check the regenerated numerical results using those files. To identify the exact PDF reviewed in round one, verify its checksum against the separate [frozen Draft 01 record](review/draft-01.md). That archived review used six sectors. A fresh PDF is a new build and has its own checksum.

## Article and public record

- Title: *Comparison of Student Visa Decision Outcomes Between Australia and New Zealand Across Applicant-Origin Countries*
- Published preprint DOI: [10.5281/zenodo.23739706](https://doi.org/10.5281/zenodo.23739706)
- Concept DOI: [10.5281/zenodo.23739705](https://doi.org/10.5281/zenodo.23739705)
- Zenodo status verified through the public API on 2 December 2026: version 1.0, published 28 October 2026, open access, CC BY 4.0, resource type `Preprint`.
- CMS manuscript source: [`manuscript.tex`](manuscript.tex)
- Archived preprint source: [`../article/article.tex`](../article/article.tex)

Springer Nature states that posting a preprint is not prior publication and does not prevent journal consideration. The preprint DOI and licence must be disclosed during submission. If the journal article is published, the Zenodo record should be updated with the journal citation, DOI, and URL.

## Initial journal-fit assessment

CMS is a plausible first-choice venue. Its scope explicitly covers comparative research on migration and accepts quantitative work comparing countries, groups, levels, and periods. This article compares a migration-administration gateway across Australia and New Zealand and uses matched applicant origins.

The main editorial risk is framing. The manuscript must make clear what the comparison contributes to migration studies, migration governance, and origin--destination relations. A technically correct comparison of administrative rates alone may appear too descriptive. The revision should strengthen the migration-studies contribution without inventing policy mechanisms or making causal claims that the data cannot support.

## Verified requirements for an Original Article

Sources:

- [CMS aims and scope](https://link.springer.com/journal/40878/aims-and-scope)
- [CMS submission guidelines](https://link.springer.com/journal/40878/submission-guidelines)
- [CMS Original Articles requirements](https://link.springer.com/journal/40878/submission-guidelines/original-articles)
- [Springer journal policies](https://link.springer.com/brands/springer/journal-policies)
- [Submission portal](https://submission.springernature.com/new-submission/40878/3)

The requirements most relevant to this article are:

- Article type: Original Article reporting original primary research within the journal's scope.
- Length: no more than 9,000 words, including references.
- Review: double-anonymous peer review.
- Main file: editable Word, RTF, or TeX/LaTeX source. Springer encourages its current LaTeX template and compiles submissions with pdfLaTeX and TeX Live 2021.
- Layout: double-line spacing, line and page numbers, embedded special characters, and no manual page breaks.
- Title page: title, every author's full name, institutional address and email address, and a clearly identified corresponding author.
- Abstract: a concise summary of the aim and findings, with minimal abbreviations and no citations.
- Keywords: three to ten.
- Abbreviations: define at first use and provide a list when abbreviations are used. Avoid an abbreviation that appears fewer than three times.
- Declarations: include `Availability of data and materials`, `Competing interests`, `Funding`, `Authors' contributions`, `Acknowledgements`, and optional `Authors' information`. Retain each required heading and write `Not applicable` where appropriate.
- Data: cite public datasets with persistent identifiers, preferably in the reference list, and give a persistent link in the availability statement. Machine-readable data and archived code should be identified.
- References: author--year citations in the text and an alphabetical reference list. Public web resources should be full references rather than bare links in prose.
- Figures: upload in citation order; provide titles of at most 15 words and legends of at most 300 words in the manuscript; use one composite file for a multi-panel figure; keep each file below 10 MB; target approximately 300 dpi at final size with embedded fonts. Vector PDF is preferred where possible.
- Tables: number and cite sequentially; titles are limited to 15 words and legends to 300 words; tables must remain editable and not be image files; colour and shading are not permitted.
- Supporting files: cite them in sequence, describe each file in the manuscript, and keep each file below 20 MB.
- Cover letter: explain journal fit, policy issues, and competing interests; confirm approval by all authors and confirm that the manuscript is not submitted or published as a journal article elsewhere; identify a special issue if applicable. The published preprint must be disclosed explicitly.
- Fees: CMS is fully open access. The currently listed APC is GBP 1,040 / USD 1,490 / EUR 1,240, plus applicable tax, determined at acceptance. Any discretionary waiver or discount request must be made at initial submission.
- Licence: the journal currently offers CC BY-NC-ND 4.0 or CC BY 4.0, subject to funder and institutional requirements.
- AI policy. Describe AI use in manuscript preparation, including formatting, and confirm author accountability. Update the draft disclosure for any earlier uses and any assistance with simulated review or subsequent revisions. [Springer Nature AI policy for manuscript preparation](https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation)

## Gap audit of the current manuscript

The following findings are based on the repository state inspected on 2 December 2026:

| Area | Current state | Required action |
| --- | --- | --- |
| Journal format | `../article/article.tex` uses the LLNCS class and bibliography style. | Create a CMS-specific working copy using the current Springer Nature template and journal citation style. Do not overwrite the preprint source. |
| Word limit | The proofread PDF contains about 7,500 words by a conservative count of PDF text tokens, including references, tables and figure text and excluding page and line labels. | Repeat the inclusive count on the final submission version. |
| Review anonymity | The working draft contains the author, email and ORCID, and the GitHub URL identifies the author. | Prepare a separate title page and review copy. Omit the named GitHub link and repository citation from reviewer-facing files, retain the source dataset citation, and provide the GitHub link and preprint disclosure to the editor. [Review instructions](SUBMISSION.md#repository-and-preprint-during-review) |
| Declarations | The CMS draft includes the required headings and an AI-use statement for CMS preparation. | Confirm the full AI-use statement against the history of the submitted version. |
| Data and code availability | The draft identifies the dataset DOI, repository, and seven-sector rebuild configuration. The rebuild produces its checksum manifest at `data/results/cms-all-sectors/data/results/manifests/artifact_manifest.csv`. | Cite the exact commit or release once the submission revision is recorded in version control. |
| Figures and tables | Publication artifacts are generated as LaTeX inputs under `../article/figures/` and `../article/tables/`. | Check title and legend limits, monochrome table rules, final dimensions, embedded fonts, and whether each figure needs a separate upload file. |
| Cover letter and metadata | Not prepared. | Prepare the cover letter, author metadata, keywords, declarations, preprint disclosure, suggested reviewers if useful, and APC/waiver decision. |
| Scope argument | The manuscript already discusses student mobility, visa policy, and origin--destination relations. | Sharpen the specific contribution to comparative migration studies and explain why the descriptive matched-origin evidence advances the field while remaining non-causal. |

## Submission to-do plan

See [Improvements.md](Improvements.md#3-remaining-priorities-for-the-cms-study) for the remaining study-design and interpretation checks before simulated review.

The CMS manuscript reports the pooled seven-sector comparison. Year-to-year analysis and origin-composition weighting belong to the next study, which will use the same dataset.

- [x] 1. Verify and freeze the evidence base.
- [x] 2. Create the CMS manuscript draft.
- [x] 3. Add the Declarations section.
- [ ] 4. Simulate peer review and record the findings and responses.
- [ ] 5. Revise for journal fit and reduce to no more than 9,000 words, including references.
- [ ] 6. Prepare the remaining submission materials.
- [ ] 7. Validate the submission package.
- [x] 8. Submit the manuscript. The portal confirmed receipt on 4 December 2026.

### 1. Freeze and verify the evidence base

- Run the complete reproduction and test workflow against the source manuscript and verified results.
- Confirm that every number, table, figure, DOI, repository path, and data citation still resolves.
- Create an immutable submission evidence manifest with source commit, generated-artifact hashes, test results, and the verified Zenodo metadata.

Completion gate: the current scientific record reproduces without changing the estimands, results, or interpretation boundaries.

### 2. Create the CMS manuscript draft

- Download or otherwise obtain the current official Springer Nature LaTeX template referenced by CMS.
- Copy only the manuscript assets needed for submission into `article_cms/`; keep generated research results linked to their verified sources.
- Establish a reproducible build using pdfLaTeX and compatibility with TeX Live 2021.
- Maintain a mapping from every CMS table and figure to the validated source artifact.

Completion gate: a CMS-formatted draft builds cleanly without altering scientific content.

### 3. Add the Declarations section

- Add the CMS declaration headings, including availability of data and materials, competing interests, funding, author contributions, and acknowledgements.
- Record persistent data links and identify the reproducible code version. Flag any statements that require author confirmation.
- Include the declarations in the manuscript used for the review simulation and the final word count.

### 4. Simulate peer review and record the findings and responses

- Use [frozen review draft 01](review/draft-01.md), which identifies the exact PDF and its build inputs.
- Have Codex act as a simulated CMS reviewer on a versioned draft before any word-limit cuts. Assess journal fit, the contribution to migration studies, data comparability, methods, the link between evidence and claims, limitations, and presentation. Use [the repository's statistical reviewer instructions](../agents/STATISTICS_REVIEWER.md) for the statistical assessment.
- Six [round-one reviewer reports](review/round-01-reviewer-report.md) are complete in one file. Each gives a recommendation and numbered comments with references to the frozen PDF.
- The [round-one author response](review/round-01-author-response.md) records the edits for Reviewers 1–3, 5 and 6 and the decision to defer Reviewer 4. Add separate numbered files for further rounds as needed.
- Label each report as a simulation. Use the findings to identify material that needs clarification or should be preserved during compression.

### 5. Revise for journal fit and reduce to no more than 9,000 words, including references

- Reframe the introduction and discussion around comparative migration governance, the origin--destination pair, and the evidentiary value of comparable administrative outcomes.
- Preserve the distinction between decisions, applications, lodgements, grants, approvals, refusals, and declines.
- Retain the aggregate, associational, non-causal boundary.
- Remove repetition and move detailed validation or diagnostic material to a clearly cited supplement or repository where appropriate.
- Reduce the full submission, including references, to a safe margin under 9,000 words.

Completion gate: the article makes a clear CMS contribution and passes the inclusive word-limit audit.

### 6. Prepare the remaining submission materials

- Prepare a separate author title page and an anonymized review manuscript.
- Add three to ten reviewed keywords and an abbreviations list if still needed.
- Carry the declarations into the appropriate submission files and confirm the author-specific statements.
- Decide and record the APC funding or waiver route before submission.
- Draft the cover letter with journal fit, preprint disclosure, originality statement, author approval, and competing-interest declaration.

Completion gate: all statements that depend on author facts have written confirmation and all required submission fields have a source.

### 7. Validate the submission package

- Compile from a clean directory with the journal-compatible toolchain.
- Check citations, references, figures, tables, captions, fonts, file sizes, line/page numbering, and rendered pages.
- Verify double-anonymous files for author name, email, affiliation, ORCID, acknowledgements, PDF metadata, and unnecessary identity-revealing links.
- Re-run numerical and terminology checks against validated outputs.
- Recheck the live CMS instructions, APC, licence, peer-review, preprint, and AI policies on the submission date.

Completion gate: a clean, internally consistent package passes both repository validation and the journal checklist.

### 8. Obtain author approval and submit

- Present the final manuscript, title page, cover letter, declarations, supplement list, word count, and submission checklist for author approval.
- Submit only after the author confirms the factual declarations, APC/waiver choice, final title, affiliation, and corresponding-author details.
- Record the submitted version and status in `process_log.json`. Keep the portal submission ID and local file checksums in `submission/RECEIPT.md` and its companion checksum list.

## Proposed directory contents

Files should be added only as each preparation stage begins:

```text
article_cms/
  README.md                 Requirements, plan, and readiness record
  manuscript.tex            CMS-formatted working draft
  manuscript.pdf            Compiled working draft
  sn-jnl.cls                Springer Nature document class
  sn-basic.bst              Springer Nature author–year bibliography style
  title-page.tex            Author-identifying title page
  bibliography.bib          Submission bibliography
  cover-letter.md           Author-reviewed cover letter source
  submission-checklist.md   Requirement-by-requirement evidence
  review/
    round-01-reviewer-report.md  Simulated reviewer report
    round-01-author-response.md  Point-by-point response and revision record
  figures/                  Figure sources and eventual upload files
  tables/                   Editable table inputs
  supplement/               Only material explicitly included in submission
  manifest.json             Submission file hashes and provenance
```

The submission checklist tracks which stages are complete. The final upload layout depends on the portal fields at submission.
