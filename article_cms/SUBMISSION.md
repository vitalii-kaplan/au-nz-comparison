# Comparative Migration Studies submission guide

**Technical-check follow-up on 8 December 2026.** Editorial Support confirmed that it found the uploaded ZIP and requested LaTeX files without nested folders and separate manuscript, figure and table uploads. For this amendment, `submission/separate-upload/` contains the flat anonymised ZIP, numbered TIFF figures and numbered CSV tables. The prior ZIP upload instructions below describe the original submission. See `submission/TECHNICAL_CHECK_REPLY.md` for the current draft and validation details.

**Status on 7 December 2026.** CMS returned submission version 1.0 to the submitting author's menu during technical checks and requested an editable manuscript within two days of receipt. The local LaTeX ZIP is complete and passes its archive-integrity check, but the earlier portal evidence did not show whether the ZIP remained attached or was classified as the editable manuscript. Re-upload `submission/anonymised-manuscript.zip` in the manuscript-upload field, inspect the newly compiled PDF, and resubmit without changing anything else. The local record in `submission/RECEIPT.md` preserves the portal status, submission ID, PDF comparison, file checksums and amendment request. The prepared reply is in `submission/TECHNICAL_CHECK_REPLY.md` and has not been sent.

Research Square confirmed enrolment in the optional In Review service for this submission. Posting is unconfirmed. If the author chooses to opt out, the action must occur before posting. See the local receipt for the email record. [Opt-out instructions](https://support.springernature.com/en/support/solutions/articles/6000271849-can-i-opt-out-of-in-review-through-my-research-square-account-)

Requirements checked on 3 December 2026 for an **Original Article**. The [author-identified working manuscript](manuscript.pdf) is 35 pages and approximately **8,237 words**, including references, table text, captions, figure labels and the Additional files descriptions. The count excludes page and line numbers. That leaves about **763 words** below the journal's 9,000-word limit. The portal-generated anonymous review PDF has 34 pages.

## Journal requirements

- **Manuscript.** Submit editable LaTeX and its dependencies. CMS specifies pdfLaTeX with TeX Live 2021 for its submission build. Use double spacing, page and line numbering, a citation-free abstract, three to ten keywords and author–year references. Define recurring abbreviations and provide the requested abbreviation list. The title page needs the author name, institutional address, email and corresponding-author designation. [Original Article instructions](https://link.springer.com/journal/40878/submission-guidelines/original-articles)
- **Declarations and data.** Include data and materials availability, competing interests, funding, author contributions and acknowledgements. Use persistent identifiers for public data. Confirm the wording of the AI disclosure with the author, including writing and figure preparation as applicable. [Original Article instructions](https://link.springer.com/journal/40878/submission-guidelines/original-articles#declarations) · [Springer Nature AI policy](https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation)
- **Figures, tables and supplements.** Keep titles to 15 words and legends to 300 words. Upload figures in citation order, one file per composite figure, with embedded fonts and a 10 MB limit per file. Vector PDF is preferred for vector figures. Keep tables editable and free of colour or shading. Cite additional files in sequence and keep each below the journal's 20 MB cap. [Original Article instructions](https://link.springer.com/journal/40878/submission-guidelines/original-articles#preparing-figures)
- **Cover letter and review.** Explain journal fit and flag relevant policy issues and competing interests. Confirm author approval and the manuscript's publication and submission status. CMS uses double-anonymous review and requires an author to make the submission. [Submission guidelines](https://link.springer.com/journal/40878/submission-guidelines)
- **Fees and licence.** The listed APC is GBP 1,040, USD 1,490 or EUR 1,240, plus applicable tax. The charge is determined at acceptance. Request any discretionary waiver or discount at initial submission. CMS lists CC BY 4.0 and CC BY-NC-ND 4.0 publication licences. [Fees and funding](https://link.springer.com/journal/40878/submission-guidelines#fees-and-funding) · [Licensing and copyright](https://link.springer.com/journal/40878/submission-guidelines#licensing-and-copyright)

## Preparation order

1. **Create the review copy and title page.** Start from [manuscript.tex](manuscript.tex). Remove direct identifiers from the review source and compiled PDF, including the author block, email, ORCID, author initials in contributions and PDF metadata. Put identifying material in the appropriate editor-facing files or fields. Follow the [repository and preprint instructions](#repository-and-preprint-during-review) below. The [author-identified working manuscript](manuscript.pdf) is the baseline for comparison.
2. **Package the graphics, tables and supporting evidence.** The seven standalone vector PDFs are in [figures](figures/) and the supporting CSVs are in [supplements](supplements/). The editable manuscript tables use shorter titles where needed and plain numeric entries. The country-specific results table states its selection rule in the note. Include the LaTeX sources needed for a clean build. Check that each cited path resolves in the shared submission revision and record the code commit or release. [Reproduction and export instructions](../scripts/README.md#article-publication-generators)
3. **Prepare the cover letter and portal metadata.** Describe the article's contribution to comparative migration research. Disclose the earlier Zenodo preprint (DOI 10.5281/zenodo.23739706, CC BY 4.0) and explain the difference in scope. The preprint used Australia's Higher Education Sector and the CMS article uses seven sectors. Confirm the affiliation and institutional address, declarations, AI disclosure and APC coverage or waiver choice with the author. [Earlier preprint](https://doi.org/10.5281/zenodo.23739706) · [Springer preprint policy](https://link.springer.com/brands/springer/journal-policies#Preprints)
4. **Validate the package and review the portal PDF.** Reproduce the seven-sector results and run the tests from the archived source inputs. Compile the submission copy from a clean directory using the journal-compatible toolchain. Check the final word count, references, figures, tables and anonymity. In the signed-in portal, verify which files reviewers will see and inspect the generated PDF before the author submits. Record the approved file set and hashes locally. [CMS submission portal](https://submission.springernature.com/new-submission/40878/3)

## Repository and preprint during review

- **Reviewer-facing files.** Omit the repository subsection, the named GitHub URL and its repository citation. Enter the data availability statement in the portal field as instructed there. Cite Additional file 6 for the harmonised counts and Additional files 1–5 for supporting results in the manuscript. Keep the Country-to-Visa source citation and cite earlier research in the third person. Remove the link to the author-identified working PDF from any reviewer-facing copy of the supplementary data guide. If code is shared with reviewers, provide a clean archive and check the files and metadata for identifiers. [Springer Nature double-anonymous submission instructions](https://www.springernature.com/gp/snapp/submitting/how-to-submit/double-anonymous)
- **Editor-facing materials.** Give the editor the full GitHub URL in an editor-only field or cover letter. Disclose the earlier preprint DOI, licence and difference in scope. Verify file visibility in the signed-in portal before submission. [Springer preprint policy](https://link.springer.com/brands/springer/journal-policies#Preprints)
- **Author-identified and publication versions.** Keep the full GitHub reference in the author-identified working manuscript. Restore it in the publication version and cite the exact code release or commit where available.

## Local submission files

- Upload `submission/anonymised-manuscript.zip` in the portal's anonymised manuscript field. It contains the editable LaTeX source and its dependencies. The title page, cover letter and six supplementary CSVs go in their separate fields.
- `submission/reviewer/manuscript.pdf` is the local review PDF. `submission/reviewer/latex/` contains the editable manuscript, review bibliography, template dependencies, seven figure PDFs and editable tables. `submission/reviewer/additional-files/` contains the six CSVs and the review version of the data guide.
- `submission/editor-only/title-page.pdf` and `submission/editor-only/cover-letter.pdf` are the editor-facing upload files. Their editable LaTeX sources are in the same directory. Use the [working manuscript's declarations](manuscript.tex) for the portal fields and confirm the APC arrangements before submitting. The public guidelines list no signature requirement for either PDF. Follow any separate confirmation the portal requests. [CMS submission guidelines](https://link.springer.com/journal/40878/submission-guidelines#cover-letter)
- Rebuild the reviewer files from the repository root with `python3 scripts/prepare_cms_review.py`. The working files under `submission/` are local and excluded from Git. Upload only the files requested in the relevant portal fields and check the preview for reviewer visibility.

Run the full reproduction and test command from the repository root.

```sh
python3 scripts/reproduce_article.py --au-scope all-sectors --run-tests --build-pdf
```

## Figure upload order

1. [Decision volumes by origin](figures/decision_volume_log10_bins.pdf)
2. [Distributions of approval rates and decision volumes](figures/descriptive_ecdfs.pdf)
3. [Ordered matched-origin differences](figures/matched_difference_distribution.pdf)
4. [Approval-rate concordance](figures/approval_rate_concordance.pdf)
5. [Selected origin-specific differences](figures/country_difference_forest.pdf)
6. [Origin-adjusted probabilities and contrast](figures/pooled_standardized_probabilities.pdf)
7. [Minimum-decision sensitivity](figures/threshold_sensitivity.pdf)

## Additional file upload order

1. [Australian sector totals](supplements/additional-file-1-australian-sector-totals.csv) contains seven pre-harmonisation sector rows. Shares and grant rates are percentages.
2. [Origin-specific results](supplements/additional-file-2-origin-specific-results.csv) contains all 177 matched origins. Rates and rate differences are proportions. The columns `p_value` and `bh_q_value` report the unadjusted and Benjamini–Hochberg-adjusted values.
3. [Pooled model diagnostics](supplements/additional-file-3-model-diagnostics.csv) contains the fit checks and exclusion details for the pooled origin fixed-effects model.
4. [Influential observations](supplements/additional-file-4-influential-observations.csv) contains its 20 observations with the largest Cook's distances.
5. [Minimum-decision sensitivity](supplements/additional-file-5-minimum-decision-sensitivity.csv) reports the four methods at each of four thresholds, with origin and destination decision counts. Paired rate differences are proportions.
6. [Harmonised decision counts](supplements/additional-file-6-harmonised-decision-counts.csv) contains the 1,385 observed destination–origin–year records used for analysis.

The [supplementary data guide](supplements/README.md) documents the six files and defines the fields in the harmonised data. The diagnostics and influence files are two parts of the same supporting result. No separate file is prepared for the comparison of six versus seven Australian sectors.
