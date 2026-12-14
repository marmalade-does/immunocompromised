# Cancer: active systemic anticancer therapy (SACT) and haematological malignancy

Access date for all sources: 2026-12-11. Full source log (including failures): `research/sources_cancer.csv`. Raw files: `data/raw/cancer/`.
Notation: **[measured]** = read directly from a page, PDF or data file. **[derived]** = my own arithmetic on measured values. **[recalled, unverified]** = from memory, not checked.

Important context: **GLOBOCAN 2024** was released on 2026-07-08 (GCO API version log: "GLOBOCAN 2024 release", 08-07-2026; "GLOBOCAN 2024 Uncertainty Intervals", 08-10-2026). The live GCO API now serves only the 2024 database. GLOBOCAN 2022 country-level data can no longer be queried. The 2022 income-group fact sheets were recovered from Wayback copies of the free IARC PDFs.

---

## 1. GLOBOCAN incidence and prevalence

### 1a. GLOBOCAN 2024, country level [measured]
- File: `research/cancer_globocan2024_country.csv`. One row per (population, cancer). Columns: GLOBOCAN population code, `is_aggregate`, ISO3, country, GLOBOCAN World Bank income group, cancer code/name, population, incidence count with 95% UI, and 1-, 3- and 5-year prevalence (both sexes, all ages).
- Coverage: 185 countries/territories plus aggregates (World, regions, income groups, HDI groups, WHO regions). Use `is_aggregate=0` to get countries only.
- Cancers: 39 all cancers (C00-97), 40 all excl. NMSC, 33 Hodgkin lymphoma, 34 NHL, 35 multiple myeloma, 36 leukaemia.
- Built from the raw API JSON (`data/raw/cancer/gco2024_type{0,2}_sex0_allcountries_cancer*.json` plus `gco2024_meta_*.json`).
  - Endpoint pattern: `https://canapi.iarc.who.int/api/globocan/v3/2024/data/rate/{type}/{sex}/{populations}/{cancer}/?ages_group=0_17`, where type 0 = incidence, 1 = mortality, 2 = prevalence, and sex 0 = both.
- Income group is as GLOBOCAN assigns it. GCO does not state the World Bank classification year. Venezuela and French Guiana have no income group.

### 1b. World and World Bank income groups, GLOBOCAN 2022 vs 2024 [measured]
File: `research/cancer_globocan_incomegroups_2022_2024.csv`, parsed from IARC fact sheets (2022 = v1.1, 08.02.2024, Wayback; 2024 = live GCO). Incidence, deaths and 5-year prevalence, both sexes.

| Group | Year | All cancers incidence | Excl. NMSC incidence | Excl. NMSC 5y prev | Haem incidence (L+NHL+HL+MM) | Haem 5y prev |
|---|---|---|---|---|---|---|
| World | 2022 | 19,976,499 | 18,741,966 | 49,322,012 | 1,311,104 | 4,024,305 |
| World | 2024 | 20,636,441 | 19,498,127 | 50,476,110 | 1,338,558 | 4,059,324 |
| High income | 2022 | 7,775,879 | 6,780,844 | 20,926,256 | 562,551 | 1,838,230 |
| High income | 2024 | 7,809,574 | 6,923,690 | 21,654,440 | 562,746 | 1,894,769 |
| Upper-middle | 2022 | 7,811,817 | 7,640,668 | 18,575,554 | 394,434 | 1,217,259 |
| Upper-middle | 2024 | 8,131,437 | 7,946,964 | 19,025,555 | 409,692 | 1,231,935 |
| Lower-middle | 2022 | 3,809,123 | 3,755,395 | 8,717,694 | 303,606 | 855,177 |
| Lower-middle | 2024 | 4,034,958 | 3,981,675 | 8,657,802 | 313,231 | 825,628 |
| Low income | 2022 | 501,199 | 491,596 | 936,891 | 44,319 | 96,969 |
| Low income | 2024 | 582,534 | 572,236 | 979,637 | 46,827 | 92,713 |

Haem sums are **[derived]**: leukaemia + NHL + HL + MM, taken from the per-site rows in the CSV.
- The income-group sums do not add to World, because Venezuela and some territories are unclassified.
- Group membership changes between editions (e.g., Low income incidence rises 501k to 583k, partly from reclassification). Re-aggregate from country rows with a fixed World Bank classification if consistency matters.

### 1c. GLOBOCAN 2024 1-, 3- and 5-year prevalence by income group [measured, API]
Raw files: `data/raw/cancer/gco2024_type2_sex0_world_incomegroups_cancers33-40.json` and `..._type0_...json`.

All cancers excl. NMSC (code 40):

| Group | Incidence (95% UI) | 1y prev | 3y prev | 5y prev |
|---|---|---|---|---|
| World | 19,498,127 (19,327,490–19,670,271) | 13,545,037 | 34,131,242 | 50,476,110 |
| High income | 6,923,690 (6,886,436–6,961,145) | 5,506,417 | 14,311,807 | 21,654,440 |
| Upper-middle | 7,946,964 (7,891,042–8,003,282) | 5,315,710 | 13,078,398 | 19,025,555 |
| Lower-middle | 3,981,675 (3,923,849–4,040,353) | 2,406,172 | 5,957,632 | 8,657,802 |
| Low income | 572,236 (532,415–615,035) | 273,583 | 675,187 | 979,637 |

Haematological malignancies, 2024:

| Group | Site | Incidence (95% UI) | 1y | 3y | 5y |
|---|---|---|---|---|---|
| World | Leukaemia | 495,113 (481,465–509,148) | 360,830 | 967,141 | 1,488,016 |
| World | NHL | 562,793 (545,789–580,327) | 422,657 | 1,128,918 | 1,721,285 |
| World | Hodgkin | 84,495 (79,280–90,054) | 65,176 | 184,999 | 295,417 |
| World | Myeloma | 196,157 (187,677–205,020) | 150,178 | 385,949 | 554,606 |
| HIC | Leukaemia | 184,632 | 150,461 | 397,737 | 605,391 |
| HIC | NHL | 255,345 | 214,550 | 571,663 | 872,963 |
| HIC | Hodgkin | 29,257 | 26,891 | 76,858 | 123,405 |
| HIC | Myeloma | 93,512 | 79,317 | 203,993 | 293,010 |
| UMIC | Leuk / NHL / HL / MM | 161,488 / 162,077 / 23,348 / 62,779 | 118,225 / 119,694 / 18,194 / 46,402 | 317,837 / 320,171 / 51,787 / 119,245 | 489,972 / 487,571 / 82,923 / 171,469 |
| LMIC (lower-mid) | Leuk / NHL / HL / MM | 127,479 / 123,481 / 26,502 / 35,769 | 81,756 / 77,938 / 17,337 / 22,461 | 223,082 / 208,909 / 48,687 / 57,597 | 348,025 / 317,786 / 77,014 / 82,803 |
| LIC | Leuk / NHL / HL / MM | 19,409 / 19,556 / 4,685 / 3,177 | 9,183 / 9,206 / 2,267 / 1,471 | 25,244 / 24,791 / 6,319 / 3,779 | 39,568 / 37,800 / 9,945 / 5,400 |

**[Derived]** haem (L+NHL+HL+MM) 5-year prevalence, 2024:
- World: 4,059,324
- HIC: 1,894,769
- UMIC: 1,231,935
- Lower-middle: 825,628
- Low income: 92,713

The 1-year/5-year ratio (all cancers excl. NMSC) falls with income:
- HIC: 0.25
- Low income: 0.28

The 5-year prevalence / incidence ratio:
- HIC: 3.13
- Low income: 1.71

This reflects survival gaps. Note that GLOBOCAN prevalence is partial (diagnosed within the last 1/3/5 years), not complete prevalence.

### 1d. Global incidence trend, 2000–2024 [measured, from GLOBOCAN edition papers/fact sheets]
| Ref. year | New cases | Quote / location | Source |
|---|---|---|---|
| 2000 | ~10 million | "there were 10 million new cases, 6 million deaths, and 22 million people living with cancer in 2000" (abstract) | Parkin et al., Lancet Oncol 2001, PMID 11905707 |
| 2002 | 10.9 million | "Overall, there were 10.9 million new cases, 6.7 million deaths, and 24.6 million persons alive with cancer (within three years of diagnosis)" | Parkin et al., CA 2005, PMID 15761078 |
| 2008 | 12.7 million | "an estimated 12.7 million new cancer cases and 7.6 million cancer deaths occur in 2008" | Ferlay et al., IJC 2010, PMID 21351269 |
| 2012 | 14.1 million | "there were 14.1 million new cases and 8.2 million deaths in 2012" | Ferlay et al., IJC 2015, PMID 25220842 |
| 2018 | 18.1M (17.0M excl. NMSC) | "18.1 million new cancer cases (17.0 million excluding nonmelanoma skin cancer)"; fact sheet: 18,078,957; 5y prev 43,841,302 | Bray et al., CA 2018, PMID 30207593; `wb_globocan2018_900-world-fact-sheets.pdf` |
| 2020 | 19.3M (18.1M excl. NMSC) | "19.3 million new cancer cases (18.1 million excluding nonmelanoma skin cancer)"; fact sheet 19,292,789; 5y prev 50,550,287 | Sung et al., CA 2021, PMID 33538338; `wb_globocan2020_900-world-fact-sheets.pdf` |
| 2022 | 19,976,499 (18,741,966 excl. NMSC) | "close to 20 million new cases of cancer in the year 2022 (including nonmelanoma skin cancers [NMSCs])" | Bray et al., CA 2024, PMID 38572751; 2022 fact sheet |
| 2024 | 20,636,441 (19,498,127 excl. NMSC) | "In 2024, an estimated 20.6 million new cancer cases (19.5 million excluding nonmelanoma skin cancer)" | Sung et al., CA 2026, PMID 42417444; GCO 2024 API |

Caveats:
- Editions are **not** a consistent time series. Methods and data sources change, and the jump from 2012 to 2018 is partly methodological.
- The NMSC inclusion for 2000–2012 is not stated in the abstracts **[unverified]**.
- For a within-country trend, GCO "Cancer Over Time" (registry data, API `https://canapi.iarc.who.int/api/overtime/v2/22/`) exists but was not downloaded.
- GBD gives consistent back-cast series (see section 5).

**[Derived]** The global count roughly doubled, from ~10.0M (2000) to 20.6M (2024), about +3%/yr. It is ~19.5M excluding NMSC.

### 1e. What could not be obtained (GLOBOCAN)
- **GLOBOCAN 2022 country level:** the API serves only 2024 now. Only the 2022 world and income-group fact sheets were recovered.
- **Earlier editions (2002, 2008, 2012) by country:** not retrieved. The old globocan.iarc.fr and gco.iarc.fr gateway APIs are unreachable.
- **Income-group fact sheets for 2018 and 2020:** not found in Wayback.
- **GCO "Cancer Over Time":** API exists but was not downloaded.

---

## 2. Wilson et al., Lancet Oncol 2019: chemotherapy demand

Wilson BE, Jacob S, Yap ML, Ferlay J, Bray F, Barton MB. Lancet Oncol 2019;20(6):769-780. doi:10.1016/S1470-2045(19)30163-9. PMID 31078462.

The full text and appendix are paywalled (thelancet.com returned Cloudflare 403). **Not accessed**, so the per-income-group appendix table is unavailable. Everything below is from the abstract and press releases.

| Parameter | Value | Quote / location | Type |
|---|---|---|---|
| First-course chemo need, world | 9.8M (2018), 15.0M (2040) | "the number of patients requiring first-course chemotherapy annually will increase from 9·8 million to 15·0 million" (abstract) | measured (model output, optimal utilisation) |
| LMIC (low+middle) share | 63% = 6,162,240 of 9,782,783 (2018); 67% = 10,071,049 of 14,984,560 (2040) | abstract | measured |
| HIC chemo need | 3,620,543 (2018); 4,913,511 (2040) | world minus LMIC | **derived** |
| Share of incident cancers with chemo indication | 58% (9.8M of 17.0M excl. NMSC, 2018) | EurekAlert 769013: "Globally, 58% (9.8 million out of 17 million) of new cancer cases required chemotherapy in 2018" | measured (press release) |
| Optimal utilisation by income group, 2040 | 57% overall; UMIC 60% (highest); HIC 55% (lowest) | AJMC news summary | measured (secondary) |
| Growth concentrated in LMIC | "Of the additional 5.2 million people needing treatment by 2040, an estimated 75% will live in these countries" | UNSW press release, 9 May 2019 | measured (press release) |

- Method (abstract): optimal chemotherapy utilisation from evidence-based guidelines applied to GLOBOCAN 2018 incidence for 29 cancers. This is **need**, not actual use.
- Stage distributions from the US and Australia were applied globally (press coverage).
- No open-source split into LIC, LMIC and UMIC was found.

---

## 3. Converting annual chemo starts to point prevalence on SACT

### 3a. Counts of people on chemo/SACT in HIC
| Geography / year | Value | Quote / location | URL | Type |
|---|---|---|---|---|
| US, year not stated (CDC 2019 graphic) | ~650,000/yr outpatient chemo | "AROUND 650,000 people receive outpatient chemotherapy each year" (p1) | https://www.cdc.gov/antimicrobial-resistance/media/pdfs/threat-modern-medicine-508.pdf (`sact_cdc_threat_modern_medicine_508.pdf`) | measured, but no method or year given |
| US (CDC Foundation 2019) | ~650,000/yr | "about 650,000 cancer patients receive chemotherapy in an outpatient oncology clinic in the United States each year" | https://www.cdcfoundation.org/pr/2019/picp10years | measured (secondary) |
| US, MEPS 2000–04 | >1.1M/yr chemo **or** radiation | "Each year, over 1.1 million individuals are estimated to receive chemotherapy or radiation therapy for cancer" (abstract) | Halpern & Yabroff, Cancer Invest 2008, PMID 18584358 | measured (survey) |
| US (CDC oncology infection-control plan, page 2024) | >1M/yr chemo or radiation | "more than one million cancer patients receive outpatient chemotherapy or radiation therapy each year" | https://www.cdc.gov/healthcare-associated-infections/hcp/prevention-healthcare/infection-control-outpatient-oncology.html | measured (cites Halpern 2008) |
| US (Jairam, JAMA Oncol 2019) | ~650,000/yr systemic therapy **or** RT | "approximately 650 000 patients with cancer in the United States receive systemic therapy or radiotherapy" (Intro) | PMC6583836 | measured (cites Halpern 2008) |
| England, Apr 2017–Mar 2018 | 209,922 patients; 1,220,370 cycles (~5.8 cycles/patient, derived) | "the database recorded a total of 1 220 370 cycles for 209 922 patients" (Table 3) | Bright et al., IJE 2020, PMC7426029 | measured (registry) |
| England 2019→2023 | 220,961 (2019); 219,512 (2020); 236,734 (2021); 250,398 (2022); 263,431 (2023) unique patients | "steadily increased from 220,961 in 2019 to 263,431 in 2023 ... averaging 3.4% annually" (Fig 1; source NDRS) | AstraZeneca UK briefing, Jan 2025 (`sact_astrazeneca_...pdf`) | measured (NDRS data via secondary doc) |
| England 2021/22 | ~3.5M SACT doses; +6–8%/yr | RCR policy briefing 2023, p1 | rcr.ac.uk | measured |

Notes:
- The US "650,000 chemo" figure seems to trace back to Halpern & Yabroff 2008 (MEPS 2000–04). **[Recalled, unverified]**: that paper's chemo-only estimate was about 650k. Jairam labels the same number "systemic therapy or radiotherapy", so the label is inconsistent.
- England 263,431 per year is about 0.46% of the population **[derived; England population ~57M recalled]**. This is a "treated during year" count, not point prevalence.

### 3b. Duration on therapy / share of survivors on active treatment
| Parameter | Value | Quote / location | Source | Type |
|---|---|---|---|---|
| Monthly discontinuation of antineoplastics (L01), Australia PBS 10% sample, 2017–Feb 2020 | 144 per 1,000 treated per month (chemo 216, immunotherapy 116, targeted 133) | "the mean monthly discontinuation rate was 144 discontinuations/1,000 people treated with antineoplastic medicines" (Table 1) | Daniels et al., Lancet Reg Health West Pac 2021, PMC8329989 | measured |
| Mean treatment episode length | ~6.9 months overall (chemo ~4.6, IO ~8.6, targeted ~7.5) | 1/discontinuation rate | as above | **derived** (90-day-gap rule inflates slightly) |
| Monthly initiations, Australia | 20 per 100,000 population (chemo 17, IO 2, targeted 6) | Table 1 | as above | measured |
| Point prevalence on L01, Australia | ~139 per 100,000 (0.14%) | 20 / 0.144 (steady state) | as above | **derived**; PBS misses some hospital/inpatient/trial drugs and excludes endocrine therapy |
| US survivors with chemo in a year (MEPS 2008–12) | 3.2% (18–64), 4.1% (≥65); mean ~8.6–8.9 chemo visits among users | Table 6 | Yabroff et al., JNCI 2021 Annual Report, PMC9891103 | measured |
| US survivors "currently receiving treatment" (MEPS 2011) | 6.6% (85/1,158); any treatment type | "Eighty-five (6.6%) cancer survivors reported currently receiving treatment" | de Moor et al., Public Health Rep 2016, PMC5230838 | measured |
| US prevalence in initial (≤12 months post-diagnosis) phase, 2010 | 1.08M of 13.77M survivors (7.8%) | Table 2 (thousands: 528 <65 + 552 ≥65) | Mariotto et al., JNCI 2011, PMC3107566 | measured (model); a care phase, not treatment status |
| Neutropenia hospitalisations, US 2012 | 91,560 adults + 16,859 children (5.2% of cancer hospitalisations) | abstract | Tai et al., JOP 2017, PMID 28437150 | measured |

**[Derived] conversion options** (central value and range for the modelling step; none of these is a measured point prevalence):
1. **Duration method:**
   - Formula: point prevalence ≈ annual SACT starts × mean months on therapy / 12.
   - With mean duration 7 months (range 4.6–8.6, Australian PBS by class):
     - HIC 2018: 3.62M optimal starts × 7/12 ≈ 2.1M (range 1.4–2.6M), about 0.18% of HIC population.
     - Need-based starts overstate actual use, even in HIC.
2. **Population-rate method:**
   - Australia PBS ≈ 0.14% of population on L01 at a time. This is a lower bound, because hospital-administered drugs are partly excluded.
   - England ≈ 0.46% of population treated at some point in the year.
   - So point prevalence is likely ~0.15–0.3% of population in HIC.
3. **Survivor-share method:**
   - 3–4% of US prevalent survivors receive chemo in a year, and 6.6% report "currently receiving treatment" (any modality).
   - Applied to GLOBOCAN 5-year prevalence, the 1-year prevalence is about 25% of 5-year in HIC (section 1c).
   - Alternative proxy: 1-year prevalence × a share on active SACT.

---

## 4. Access gap in LMICs (fraction of need met)

**No open source gives the fraction of chemotherapy need met by income group.** Below are proxies.

| Indicator | Value | Quote / location | Source | Type |
|---|---|---|---|---|
| Chemotherapy "generally available in public health system", 2021 (WHO NCD Country Capacity Survey) | HIC 95.2% (59/62); UMIC 85.5% (47/55); LMIC 65.9% (29/44); LIC 65.2% (15/23) of countries | GHO indicator NCD_CCS_chemo, joined to **current** World Bank income levels | https://ghoapi.azureedge.net/api/NCD_CCS_chemo (`access_WHO_GHO_NCD_CCS_chemo.json`) | measured per country; group shares **derived**; country availability, not patient coverage |
| Comprehensive cancer treatment available in public system, 2019 | >90% of HIC vs <15% of LIC | "more than 90% of high-income countries reported that comprehensive treatment services for cancer were available in the public health system compared to less than 15% of low-income countries" | WHO news release, 4 Feb 2020 | measured |
| Universal availability of top-20 essential cancer medicines (oncologist survey 2020, 82 countries) | 9–54% LIC/LMIC; 13–90% UMIC; 68–94% HIC | abstract | Fundytus et al., Lancet Oncol 2021, PMC8476341 | measured (survey) |
| EML antineoplastics available only at full cost / not at all | LMIC 32.0% / 5.2%; LIC 57.7% / 8.3% | abstract | Cherny et al., Ann Oncol 2017, PMC5834140 | measured (survey) |
| Chemo/immunotherapy actually received, SSA population-based registries (~10 countries, diagnosed ~2011–15) | 24.7% of all patients; 50.7% of those with curable cancers (breast 66.8%, colorectal 65.8%, NHL 72.7%) | Results text | JNCI 2025, PMC11717413 | measured |
| NHL in SSA, any lymphoma-directed therapy | 37.8%; guideline-recommended 4.1% | abstract | Oncologist 2023, PMC10628567 | measured |
| Addis Ababa, Ethiopia (2021 diagnoses, 6 cancers, n=350) | 71.7% received chemo | abstract | Oncologist 2026, PMID 42159599 | measured (selected sample) |
| Actual vs optimal use | "actual chemotherapy use is generally lower than the optimal use ... this difference is even greater in low- and middle-income countries" | press release | EurekAlert 769013 (Wilson 2019) | qualitative |

**[Derived]** suggested fraction of need met (wide uncertainty, judgement-based):

| Income group | Fraction met | Basis |
|---|---|---|
| Low income | ~0.25 (0.10–0.45) | SSA registry receipt 24.7% of all patients. As a share of the ~58% indicated this is ~0.43, but much receipt is incomplete or non-guideline. |
| Lower-middle | ~0.4 (0.25–0.6) | Availability and medicine-access surveys |
| Upper-middle | ~0.6–0.8 | Availability and medicine-access surveys |
| HIC | ~0.8–1.0 of optimal | |

These are not measured; refine if a better source is found.

---

## 5. Haematological malignancies and GBD trends

GLOBOCAN 2022/2024 haem incidence and 1/3/5-year prevalence by income group: section 1b/1c and the CSVs.

| Parameter | Value | Location | Source | Type |
|---|---|---|---|---|
| GBD 2023 all-cancer incident cases (excl. NMSC), 2023 | 18.5M (16.4–20.7); 57.9% in LIC–UMIC | abstract | GBD 2023 Cancer Collaborators, Lancet 2025, PMC12687902 | measured (model) |
| GBD 2023 by World Bank income group, 2023 (thousands; % change 1990→2023) | HIC 7,780 (6,700–8,760; +67.7%); UMIC 6,860 (6,070–7,760; +117.3%); LMIC 3,190 (2,850–3,580; +219.5%); LIC 698 (613–797; +194.4%) | Table 1 | as above | measured (model) |
| GBD 2023 haem incidence, global, 2023 (thousands; % change 1990→2023) | HL 68.7 (+15.0%); NHL 632 (+142.9%); MM 176 (+188.2%); leukaemia 573 (+42.0%) | Table 2 | as above | measured (model) |
| GBD 2019 all cancers, 2019 | 23.6M (22.2–24.9) incl. NMSC; 17.2M excl. NMSC; +26.3% since 2010 | abstract | JAMA Oncol 2022, PMID 34967848 | measured |
| GBD 2019 haem incidence, global (thousands, 1990→2019) | leukaemia 474.9→643.6; MM 65.9→155.7; NHL 190.7→457.1; HL 59.7→87.5 | Table 1 | Zhang et al., Blood Cancer J 2023, PMC10188596 | measured (model) |
| GBD 2021 haem prevalence, global (1990→2021) | NHL 1.04→2.92M; HL 0.27→0.36M; AML 0.12→0.20M; CML 57,606→63,728; ALL 0.24→0.39M; CLL 0.31→0.72M; MM 0.12→0.39M | text | Exp Hematol Oncol 2025, PMC12273037 | measured (model) |
| GBD 2021 haem incidence by SDI, 1990→2021 | e.g., NHL high-SDI 125,897→247,508, low-SDI 13,098→27,605; MM high-SDI 33,358→68,288 | Tables 1–7 | as above | measured (model) |

Notes:
- **GBD vs GLOBOCAN definitions differ.** GBD haem *prevalence* is total (long-duration) prevalence.
  - Summed across types it is ~5.0M in 2021 **[derived]**.
  - GLOBOCAN 5-year prevalence of L+NHL+HL+MM is 4.06M in 2024.
- Not obtained: GBD haem prevalence by income group, and year-2000 values. The GBD Results Tool requires a login.

---

## 6. HIC trends in systemic therapy use, 2000–2024

| Parameter | Value | Quote / location | Source | Type |
|---|---|---|---|---|
| England, share of diagnoses receiving chemo (2013–2016 diagnoses) | ~27% (chemo only 7% + surgery+chemo 8% + RT+chemo 5% + all three 7%); 33% had none of the 3 main treatments | PHE statistics page | gov.uk PHE, 2020-04-08 | measured; total **derived** |
| England, chemo by age | 34% (age 60–69) to 9% (80+) | PHE/UKHSA blog, 2018-07-17 | ukhsa.blog.gov.uk | measured |
| England SACT patients growth | +3.4%/yr (2019–2023); 209,922 (2017/18) → 263,431 (2023) | see 3a | NDRS via AZ; Bright 2020 | measured |
| England SACT doses growth | +6–8%/yr | RCR 2023 | rcr.ac.uk | measured (estimate) |
| US share of cancer deaths (patients) eligible for ICIs | 1.54% (2011) → 26.86% (2015) → 43.63% (2018) → 56.55% (2023); responders 0.14% → 20.13% | abstracts / results | Haslam & Prasad, JAMA Netw Open 2019, PMC6503493; Haslam et al., IJC 2025, PMID 39887747 | measured (estimate) |
| Global oncology drug spend | $252Bn (2024); +11.9%/yr 2020–2024 | web summary | IQVIA Global Oncology Trends 2025 | measured (spend, not patients) |
| Australia L01 mix 2017–2020 (dispensings per 100,000 per month) | chemo 329, targeted 102, IO 23 | Table 1 | Daniels 2021 | measured |

**Gap:** no verified all-cancer 2000–2024 HIC series of "share of incident cancers receiving systemic therapy" was found.

**[Derived] working assumption:**
- England activity grows faster than incidence: patients about +3.4%/yr vs incidence about +1–2%/yr **[incidence growth not measured here]**.
- The ICI expansion since 2011 adds long-duration therapy, which raises point prevalence per incident case.

---

## Raw files (data/raw/cancer/)
- `gco2024_*.json`: GLOBOCAN 2024 API extracts (meta, incidence, prevalence; countries + aggregates).
- `gco_factsheet_*.pdf`: 2024 world and income-group fact sheets.
- `wb_globocan20{18,20,22}_*.pdf`: Wayback copies of IARC fact sheets.
- `pubmed_*_abstract.txt`: GLOBOCAN edition papers and Wilson 2019 abstracts.
- `sact_*`: SACT/chemo count and duration sources.
- `access_*`: access-gap sources.
- `haem_*`: GBD haematological sources.

Derived tables: `research/cancer_globocan2024_country.csv` and `research/cancer_globocan_incomegroups_2022_2024.csv`.
