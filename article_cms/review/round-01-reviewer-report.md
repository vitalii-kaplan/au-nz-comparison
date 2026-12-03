# Round 01 simulated peer review

**Manuscript** — *Comparison of Student Visa Decision Outcomes Between Australia and New Zealand Across Applicant-Origin Countries*

**Version reviewed** — [Frozen Draft 01](draft-01.md), 2 December 2026. Page and line references are to the [39-page review PDF](draft-01.pdf). The draft and all inputs listed in its [checksum manifest](draft-01.sha256) matched their recorded hashes.

These are six simulated reports for *Comparative Migration Studies*. The statistical report follows the repository's [reviewer guide](../../agents/STATISTICS_REVIEWER.md). The [improvement notes](../Improvements.md), [design audit](../design-audit.md), and [NZ sector evidence](../nz-sector-evidence.md) informed the assessment. Historical analyses in those notes serve as background. The estimates under review are from the frozen six-sector version.

## Reviewer 1 — Comparative migration studies

The article compares the outcomes of offshore student visa decisions across 176 published applicant origins represented in Australia and New Zealand. Its strongest contribution is to document two patterns in the same comparison. Origins with relatively high approval rates in one destination tend to have high rates in the other, yet some origins have large gaps in either direction. Student visa decisions are a credible subject for comparative migration research because they record one point at which states govern access to study. The paper fits the journal's comparative scope. I would ask for a clearer account of what the study changes about how migration researchers interpret published decision statistics. [CMS aims and scope](https://link.springer.com/journal/40878/aims-and-scope)

### Major comments

1. **Explain what makes these two destinations an informative comparison** (Introduction, pp. 2–4). The paper explains why visas matter and why these data can be compared, but the reader learns little about why Australia and New Zealand are an especially informative pair for this question. Give a brief, sourced rationale for comparing these student mobility gateways and identify the relevant common ground and institutional differences. Connect that rationale to the analysis of shared origins. A long account of each system's policy history would distract from the question.
2. **State the substantive contribution before listing the analyses** (Introduction and Literature Review, pp. 3–7). The five research questions currently read like a table of contents for the statistical procedures. I would organise the argument around how much of the pattern is shared across destinations and where it diverges within the same published origins. Use the closest comparative or visa-policy studies to explain why completed decision outcomes add evidence beyond applications or enrolments. The absence of a previous study of this exact country pair establishes the setting but leaves the broader contribution implicit.
3. **Use the origin–destination pair consistently as a unit of description** (Introduction, p. 3, lines 99–109; Discussion, pp. 28–29; Conclusion, p. 31). The introduction moves from differences in observed rates to a claim about the unit any explanation must use. The discussion and conclusion are more careful. Carry that narrower interpretation back to the introduction. Show what the joint pattern of concordance and heterogeneous gaps motivates researchers to investigate about applicant selection and processing. Examples should illustrate the observed patterns without implying that nationality itself predicts an individual's outcome or that either administration applies a particular practice.

### Minor comments

1. The abstract opens immediately with the estimate. Give the comparative question in a short opening clause so readers know why holding the published origin label constant matters (p. 1).
2. The literature review returns several times to policy, enrolment, and post-study pathways. Merge the overlapping paragraphs and preserve the distinction between completed decisions and realised mobility (pp. 5–7). Spell out or remove the keyword “ISM” (p. 1).

**Recommendation — Major revision.** The empirical comparison is worth publishing if the article makes its migration contribution legible without asking readers to infer it from the list of methods.

## Reviewer 2 — Administrative data and visa programme comparability

The author has done substantial work to align periods, preserve the original counts, and document the matching procedure. I accept the comparison as a description of the two specified administrative populations. My concern is that a reader could still interpret a matched origin as having an equivalent population at risk of a refusal in each destination. The major revision is to make the population differences visible beside the results they qualify.

### Major comments

1. **Put the scope of the visa coverage crosswalk in the results as well as the Data section** (Table 3, p. 10; paired results, p. 22; Limitations, p. 30). Table 3 uses the careful label “potential overlap.” Keep that distinction in the interpretation of the main gap. The listed NZ routes provide evidence of eligibility for comparable study. They do not identify the volume or mix of comparable courses within an origin. State explicitly that the AUS pooled rate mixes six course sectors and that the NZ pooled rate can reflect a different mix. Report the observed decision shares and grant rates for the six Australian sectors in a compact supplement using the existing audit. This would show why the coverage distinction can matter while preserving the primary six-sector design.
2. **Reconcile the treatment of sponsored routes and the 2025 wording** (Data, pp. 8–10). Australia excludes its combined Foreign Affairs or Defence category because it is defined by sponsorship across course types. NZ explicitly lists its MFAT-funded scholarship route, and the 2025 description additionally names Foreign Government Supported Student visas. Explain this asymmetry in the text immediately following Table 3. Say whether the source descriptions establish a change in coverage or only a change in wording. If the distinction remains unresolved, state that the data cannot settle it and avoid assuming uniform coverage across the pooled period. An annual outcomes analysis can remain separate.
3. **Provide a side-by-side definition of the selected records** (Data, pp. 8–11). Specify the exact Australian location and applicant-role filters, the time at which location is measured if documented, and the origin concept used by each source. Explain that NZ's role coverage is inferred from the listed visa categories, since there is no row-level applicant-role flag. List the period, unit, decision denominator, and category scope for both sides in one place. M49 harmonisation aligns names. Administrative definitions such as citizenship and nationality still need to be reported as supplied. Where equivalence is undocumented, give the two definitions and say what remains uncertain.

### Minor comments

1. Keep the preparation totals in Table 2 clearly distinguished from the harmonised totals and matched subset. The 63 excluded Australian decisions provide a short reconciliation to the post-harmonisation total (pp. 9, 11 and 20).
2. Give the dataset DOI and a release or commit for the six-sector reproduction instructions in Data Availability. A repository landing page can lead readers to a different configuration from the one used in the article (p. 31).

**Recommendation — Major revision.** The source definitions support a bounded comparison of recorded decisions. The crosswalk and accounting already provide much of the evidence needed to make that boundary clear.

## Reviewer 3 — Statistical methods

The primary result is the equal-origin mean difference of 9.91 percentage points across 176 matched origins. The calculations address the stated descriptive question. The adjusted contrast of 4.8 points summarises a fitted model on 167 origins. I would retain the direct comparison as the lead result and give the fitted contrast a secondary role. The central statistical issues concern interpretation of the intervals, changes in magnitude with the denominator restrictions, and the adequacy of a common destination coefficient.

### Major comments

1. **Define the target of inference for a near-enumeration of the available data** (Methods §§4.5 and 4.9, pp. 15–19). The 9.91-point mean is observed for the 176 matched origins within the included releases. The interval does not measure uncertainty in the arithmetic mean of those published values. Explain what hypothetical replication or exchangeability assumption gives the origin-level intervals and tests their interpretation. If inference to a broader population of origins is not intended, describe these as working-model summaries and lead with the observed distribution, coverage and sign counts. The existing caveats on sector and applicant mix should be kept.
2. **Distinguish persistence of direction from stability of magnitude** (Table 10 and Fig. 7, pp. 27–28; Abstract, p. 1). The mean is 9.91 points across 176 origins and 5.37 points across 58 origins with at least 100 decisions in each destination. The restricted medians remain positive, but all three restricted bootstrap intervals include zero. Thresholds alter which origins receive equal weight. Report both the persistent positive mean and the meaningful change in magnitude, without attributing the change solely to noisy small denominators.
3. **Explain what the adjusted model actually adds** (Methods §4.8, p. 18; Results §5.6, pp. 25–27). The fit uses grouped decision counts and imposes a common destination log-odds coefficient. Equal weights enter when averaging fitted probabilities over the retained origins. The resulting contrast cannot be read as the original paired mean with origin differences removed. The dispersion ratio of 54.34 and the reported influence diagnostics make this distinction important. Present the adjusted result as a model-dependent summary and state that cluster-robust uncertainty does not resolve the heterogeneity of the fitted association. If the model is to carry substantive weight, check whether refitting after dropping each of the three flagged origins changes the contrast materially. Remove both destination rows for each omitted origin. Use the refits as influence diagnostics, with the full-data fit as the reported model.

### Minor comments

1. The signed-rank test drops exact zero differences. The fixed-effects model drops origins whose decisions are all positive or all negative across both destinations. These rules happen to select the same 167 origins in this dataset, as confirmed against the matched counts, but their purposes differ. State each rule where it applies and keep all 176 origins in the direct mean (pp. 15, 18 and 22).
2. Revise the claim that the paired t procedure has “stronger distributional assumptions” than signed-rank (p. 15, lines 680–684). The procedures have different targets and assumptions. State the approximation used for mean inference and the symmetry condition for signed-rank.
3. Table 8 and Fig. 5 display large absolute differences after a denominator restriction, while the 55 adjusted findings come from the full family of 176 tests. Specify the display rule in the Results paragraph and label the Newcombe intervals as pointwise. BH-adjusted tests do not turn those displayed intervals into simultaneous intervals or certify a ranking (pp. 24–25).

### Checks and revision priorities

- **Required.** Clarify the target of inference and make the change in threshold magnitudes visible. Rerun the three origin-level influence checks if the revised text uses the regression to support a substantive claim beyond a fitted summary.
- **Optional.** Report the allocation of large residuals across origins in the supplement if space allows.
- **Strengths.** The main effect is reported on an interpretable scale. The ordered plot and sign counts show heterogeneity directly. The manuscript specifies the decision denominator, the multiple-testing family, and the fitted model's coverage.

**Recommendation — Major revision.** The primary descriptive finding stands. The revision should clarify the limits of the inferential summaries and align the weight given to the model with the fit diagnostics.

## Reviewer 4 — Student mobility policy and country-level findings

The country-level results are the part I would return to as a reader working on student mobility. They show how misleading it would be to apply the overall Australian-minus-New Zealand average to any particular origin. I would revise how the paper selects and discusses country examples so that policy readers can use them with the appropriate context.

### Major comments

1. **Show both directions across the full set before discussing selected countries** (Results §5.5, pp. 24–25; Discussion, p. 29, lines 1289–1293). The abstract and discussion report 55 differences after multiple-testing adjustment. The complete results show that 41 favour Australia and 14 favour New Zealand. Include that split to tell the reader something about the findings beyond the number of tests that passed a threshold. Keep it alongside the 105 positive, 62 negative and nine equal observed differences across all 176 origins. The two counts describe different aspects of the same results.
2. **Explain why the examples are informative** (Results §§5.3 and 5.5, pp. 22–25). The largest displayed positive gap in Table 8 is for Afghanistan, with 66 Australian and 71 New Zealand decisions. Bangladesh shows a large positive gap with 31,142 and 1,982 decisions, respectively. Reporting these examples with both denominators and intervals would show how support for an estimate varies even among conspicuous gaps. The manuscript already explains that the table is restricted to origins with at least 50 decisions per destination. Carry that qualification into any example mentioned outside the Results.
3. **Spell out the practical interpretation for a policy reader** (Discussion and Limitations, pp. 29–30). The paper lists several plausible explanations, but it could be more specific about the next evidentiary step. Explain which records would help examine differences in the mix of applicants and which would help examine the decision process. For example, comparable programme and provider fields would clarify composition, while documentation requirements and decision reasons would help investigate processing. This is a request to sharpen the implications of the existing evidence. The present country contrasts give a basis for choosing where to investigate.

### Minor comments

1. Use “higher recorded approval rates for applicants of the published origin” in examples where naming the country alone could make the country sound like the applicant or the decision-maker (pp. 24–25).
2. Where a passage describes significance, keep the size of the difference in percentage points nearby. For readers interested in policy, the effect estimates and the decision counts are more informative than the adjusted values alone (Table 8, p. 25).

**Recommendation — Minor revision.** I would keep the analysis and ask for a clearer, more usable presentation of the country-level findings.

## Reviewer 5 — Computational reproducibility

The manuscript gives the source DOI, describes the treatment of unobserved origins, and distinguishes archived inputs from derived tables. The submission package should let an outside reader retrieve the exact analysis behind this version. I checked the documented entry points and the file layout against the draft record.

### Major comments

1. **Make the CMS rebuild the first command a reader sees** (Methods §4.2, pp. 12–13; Data Availability, p. 31, lines 1408–1415). The manuscript sends readers to the scripts README. That page starts with a command that defaults to the earlier Higher Education analysis, with the CMS option documented below. Give the exact `--au-scope six-course-sectors` command in the submission's linked reproducibility instructions, along with the input DOI, prerequisites, output directory, and one or two expected headline results. This makes a wrong-scope rebuild easy to detect.
2. **Provide a versioned way to access the table behind the figures and country claims** (Results §5.5, pp. 24–25; Data Availability, p. 31). Table 8's note refers to a complete table of 176 origins. The full machine-readable results and several inputs to the draft checksum list live under an ignored results directory. A fresh checkout needs either a rebuild or an external copy of those outputs. Link the complete country-results table and its manifest in a versioned release or supplement. If those files will be provided through regeneration alone, state the exact relative paths and the command needed to create them.

### Minor comments

1. Differentiate verification of the exact review PDF from rerunning the analysis and compiling a fresh PDF. The current checksum record is useful for identifying the frozen files, while the reproduction instructions should tell readers how to compare regenerated numerical outputs (Data Availability, p. 31).
2. Link the existing output schema from the CMS rebuild instructions. Its definition of the legacy `Total applications` field is easy to miss when starting from the prepared file, and the schema explains how to read it (Data §3.3, pp. 10–11).

**Recommendation — Minor revision.** I would ask for a reproducibility check from a clean checkout of the submission revision, including confirmation that the CMS command produces the 176-origin table and the expected paired mean.

## Reviewer 6 — Quantitative presentation for a general journal audience

I understood the results after reading the Methods and going back through the figures. A journal reader should be able to follow the argument on a first pass. I would concentrate the main text on the different questions answered by the aggregate rates, the matched-origin differences and the cross-destination association.

### Major comments

1. **Explain the two headline comparisons together** (Tables 5 and 6, pp. 20 and 22; Discussion, p. 28). The decision-weighted rates of 82.9% and 81.3% differ by about 1.6 points, while the equal-origin mean difference is 9.91 points. Readers can easily mistake these for two estimates of the same gap. Put the numbers together with one sentence explaining that the first comparison counts each decision and uses each destination's full recorded population, while the second gives each shared origin one vote. The manuscript does not need to estimate how much each of those design choices accounts for.
2. **Build the results around two figures with distinct jobs** (Figures 1–5, pp. 21–26). The ordered differences in Figure 3 are the clearest display of the main result. The equality line in Figure 4 answers a different visual question by showing how two positively associated sets of rates can still differ. Keep those figures prominent. Consider moving the detailed denominator distributions and one of the two displays of selected country effects to supplementary material. In Figure 3, distinguish the confidence bands from the origin points with line styles or text labels that remain clear in grayscale.
3. **Show the evidence behind extreme points** (Results §5.3 and Figure 3, pp. 22–23). The rightmost point can dominate the plot. In the complete matched results it is a 100-point difference based on six Australian decisions and one New Zealand decision. State the denominators in the text or use a caption note that identifies the support for the extreme points. This would make the figure's message about variation harder to misread.

### Minor comments

1. Rename “Concordance” to “Association between destination approval rates” or explain in the heading what the word means here. The current Results paragraph makes the important distinction between correlation and agreement, but the reader encounters the heading first (Results §5.4, p. 22).
2. In the cross-destination scatterplot, state in the caption that points above the equality line have higher recorded rates in Australia. This would make the figure self-contained (Figure 4, p. 24).

**Recommendation — Minor revision.** The paper already contains the results it needs. A tighter sequence of tables and figures and a clearer explanation of the denominators would improve the article substantially.
