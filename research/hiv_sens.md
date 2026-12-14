# HIV immune-damage parameters and sensitivity variants (dialysis, diabetes, severe malnutrition)

Accessed 2026-12-11. Every source tried, including failures, is logged in `research/sources_hiv_sens.csv`. Raw files are in `data/raw/hiv_sens/`, saved unmodified.
Labels: **[measured]** means the value was read directly from the source (quote or table given). **[derived]** means I calculated it from read values. **[recalled/assumption]** means it was not verified from a source this session.

---

## A. HIV

### A1. Global anchors: PLHIV and ART (UNAIDS)

| Quantity | Value | Source |
|---|---|---|
| PLHIV 2000 | 27,870,507 (UNAIDS 2025 release) / 28,051,443 (2026 release) | AIDSinfo bulk files **[measured]** |
| PLHIV 2024 | 40,792,103 (2025 release) / 40,650,348 (range 34.95M–47.09M) (2026 release) | AIDSinfo **[measured]** |
| PLHIV 2025 | 41.0M [35.3–47.5M] | UNAIDS fact sheet 2026: "41.0 million [35.3 million–47.5 million] people globally were living with HIV in 2025." Also WHO fact sheet: "41.0 million people living with HIV at the end of 2025" **[measured]** |
| On ART 2000 / 2010 / 2024 | 369,250 / 7,662,031 / 31,599,474 | 2025 release **[measured]** |
| On ART 2025 | 32.1M [28.2–33.4M] | UNAIDS fact sheet **[measured]** |
| Viral suppression among people on ART, 2024 | 94.2% (75.2–100) | 2025 release, "Percent of people on ART who achieve viral suppression", All countries **[measured]** |
| Viral suppression among people on ART, 2025 | 95% [72–>98%] | UNAIDS fact sheet: "among people accessing treatment, 95% [72–>98%] were virally suppressed" **[measured]** |

The user's anchors (27.9M in 2000, 40.8M in 2024) match the **2025 release** exactly. The 2026 release revises them slightly (28.05M and 40.65M).

Regional values from the 2025 release, in UNAIDS regions **[measured]**:
- Western & Central Europe and North America: PLHIV 1.22M (2000), 2.38M (2024). ART coverage 14.7% (2000), 79.7% (2024). This is the closest high-income proxy, but it is not identical to World Bank HIC.
- East and Southern Africa: PLHIV 14.2M (2000), 21.1M (2024). ART coverage 0.4% (2000), 84.2% (2024). Viral suppression on ART 74.7% (2010), 94.6% (2024).

**Raw files (AIDSinfo bulk download)**
- `UNAIDS_AIDSinfo_Estimates_2025_en.zip` contains `Estimates_2025_en.csv` (466 MB). It covers 1990–2024, with ART from 2000.
- `UNAIDS_AIDSinfo_Estimates_2026_en.zip` contains `Estimates_2026_en.csv` (352 MB). It covers 1990–2025, but **ART only from 2010** in this release.
- `UNAIDS_AIDSinfo_GAM_2026_en.zip` contains `GAM_2026_en.csv`, which holds programme-reported GAM indicators. Its "Advanced HIV disease" indicator covers cryptococcal testing only, not the CD4<200 share.

CSV columns: `Indicator, Indicator_GId, Unit, Subgroup, Subgroup_Val_GId, Area, Area ID, Area Level, Time Period, Source, Data value, Formatted, Data_Denominator, Footnote`.
- `Area Level`: 1 = UNAIDS region or "All countries", 2 = country (`Area ID` = ISO3), 3 = subnational.
- Key filters:
  - `Indicator=="People living with HIV" & Subgroup=="All ages estimate"`. Ranges are in subgroups `"All ages lower estimate"` and `"All ages upper estimate"`.
  - `Indicator=="People receiving antiretroviral therapy" & Subgroup=="All ages"`. This is a count with no "estimate" suffix.
  - `"Coverage of people living with HIV receiving ART"` and `"Percent of people on ART who achieve viral suppression"`, with Subgroup "All ages estimate/lower/upper".
- Use `Data value`. Do not use `Formatted`, which is space-padded.
- **Caveat:** only 147 countries have a published 2024 country-level PLHIV value in the 2025 release. Missing countries include the **USA, UK, France, Japan, Canada, China and Russia**, but they are included in the regional and global totals. HIC country totals therefore need a gap-fill. Options are WHO GHO, national surveillance, or regional total minus the sum of published countries.

### A2. Share of PLHIV with CD4 < 200 (advanced HIV disease, AHD)

**By treatment-cascade step: Stelzle et al., Lancet Glob Health 2025;13:e437–46, Table 2.** Source is 13 PHIA household surveys in sub-Saharan Africa, 2016–2021, n = 28,040 adults. File: `Stelzle_2025_AHD_SSA_PHIA.pdf`. **[measured]**

| Group | % CD4<200 (95% CI) | n/N |
|---|---|---|
| All PLHIV | 9.8 (9.3–10.3) | 2261/28,040 |
| Not aware of status (untreated) | 15.4 (14.1–16.7) | 729/4762 |
| Aware, not on ART (untreated) | 20.9 (17.8–24.3) | 230/1147 |
| On ART, not virally suppressed | 29.5 (26.6–32.6) | 554/1871 |
| On ART, virally suppressed | 4.3 (3.9–4.8) | 727/20,140 |
| Male / Female | 13.2 / 8.0 | |

Table 3 extrapolates these shares to SSA using UNAIDS 2022 estimates: "1·88 million (UI 1·58–2·20)" with AHD among 24.2M PLHIV. Quote: "This number corresponds with 7·7% of all people living with HIV having AHD." 43% of people with AHD were virally suppressed. **[measured]**

**Global AHD count: Rajasingham et al., Lancet Infect Dis 2022;22:1748–55.** File: `Rajasingham_2022_LancetID_crypto_supplement.pdf`, which contains the full article. **[measured]**
- Quote: "We estimated that there were 4·3 million (IQR 3·0–4·8) adults with HIV and CD4 counts of less than 200 cells/µL globally in 2020."
- Results text: "(defined as CD4<200 cells/μL and corresponding to 12% of people living with HIV [range 10–15]), of whom 2·5 million (58%) live in sub-Saharan Africa."
- Method: the model counts only people unaware of their status, people diagnosed but not on ART, and people on ART *without* viral suppression. It **excludes** virally suppressed people with CD4<200, so it is not directly comparable with Stelzle.
- Derived: about 1.8M of roughly 13M PLHIV outside SSA had CD4<200 in 2020, about 14% **[derived, approximate]**.

**At ART initiation** (a measure of untreated late presenters; this is a flow, not the prevalent stock) **[measured]**:
- **Anderegg/Collins et al., Clin Infect Dis 2018**, IeDEA + COHERE, 951,855 adults, 2002–2015. File: `PMC5848308_fulltext.xml`.
  - Quote: "The proportion of patients starting cART with severe immunodeficiency (CD4 cell count <200/µL) was 55% ... 56% in LICs, 58% in LMICs, 68% in UMICs, and 38% in HICs."
  - Quote: "In LICs, the estimated proportion ... declined from 95% (95% CI, 90%–97%) in 2002 to 31% (26%–36%) in 2015."
  - Median CD4 at ART start in HICs rose from 161 to 327/µL between 2002 and 2015.
- **de Waal et al., Clin Infect Dis 2025;80:1332 (doi 10.1093/cid/ciae548)**, IeDEA 2005–2019. File: `PMC12264493_fulltext.xml`.
  - Quote: "starting at 54% in North America, 90% in South Africa, and 70%–86% in the other regions, and then plateaued after 2015 with the aggregate prevalence of CD4 <200 in 2016–2019 26% in North America; 32%–34% in Southern Africa, East Africa, Central Africa, South Africa, and Latin America; 40% in West Africa; and 47% in Asia-Pacific (Figure 1B)."
  - A lower bound covering all initiators is 21–34%.
- **Ford, Kassanjee, Stelzle et al., JIAS 2025 (doi 10.1002/jia2.26415)**, rapid review of 117 cohorts. File: `PMC11802239_fulltext.xml`.
  - Quote: "higher in inpatient settings (44.3%, 95% CI 39.1−49.6%) compared to outpatient settings (33.5%, 95% CI 31.5−35.4%)."
  - Quote: "at least a third of people presenting to healthcare settings have advanced HIV disease, with no evidence that this has changed in recent years." This supports the "about one-third" WHO-type statement. The WHO AHD web page itself gives only the definition, not the one-third figure.
- **Teasdale et al., JIAS 2018 (doi 10.1002/jia2.25210).** File: `PMC6293147_fulltext.xml`. CD4<200 at ART start fell from "76.8% ... in the period 2005 to 2006 to 38.2%" in 2013–2015, across four African countries.
- **ECDC HIV/AIDS surveillance 2026 (2025 data), EU/EEA.** Quote: "47.4% were diagnosed late (CD4 < 350 cells/mm³), including 29.4% with advanced HIV infection (CD4 < 200 cells/mm³)." This is a high-income anchor at *diagnosis*.

**Suggested model parameters** (derived from the values above, not measured as such):

| Parameter | Central | Range | Basis |
|---|---|---|---|
| Share CD4<200 among untreated PLHIV (2016+) | 0.17 | 0.14–0.24 | Stelzle: unaware 15.4%, aware-untreated 20.9% |
| Share CD4<200 among untreated PLHIV (pre-2010, before Treat-All) | 0.20 | 0.15–0.30 | **[assumption]** No population-based measurement for the early 2000s was found. KAIS 2007 was searched but not retrieved. Range reasoned from the Stelzle untreated values plus higher pre-ART-era ART-start shares (Collins: 95% in LICs in 2002). Flag for sensitivity analysis. |
| Share CD4<200 among on-ART, virally suppressed | 0.043 | 0.039–0.048 | Stelzle (SSA). No HIC prevalent-cohort figure found. |
| Share CD4<200 among on-ART, not suppressed | 0.295 | 0.266–0.326 | Stelzle |
| Share CD4<200 among all on ART (2024, 94% suppressed) | ≈0.058 | 0.05–0.08 | Derived: 0.94×4.3% + 0.06×29.5% |
| Overall share of PLHIV with CD4<200 (around 2020–22) | 0.10 | 0.077–0.15 | Stelzle 7.7% (SSA 2022, includes suppressed); Rajasingham 12% (10–15) (global 2020, excludes suppressed) |

**Gap:** no source was found for the share of *prevalent on-ART* people in high-income cohorts with CD4<200. Neither an MMP figure (US) nor a UK, Swiss or ATHENA figure was verified. A CDC MMP 2005 pilot figure of 17% appeared in a search snippet only; it was not opened or used.

---

## B. Sensitivity variants

### B1. Dialysis

- **ISN Global Kidney Health Atlas 2023**, `ISN_GKHA_2023_Atlas.pdf`, §3.5.2, p.45 **[measured]**:
  - Quote: "The global median prevalence of chronic dialysis is 397 pmp ... The prevalence of chronic dialysis also increases with income level: LICs (5 pmp), LMICs (53 pmp), UMICs (399 pmp), and HICs (601 pmp)." Data from 136 countries (62.4%).
  - §3.4.2, treated kidney failure (dialysis plus transplant): global median 823 pmp [IQR 556–1114]; LIC 4, LMIC 499, UMIC 610, HIC 1009 pmp.
  - Chronic haemodialysis (§3.6.2): global 323 pmp; LIC 5, LMIC 35, UMIC 331, HIC 523 pmp.
  - Caveats: these are **unweighted country medians**, not population-weighted rates. The map legends say "Rate per million population (pmp), age ≥ 18 years", which is ambiguous between total and adult population. No country-level table is in the PDF.
- **GKHA 2019:** the consolidated report was not obtained (failure logged). Only regional slide decks were found.
- **Liyanage et al., Lancet 2015;385:1975–82**, PubMed abstract **[measured]**:
  - Quote: "In 2010, 2·618 million people received RRT worldwide" (RRT includes functioning transplants).
  - Needed RRT: 4.902M (conservative) to 9.701M.
  - Quote: "projected to more than double to 5·439 million (3·899–7·640 million) people by 2030".
- **Thomas et al., JASN 2015 (GBD), "Maintenance dialysis throughout the world in years 1990 and 2010":** the abstract was read but contains no numbers. A search snippet said 284 pmp (about 2.0M patients) in 2010. That figure is **not verified** and should not be used without the full text.
- **ERA Registry Annual Report 2022** (Clin Kidney J 2025, `PMC11852260_fulltext.xml`) **[measured]**: "On 31 December 2022, the prevalence of KRT was 1074 pmp ... 56% of patients received haemodialysis, 5% received peritoneal dialysis, and 39% were living with a functioning graft." This implies about 655 pmp on dialysis in the covered European population of 530M **[derived]**.
- **USRDS** (via the NIDDK page citing the 2023 ADR) **[measured]**: "More than 808,000 people in the United States are living with ESKD ... with 68% on dialysis and 32% with a kidney transplant." That is about 549,000 on dialysis **[derived]**. The USRDS reference tables could not be downloaded (JavaScript app), so no 2000–2024 USRDS series was retrieved.
- **Global dialysis count by year, 2000–2024: no single sourced series found.** Suggested derivation:
  - Anchor 1: Liyanage 2010 RRT total of 2.618M, times the dialysis share. That share is not in the abstract; about 75–80% is an **[assumption]**.
  - Anchor 2: GKHA 2023 income-group pmp applied to population, around 2022.
  - Interpolate between anchors, and use the ERA and USRDS ratios for HIC time trends.

### B2. Diabetes (adults)

**NCD-RisC, Lancet 2024** ("Worldwide trends in diabetes prevalence and treatment from 1990 to 2022") **[measured]**. These are raw CSVs.
- Files:
  - `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv`: 200 countries × 2 sexes × 1990–2022.
  - `..._age_standardised_countries.csv`
  - `..._crude_regions.csv` and `..._age_standardised_regions.csv`: NCD-RisC super-regions, **not** World Bank income groups.
  - `..._crude_world.csv` and `..._age_standardised_world.csv`
  - `..._age_specific_countries.zip`, which contains one 27.6 MB CSV.
- Columns: `"Country/Region/World","ISO","Sex"(Men/Women),"Year","Age"("Crude"/"Age-standardised"),"Prevalence of diabetes (18+ years)", lower 95% UI, upper 95% UI, "Proportion of people with diabetes who were treated (30+ years)", lower, upper`.
- Prevalence is a fraction (0.0747 = 7.47%). To get counts, multiply crude prevalence by the population aged 18+ by sex (e.g. UN WPP). Years end at 2022, so 2023–2024 need extrapolation.
- Global crude prevalence, men: 7.47% (2000), 9.96% (2010), 14.6% (2022). Women: 7.74%, 9.75%, 14.9%.

**IDF Diabetes Atlas**, adults aged 20–79. All edition PDFs saved as `IDF-Atlas-*-Edition*.pdf`. Headline figures **[measured]**:

| Edition (pub. year) | Reference year | Adults with diabetes | Quote / location |
|---|---|---|---|
| 1st (2000) | 2000 | 151M | "estimated 151 million people with diabetes in the IDF Regions" |
| 2nd (2003) | 2003 | 194M | "estimates 194 million in the year 2003" |
| 3rd (2006) | 2007 | 246M | "More than 80% of the 246 million people with diabetes live in low- and middle-income countries" |
| 4th (2009) | 2010 | 285M | "estimated diabetes prevalence for 2010 has risen to 285 million, representing 6.6%" |
| 5th (2011) | 2011 | 366M | "Some 366 million people ... About 80% live in low- and middle-income countries" |
| 6th (2013) | 2013 | 382M | "382 million ... 80% of them live in low- and middle-income countries" |
| 7th (2015) | 2015 | 415M | "Some 415 million ... About 75% live in low- and middle-income countries" |
| 8th (2017) | 2017 | 425M | "Some 425 million ... About 79% live in low and middle income countries" |
| 9th (2019) | 2019 | 463M | Table 3.2: **HIC 95.2M (78.7–120.9)**, MIC 353.3M, LIC 14.5M |
| 10th (2021) | 2021 | 536.6M | Table 3.2: **HIC 103.9M**, MIC 414.0M, LIC 18.7M |
| 11th (2025) | 2024 | 588.7M | Factsheet `IDF_Atlas_11th_Edition_2025_Global-Factsheet.pdf`: "4 in 5 adults with diabetes (81%) live in low and middle-income countries" |

Editions differ in method. They are not a consistent time series.

**IDF country-level data with World Bank income code:** `IDF_DiabetesAtlas_global_page_2026-12-11.html` embeds a JSON object `let globalData = {...};`. Each entry has `location_name, location_code (ISO2), location_type, lmic_region_code (HIC/UMIC/LMIC/LIC), year (2000/2011/2024/2050), value (people with diabetes 20–79, thousands; "-" = missing)`.

Sums by income group **[derived]**:

| Year | HIC | UMIC | LMIC | LIC | Global (reported) |
|---|---|---|---|---|---|
| 2024 | 114.1M | 254.1M | 198.8M | 21.8M | 588.7M |
| 2011 | 81.7M (5 HIC missing) | — | — | — | 366M |
| 2000 | 48.9M (21 HIC missing) | — | — | — | 151M (many countries missing) |

The 2024 HIC share is 19.4%, consistent with "81% LMIC".

### B3. Severe wasting (children under 5): UNICEF/WHO/World Bank JME

**JME March 2026 edition**, `WHO_jme-regional-global-estimates-march2026.xlsx` **[measured]**.
- Relevant sheets: `Severe Wasting Prevalence` and `Severe Wasting Numbers Affected`.
- Columns: `Indicator, Measure, Level, Classification, Aggregate, Year, Both Sexes - Point Estimate, Lower Limit, Upper Limit, Note`. Values are strings, and numbers are in millions.
- Filter `Classification=="World Bank Income Classification"`. Aggregates are High Income, Low Income, Lower-middle income, Upper-middle income, Middle Income, and Low and Middle Income. Note 2 means FY2026 classification, applied to all years.
- Years run 2000–2024.

| Year | World, millions (95% UI) | HIC | LMIC (low + middle) | World prevalence |
|---|---|---|---|---|
| 2000 | 16.9 (13.9–20.4) | 0.1 (0.0–0.4) | 15.7 (11.2–21.9) | 2.7% |
| 2010 | 15.2 (12.2–19.1) | 0.1 (0.0–0.3) | 14.0 (9.4–20.8) | 2.3% |
| 2020 | 13.2 (10.0–17.3) | 0.0 (0.0–0.2) | 11.9 (7.3–19.2) | 1.9% |
| 2024 | 12.2 (9.1–16.3) | 0.0 (0.0–0.1) | 10.8 (6.4–18.2) | 1.9% |

HIC plus LMIC is less than World, presumably because of countries with no income classification or no coverage. Prevalence in HIC is 0.2% (2000) and 0.1% (2024).

**JME 2025 key findings** (`JME_2025_key_findings_WHO_9789240112308.pdf`), second source **[measured]**: "There are also 42.8 million children under 5 suffering from wasting, of which 12.2 million have severe wasting"; "Global severe wasting prevalence 2024 1.9%". These are prevalence-based (point-in-time) figures, not annual incidence.

**Country level:**
- The JME does **not** publish country-year modelled wasting. `WHO_jme-country-estimates-march2026.xlsx` contains only stunting and overweight.
- Country severe wasting is available only as survey points in `WHO_jme-database-march2026-edition.xlsx`, sheet `Primary Data`. Its columns include `ISO code, Survey year, Year*, World Bank Income Classification, Stratifier(Total/Male/...), Severe Wasting (%), U5 Population ('000s)`.
- The same survey points plus annual regional aggregates are in `UNICEF_SDMX_NUTRITION_NT_ANT_WHZ_NE3_severe_wasting_2000plus.csv` (JME March 2025 edition).
  - Filter national totals with `SEX==_T & WEALTH_QUINTILE==_T & RESIDENCE==_T & MATERNAL_EDU_LVL==_T & HEAD_OF_HOUSE==_T`.
  - Aggregates have `REF_AREA` values `WB_HI, WB_UMI, WB_LMI, WB_LI, WORLD`, with `OBS_VALUE` in %.

---

## Failures and gaps (summary)
- PMC web pages are blocked by a browser check. Full texts were obtained via Europe PMC and NCBI E-utilities instead.
- The Europe PMC REST API returned HTTP 500 for the Rajasingham 2022 article (PMC9701154). The full article was obtained from the GAFFI-hosted PDF instead.
- Blocked or unavailable: the UNICEF data portal and JME brochure (403), the ERA full PDF (403), and the USRDS reference tables (JavaScript app).
- The UNAIDS data book URLs I guessed returned 404. The full text of Thomas 2015 JASN is not openly available.
- No measured early-2000s CD4 distribution for untreated PLHIV was found. No measured HIC prevalent on-ART CD4<200 share was found. No sourced global dialysis count series for 2000–2024 was found.
