# Round 01 author response

Responses to the [simulated reviewer reports](round-01-reviewer-report.md) on [frozen Draft 01](draft-01.md). The changes below appear in the [working manuscript](../manuscript.tex) and its [compiled PDF](../manuscript.pdf).

## Reviewer 1 — Comparative migration studies

1. **Why compare Australia and New Zealand?** The Introduction now explains why the shared origins make these two offshore visa systems informative to compare. It also distinguishes Australia's course-sector reporting from New Zealand's pooled visa categories and limits the comparison to the populations represented in those records.
2. **State the contribution before listing the analyses.** The Introduction now describes the combination of shared approval patterns and gaps that go in both directions. One central question then connects to all five original research questions, from the overall decision populations to the paired comparison, cross-destination association, origin-specific differences, and fixed-effects model. The Literature Review connects completed decisions to the wider study of student mobility.
3. **Use the origin–destination pair descriptively.** The Introduction now identifies the pair as the unit for describing recorded approval rates. The Discussion explains how the joint pattern motivates further research into applicant composition and decision processes, and the Conclusion states that implication once.

### Minor comments

1. The abstract opens by connecting the comparative question to the mean gap across matched origins. It retains the statement that the adjusted interval includes zero.
2. The Literature Review consolidates the discussion of applications, completed decisions, enrolment, and post-study pathways. The keywords spell out “international student mobility.”

## Reviewer 2 — Administrative data and visa programme comparability

1. **Coverage beside the result.** The paired Results section states that the estimate compares the recorded populations and that their course and sponsorship mixes can differ within an origin. It points to the [supplementary Australian sector counts, shares, and grant rates](../Improvements.md#current-australian-sector-totals-and-scope-sensitivity). The Sensitivity Analysis compares the two Australian filters on the same 176 origins.
2. **Sponsored categories and the 2025 wording.** The seven-sector main analysis includes Foreign Affairs or Defence. The crosswalk identifies MFAT-funded study as a partial counterpart to Foreign Affairs sponsorship and explains the separate Defence component. The paragraph after the crosswalk distinguishes the NZ route funded by the student's home government and records the unresolved 2025 coverage question.
3. **Side-by-side definitions.** The new Data table gives the exact Australian filters and compares offshore timing, applicant role, published origin concepts, visa coverage, decision years, unit of analysis and denominator. The adjacent text explains the NZ dependent-route evidence and the absence of an applicant-role field.

### Minor comments

1. The harmonisation paragraph reconciles the 1,179,712 pre-harmonisation Australian decisions with the 1,179,649 retained decisions and identifies the 63 exclusions. The Results distinguish the matched subset.
2. Data Availability gives the source DOI, analysis configuration, and the path to the [rebuild command and output manifest](../README.md). The submitted source revision still needs a commit or release citation once the seven-sector working version is recorded in version control.

## Reviewer 3 — Statistical methods

1. **Inferential target.** The Methods distinguish the observed mean for the 177 matched origins from the uncertainty calculations. The origin-level procedures use a working model of independent origin pairs observed under the same coverage and matching rules. The stated limits on sector mix, applicant composition and dependence remain.
2. **Direction and magnitude under thresholds.** The Abstract, Sensitivity Analysis and Discussion report both the positive direction and the reduction from 11.52 points to 6.27–7.65 points on the restricted sets. The Methods and Results describe how each threshold changes the origins receiving equal weight. In the seven-sector analysis, all three restricted median intervals also exclude zero.
3. **Role of the regression.** The Methods explain that decision denominators enter the grouped fit and equal weighting enters when averaging predictions over the 168 retained origins. The Results and Discussion treat the contrast as a secondary summary under a common destination coefficient and explain what the dispersion and influence diagnostics show. The conditional request for influence refits applies if the model carries a substantive claim beyond that fitted summary.

### Minor comments

1. The Methods state both exclusion rules where they apply. The signed-rank and regression samples each contain 168 origins. The same nine origins happen to be omitted under both rules in the seven-sector data. The direct estimate retains all 177.
2. The Methods now state the normal approximation used in the paired mean procedure and the symmetry assumption for signed-rank inference.
3. The Results give the display rule for both the table and forest plot and identify their intervals as pointwise. The Methods distinguish those intervals from the Benjamini–Hochberg adjustment across all 177 tests.

## Reviewer 4 — Student mobility policy and country-level findings

The author deferred this report in this revision.

## Reviewer 5 — Computational reproducibility

1. **Rebuild entry point.** The Methods describe the seven-sector workflow. The [CMS rebuild instructions](../README.md#reproduce-the-cms-analysis) give the input DOI, prerequisites, exact command, output directory, and expected matched count and mean. The general scripts page now presents the CMS command first.
2. **Access to complete results.** The instructions give the paths to the complete country-results CSV and checksum manifest generated by the rebuild. We ran the documented command in an isolated copy of the working sources with the archived inputs and no prepared tables or analysis outputs. The rebuild matched all 64 registered artifact hashes. The exact submission commit or release will be cited when the submission revision is recorded.

### Minor comments

1. The instructions distinguish verifying the frozen review PDF from checking regenerated numerical outputs and compiling a new PDF.
2. The rebuild instructions link the prepared-table schema, which defines the legacy `Total applications` field.

## Reviewer 6 — Quantitative presentation

1. **Two comparisons.** The Discussion presents the roughly 1.8-point difference between destination-wide decision-weighted rates alongside the 11.52-point comparison of equally weighted matched origins, with an explanation of how each is calculated.
2. **Figures.** The ordered differences and scatterplot remain in the main text. The ordered plot caption identifies the mean and median by line style and explains the bands. The choice of supplementary figures is reserved for the word-limit edit.
3. **Extreme point.** The Results already give the counts underlying Djibouti's 100-point difference, six decisions in Australia and one in New Zealand.

### Minor comments

1. The Methods and Results headings now use “Association Between Destination Approval Rates.”
2. The scatterplot caption states that points above the equality line have higher recorded rates in Australia.
