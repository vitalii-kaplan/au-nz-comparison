# Improvements before simulated review

**Current study.** The CMS manuscript uses the six Australian course-based sectors throughout. The earlier Higher Education comparisons below document why the scope was revisited. The current analytical outputs live under `data/results/cms-six-sector/`.

## 1. Justify and test the Australian record selection

**Author’s concern.** We retain all country-level rows from the selected New Zealand releases and compare them with a sector-filtered subset of the Australian source. The manuscript documents the Australian filter, but its rationale and influence on the results need evidence.

**Source check, 2 December 2026.** Immigration New Zealand publishes offshore approvals and declines by applicant nationality and decision year. Each country, territory, or special administrative region has a single row within the annual table. The visa categories appear in the coverage notes, while the published counts pool those categories. The four extracted CSV headers agree with the source pages. There is no row or column for visa category, education level, sector, or provider that would let us isolate a New Zealand higher-education subset. [2022 release](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/offshore-student-visa-application-decisions-for-2022/) · [2023 release](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/offshore-student-visa-application-decisions-for-2023/) · [2024 release](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/overseas-student-visa-application-decisions-for-2024/) · [2025 release](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/overseas-student-visa-application-decisions-for-2025/)

The 2022–2024 pages name Fee Paying, Pathway, English Language Studies, MFAT-funded NZ Scholarship, and Exchange Student visas. The 2025 page explicitly adds Foreign Government Supported Student visas to its coverage description. Whether the underlying coverage changed remains unresolved. Even Fee Paying Student Visa outcomes alone would not identify higher education because that visa also covers school-level study. The Migration Data Explorer is a separate product that advertises breakdowns by visa type, nationality and year. Availability of the joint education-level and offshore breakdown needed for this study remains unverified. [INZ Fee Paying Student Visa](https://www.immigration.govt.nz/visas/fee-paying-student-visa/) · [INZ Migration Data Explorer](https://www.immigration.govt.nz/about-us/research-and-statistics/immigration-statistics/statistics/)

**Exploratory sector check.** With NZ counts and the same 173 matched origins held fixed, the equally weighted mean AU–NZ gap depends on Australian sector coverage:

| Australian scope | Mean gap (percentage points) | Origins where NZ was higher |
| --- | ---: | ---: |
| Higher Education only | +16.32 | 32 |
| Higher Education plus Postgraduate Research | +17.89 | 30 |
| All seven sectors | +11.81 | 54 |

The average direction holds across these specifications. Its magnitude and the origin-level pattern change. The check reproduces the baseline Australian counts for all 173 origins and measures sensitivity to Australian scope. The figures remain exploratory. [Diagnostic method and complete summaries](design-audit.md#exploratory-australian-sector-sensitivity)

**Implemented in CMS.** The Data section now states the offshore, primary-applicant and six-sector Australian scope, describes category pooling in NZ, and includes the sourced sector crosswalk. Limitations explains why the estimated gap applies to the observed populations and why a common sector mix remains unverified.

## 2. New Zealand visa categories in Australian sector terms

See the [six-sector evidence table and original INZ release snapshots](nz-sector-evidence.md) for the article rationale and the strength of evidence behind each overlap.

INZ describes the annual releases as outcomes for applicants outside New Zealand when they applied, grouped by nationality and calendar year of decision. The release categories describe visa types, including routes defined by funding or programme arrangements. Australia's sectors mostly describe the main course of study and include one sponsorship-based sector. The table maps possible overlap using official definitions. The annual INZ counts provide no sector shares or case-level information to apply this mapping to the data. [INZ annual release index](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/) · [Home Affairs sector definitions, December 2024](https://www.homeaffairs.gov.au/research-and-stats/files/student-temporary-grad-program-report-dec-2024.pdf#page=6)

| NZ category named in the releases | Possible AU `sector` values from the decision CSV | Basis and limitation |
| --- | --- | --- |
| Fee Paying Student | `Schools Sector`, `Higher Education Sector`, `Vocational Education and Training Sector`, `Postgraduate Research Sector`, `Independent ELICOS Sector` | Fee payment defines the NZ route. The possible AU sector depends on the main course and fee status. [INZ visa guidance](https://www.immigration.govt.nz/visas/fee-paying-student-visa/) |
| Pathway Student | `Schools Sector`, `Independent ELICOS Sector`, `Non-Award Sector`, `Vocational Education and Training Sector`, `Higher Education Sector` | A pathway can span multiple programmes. Australia's main course determines the appropriate comparison for a package. [INZ Pathway Student Visa](https://www.immigration.govt.nz/visas/pathway-student-visa/) · [Study Australia on packaged courses](https://www.studyaustralia.gov.au/en/plan-your-move/your-guide-to-visas/student-visa-subclass-500) |
| English Language Studies Student | `Independent ELICOS Sector` | Closest analogy for stand-alone English study. Packaged English study may fall under the main course sector in Australia. [Home Affairs sector definitions](https://www.homeaffairs.gov.au/research-and-stats/files/student-temporary-grad-program-report-dec-2024.pdf#page=6) |
| MFAT-funded NZ Scholarship Student | `Foreign Affairs or Defence Sector` | Sponsorship analogy for the Foreign Affairs component. The Australian CSV combines Foreign Affairs and Defence in one value. [INZ NZ Government Scholarship Student Visa](https://www.immigration.govt.nz/visas/nz-government-scholarship-student-visa/) |
| Exchange Student | `Schools Sector`, `Non-Award Sector` | Schools for approved secondary exchange and Non-Award for relevant tertiary exchanges. [INZ Exchange Student Visa](https://www.immigration.govt.nz/visas/exchange-student-visa/) · [Study Australia sector overview](https://www.studyaustralia.gov.au/en/plan-your-move/your-guide-to-visas/student-visa-subclass-500) |
| Foreign Government Supported Student, explicitly named in 2025 | `Schools Sector`, `Higher Education Sector`, `Vocational Education and Training Sector`, `Postgraduate Research Sector`, `Independent ELICOS Sector` | Possible course-based counterparts. Home-government funding alone does not qualify a case for Australia's `Foreign Affairs or Defence Sector`. [INZ Foreign Government Supported Student Visa](https://www.immigration.govt.nz/visas/foreign-government-supported-student-visa/) |

The crosswalk establishes that the NZ release scope extends beyond Australian Higher Education in principle. It supports testing a broader Australian comparison. The closest population and sector weights remain unidentified. A separate INZ statistics report publishes some breakdowns by visa criteria or nationality and substream. Those tables do not establish the joint education sector, offshore status, nationality and decision-year counts needed here. [INZ student decisions statistics report](https://www.immigration.govt.nz/assets/inz/documents/statistics/statistics-student-applications-decided.pdf)

### Filters for the comparison

Keep `client_location = 'Outside Australia'` and `applicant_type = 'Primary'` fixed for Australian decisions in calendar years 2022–2025. The second condition is the exact CSV expression for main applicants and excludes rows coded `Secondary`. INZ's study releases list student visa categories and omit the separately defined Dependent Child Student Visa. NZ dependent-route exclusion follows from the published coverage definition. The pooled NZ rows have no applicant-role field for an independent row-level check. [Australian primary and secondary criteria](https://immi.homeaffairs.gov.au/Visa-subsite/files/direction-no-106.pdf#page=3) · [INZ release coverage](https://www.immigration.govt.nz/study/for-education-providers/data-and-processing-times-for-international-student-visas/offshore-student-visa-application-decision-data/) · [INZ Dependent Child Student Visa](https://www.immigration.govt.nz/visas/dependent-child-student-visa/)

The CMS population uses the following Australian filter:

```sql
WHERE client_location = 'Outside Australia'
  AND applicant_type = 'Primary'
  AND sector IN (
    'Foreign Affairs or Defence Sector',
    'Higher Education Sector',
    'Independent ELICOS Sector',
    'Non-Award Sector',
    'Postgraduate Research Sector',
    'Schools Sector',
    'Vocational Education and Training Sector'
  )
```

Apply the existing financial-year and month conversion to select 2022–2025. The combined Australian Foreign Affairs or Defence category uses sponsorship as its defining criterion. The NZ counts do not reveal a sector mix for reweighting.

### Historical scope comparison

Calendar years, offshore status, primary-applicant status and the NZ inputs follow the original comparison. Sector shares and grant rates use the 1,166,181 eligible AU decisions before origin harmonisation. Each share is the sector's decisions divided by that total. Each grant rate divides grants by grants plus refusals within the sector.

| Sector | Decisions | Share | Grant rate |
| --- | ---: | ---: | ---: |
| Higher Education Sector | 737,452 | 63.24% | 86.66% |
| Independent ELICOS Sector | 146,545 | 12.57% | 84.71% |
| Non-Award Sector | 66,511 | 5.70% | 99.51% |
| Postgraduate Research Sector | 21,958 | 1.88% | 97.68% |
| Schools Sector | 34,987 | 3.00% | 90.27% |
| Vocational Education and Training Sector | 158,728 | 13.61% | 52.83% |

After annual origin harmonisation and pooling, the AU table grows from 737,424 to 1,166,118 decisions and from 192 to 205 origins. The decision-weighted AU grant rate falls from 86.66% to 82.86%. The audit records 63 excluded decisions, including 61 `Not Specified`, one `Refugee`, and one unmapped `Netherlands Antilles`.

| Matched comparison | Origins | Mean AU–NZ gap (pp) | Median gap (pp) | AU higher / NZ higher / equal |
| --- | ---: | ---: | ---: | ---: |
| Original Higher Education | 173 | +16.32 | +9.44 | 122 / 32 / 19 |
| Six sectors, original matched origins | 173 | +10.19 | +4.67 | 104 / 60 / 9 |
| Six sectors, matching recomputed | 176 | +9.91 | +4.48 | 105 / 62 / 9 |

The fixed-origin comparison shows a 6.13-point reduction attributable to changing AU sector scope on that support. Re-matching adds Cuba, Gambia and the Republic of Moldova. These descriptive results quantify scope sensitivity. The NZ releases pool visa categories, so sector equivalence remains unverified.

Rebuild from the repository root with `python3 -m src.compare_au_course_sectors` after reproducing the original tables. The outputs include [the original-schema pooled AU table](../data/results/robustness/au-six-sector/student_visa_decisions_2022-2025-m49.csv), [the original-schema pooled matched table](../data/results/robustness/au-six-sector/matched_country_2022-2025.csv), [the AU comparison by origin](../data/results/robustness/au-six-sector/comparison_by_origin.csv), [the sector summary](../data/results/robustness/au-six-sector/sector_summary.csv), and the annual versions in the same directory. The [audit](../data/support/au-six-sector-audit.json) records counts, filters, exclusions and hashes. The generated CSVs are local reproducible outputs.

## 3. Remaining priorities for the CMS study

1. **Additional direct mean on the model's retained origins.** Skipped for the first review at the author's direction. The working manuscript reports the direct mean on 177 matched origins and the adjusted contrast on 168 origins.
2. **Define what the uncertainty describes.** Completed in Methods. The draft specifies the working assumptions behind the intervals and tests and distinguishes statistical uncertainty from population-scope and composition differences.
3. **Align the abstract and conclusion.** Completed. The abstract explicitly states that the adjusted interval includes zero. The conclusion describes the origin–destination variation as motivation for research into applicant composition and decision processes.
4. **Record the review baseline.** [Draft 01](review/draft-01.md) uses the six-sector specification. The working manuscript now uses all seven Australian sectors.

### Historical exploratory model check

In the six-sector Draft 01, restricting the direct paired mean to the 167 origins with both outcomes across the two destinations gave **+10.45 points**. This exploratory calculation applies to Draft 01.

### Current Australian sector totals and scope sensitivity

The [seven-sector preparation audit](../data/results/cms-all-sectors/data/support/australia-all-sectors-preparation-audit.json) records 1,179,712 decisions before origin harmonisation and 1,179,649 after 63 exclusions. Shares below use the pre-harmonisation total. Each sector's grant rate uses its own grants plus refusals.

| Australian sector | Decisions | Share | Grant rate |
| --- | ---: | ---: | ---: |
| Foreign Affairs or Defence | 13,531 | 1.15% | 99.57% |
| Higher Education | 737,452 | 62.51% | 86.66% |
| Independent ELICOS | 146,545 | 12.42% | 84.71% |
| Non-Award | 66,511 | 5.64% | 99.51% |
| Postgraduate Research | 21,958 | 1.86% | 97.68% |
| Schools | 34,987 | 2.97% | 90.27% |
| Vocational Education and Training | 158,728 | 13.45% | 52.83% |

The seven-sector matched population has 177 origins, with a mean gap of **11.52 points**. Palau is the additional match, with 97 Australian grants and five New Zealand approvals and no refusals or declines in either source. On the 176 origins present under both filters, the equally weighted mean is **11.59 points** with all sectors and **9.91 points** with the six course-based sectors alone. Reproduce the fixed-support check by running both scope commands in the [scripts README](../scripts/README.md), joining their `data/prepared/comparison/matched_country_2022-2025.csv` outputs on `country`, and taking the unweighted mean of `rate_difference_au_minus_nz` within each scope on the joint set.

### Year-to-year analysis reserved for the next study

The CMS article reports the pooled seven-sector comparison. Its Limitations section acknowledges that pooling can conceal annual variation, and its Conclusion identifies year-to-year analysis as a topic for the next study. The companion article will be updated separately to use the current seven-sector dataset. The [seven-sector annual results](../data/results/cms-all-sectors/data/results/temporal/annual_matched_difference_summary.csv) are available for that work.

The [six-sector annual results](../data/results/cms-six-sector/data/results/temporal/annual_matched_difference_summary.csv) retain the historical scope. In that specification, among the 121 origins shared in all four years, the exploratory annual means were **+1.54, +6.93, +7.95 and +8.16 points**. Giving each year equal weight yielded **+6.15 points**. The companion analysis can examine origin support and time weights separately and assess the period through 2024 given the change in INZ's 2025 coverage wording.

Keep the sector mismatch as a scope limitation. More models cannot recover a shared sector composition from the pooled NZ data.
