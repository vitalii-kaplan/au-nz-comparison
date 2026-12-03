# Supplementary data guide

These six files accompany the 2022–2025 comparison of recorded student visa decisions. They cover seven Australian sectors and the categories pooled in New Zealand's offshore releases. [Manuscript](../manuscript.pdf) · [Country-to-Visa source archive](https://doi.org/10.5281/zenodo.21446641)

## Supporting results

1. [Australian sector totals](additional-file-1-australian-sector-totals.csv) gives grants, refusals and decision totals before origin harmonisation. Sector shares are percentages of the 1,179,712 decisions selected before harmonisation. Each grant rate is a percentage calculated within its own sector.
2. [Origin-specific results](additional-file-2-origin-specific-results.csv) gives counts, rates, differences, intervals, ratios and tests for all 177 matched origins. Rates and rate differences are proportions. A difference of `0.10` is 10 percentage points. Positive differences indicate higher recorded rates in Australia. `p_value` is unadjusted, `bh_q_value` is Benjamini–Hochberg adjusted, and `fdr_significant` marks differences supported at the 0.05 false-discovery-rate threshold. `continuity_correction` records the zero-cell adjustment used for ratio estimates where applicable.
3. [Pooled model diagnostics](additional-file-3-model-diagnostics.csv) describes convergence, the covariance estimator, dispersion and other checks for the pooled origin fixed-effects model. The nine named exclusions had only positive or only negative recorded outcomes across the included decisions.
4. [Influential observations](additional-file-4-influential-observations.csv) ranks the 20 most influential observations in the pooled model by Cook's distance. Each row describes one pooled origin–destination observation and reports its fitted approval probability, deviance residual and leverage.
5. [Minimum-decision sensitivity](additional-file-5-minimum-decision-sensitivity.csv) reports four methods at each threshold. The threshold is applied separately to both destinations after pooling years. A threshold of zero retains all 177 matched origins. `included_origin_pairs` counts eligible origins and `n` is the number used by the method. The signed-rank test drops exact zero differences. Paired differences are proportions and correlations are unitless. Blank fields indicate that the statistic was unavailable or inapplicable to that row.

## Harmonised decision counts

[Additional file 6](additional-file-6-harmonised-decision-counts.csv) contains 1,385 rows, one per observed destination, harmonised applicant origin and calendar year. A missing row means that the origin–year combination is unobserved in that destination. Eligibility for paired analyses requires positive totals in both destinations.

| Column | Meaning |
| --- | --- |
| `destination_code`, `destination_country` | AU for Australia and NZ for New Zealand. |
| `year` | Calendar year of decision, 2022 through 2025. |
| `origin_country` | Harmonised published applicant citizenship for Australia or nationality for New Zealand. |
| `positive_decisions` | Australian grants or New Zealand approvals. |
| `negative_decisions` | Australian refusals or New Zealand declines. |
| `decision_total` | Sum of positive and negative decisions. Withdrawals and other outcomes are outside this denominator. |
| `approval_rate` | Positive decisions divided by the decision total, expressed as a proportion from zero to one. |

To reproduce the overall approval rates, sum positive decisions and total decisions by destination, then divide. For the matched-origin comparison, first sum counts across years within each destination and origin. Calculate the two rates for each shared origin and take the unweighted mean of the Australian-minus-New Zealand differences. The underlying records describe decisions, so these counts cannot establish how many distinct applicants submitted requests. [Reproduction instructions](../README.md#reproduce-the-cms-analysis)
