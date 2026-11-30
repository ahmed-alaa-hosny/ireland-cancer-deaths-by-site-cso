# Ireland cancer deaths by site, 2007 to 2018

![chart](cancer_deaths_by_site_chart.png)

**Independent learning exercise** on public data (CSO PxStat tables VSD13, cancer deaths by ICD-10 group; VSD12 for the age-standardised rate). Not employer work, no personal data.

## Question
Cancer deaths in Ireland rose between 2007 and 2018. Is that the same for every cancer site, and did the death rate rise as much as the count?

## Findings
- All cancers (malignant neoplasms, both sexes): 7,917 deaths in 2007, 9,258 in 2018, **+16.9%**.
- The age-standardised neoplasm death rate went from 1.87 to 1.96 per 1,000, **+4.8%**. Most of the rise in the count is a larger and older population, not a higher rate. The rate is for all neoplasms (VSD12), not for malignant ones only.
- By site, deaths rose most for urinary tract (+44%, 342 to 493) and breast (+28%, 614 to 788). Lung and chest rose least (+8%, 1,768 to 1,917), though it is still the second largest group (20.7% of cancer deaths in 2018, down from 22.3%). Digestive organs are the largest group (31.1% in 2018).

## Validation
- The site rows add up exactly to the total malignant neoplasm row in every year (the script asserts this).
- Groups that are small (under 300 deaths a year, such as skin, mouth and throat, bone, soft tissue, thyroid) or not a site (ill-defined and unspecified) are not drawn. Skin and soft tissue rose by more than 60% but from under 200 deaths, so I do not read much into them. A code for multiple primary sites (C97) exists only in 2007 (112 deaths) and sits in the omitted "other".

## Limits
- Site-level counts are not age-standardised, so the bar chart mixes real change with population growth and ageing. The rate for all neoplasms is the only standardised figure here.
- Deaths are by underlying cause and by year of occurrence. Coding changes or better diagnosis can move numbers between groups. The data does not show why a site rose or fell. No causal claim.
- Ends in 2018 in this table.

## Files
`cancer_deaths_by_site.py` (downloads the tables and rebuilds everything), `cancer_deaths_by_site.csv`, chart, `theme.py`.
