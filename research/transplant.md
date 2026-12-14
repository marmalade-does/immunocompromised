# Transplant parameters (SOT and HSCT): research notes

Accessed 2026-12-11. Scope: solid organ transplant (SOT) and haematopoietic stem cell transplant (HSCT) inputs for the 2000–2024 HIC vs LMIC immunocompromised estimate.
Every source tried, including failures, is in `research/sources_transplant.csv`. Raw downloads are in `data/raw/transplant/`, unmodified.
**Measured** means read directly from a table, PDF, or data file. **Derived** means computed by us. **Recalled** means from memory and not verified (avoided; flagged where present).

## 1. Annual SOT procedures: GODT (WHO-ONT Global Observatory on Donation and Transplantation)

### 1a. Country-level export (measured)
- **Programmatic export worked.** We sent a POST to `https://www.transplant-observatory.org/export_excel/` with the explicit question codes (`preguntas[]=_TOTAL_KIDNEYTX`, `_KIDNEYTX_DD`, `_KIDNEYTX_LD`, `_TOTAL_LIVERTX`, `_LIVERTX_DD/LD/DOMINO`, `_TOTAL_HEARTTX`, `_TOTAL_LUNGTX`, `_LUNGTX_DD/LD`, `_PANCREASTX`, `_KIDPANCREASTX`, `_SMBOWELTX`), `grafico_paises=1` (all countries), `ano=2000`, `ano_hasta=2025`.
  - **Note:** the "export all questions" option (`export_all=on`) returns HTTP 500. Only an explicit question list works.
  - Output: `data/raw/transplant/GODT_downloads_organTx_allcountries_2000-2025.xlsx`, with 194 WHO member states × 2000–2025. Columns: region, country, year, population (millions), and the counts above.
- **Blank cells mean the country did not report, not zero.** Reporting coverage by year: 33 countries (2000), 71 (2004), 100–112 (2009–2015), 82–93 (2016–2025). The US, Germany, France and Spain report every year. China, India, Japan and Mexico report from 2004 (India from 2008 continuously).
- **Counting rules** (GODT Global Report 2024, p. "Transplants are counted…"): "One kidney-pancreas transplant is counted as one kidney transplant and one pancreas transplant"; "One heart-lung transplant is counted as one lung transplant and one heart transplant"; double kidney and double lung count as one each. Counts are **procedures, not recipients**: "a recipient of more than one organ is counted as one recipient" applies only to the separate recipient counts.
  - Therefore SOT total = kidney + liver + heart + lung + pancreas + small bowel. The `Kidney Pancreas Tx` column is a subset and is excluded from the total.
- **Data quality flags in the export:**
  - The US is missing heart in 2005, lung in 2006 and pancreas in 2009–2010.
  - Global pancreas totals for 2009–2010 are implausibly low because of missing items.
  - China and India population values are strings with thousands separators (e.g. "1,277.60"). We parsed these.
- **Validation against published totals.** Our sum of reporting countries reproduces GODT's published totals exactly:
  - 2023: 172,409.
  - 2024: 173,727. Kidney 110,467, liver 42,497, heart 10,287, lung 8,236, pancreas 2,066, small bowel 174. GODT Global Report 2024, p. "Global activity… estimations 2024": "≈ 173 727 solid organ transplants … Information of 92 Member States on organ transplantation activities (75% of the total population)".
- **Second source, a publication of the same data:** Martin F et al. *Transplantation* 2026;110:e655–e669 (GODT 2024 report), abstract: "A record 173 727 solid organ transplants were performed worldwide in 2024 … information from 92 countries". The paper states that GODT data "are collected as part of the Newsletter Transplant exercise", so it is not an independent collection.
- **Cross-check against Newsletter Transplant 2026** (EDQM/ONT, Vol 31, data year 2025), p. 75 table "Kidney Transplants 2025 vs 2024 vs 2023", N (pmp):
  - USA: 28,144 (82.8) / 28,493 (83.4) / 28,378 (81.7).
  - China: 14,968 / 15,387 / 16,013.
  - India: 13,426 / 13,476 / 14,477.
  - Brazil: 5,811 / 5,886 / 6,289.
  - All are identical to the GODT export. The Newsletter is the same ONT data stream, so it confirms the extraction but is **not an independent source**.
- **Third, independent analysis of GODT:** Hao P et al., *EClinicalMedicine* 2026 (PMC12925128), abstract: "Global transplants rose 76% (101,990-179,091)" over 2008–2023, and "Kidney transplantation accounted for 65% of all solid organ transplants in 2023".
  - Their 2023 figure (179,091) is about 4% above GODT's own 172,409. Most likely they counted kidney-pancreas separately or imputed values (not verified).
  - Treat about 172k–179k as the 2023 range.

### 1b. Files built (derived)
- `research/transplant_godt_country_year.csv` has the full country-year table. It adds ISO3 and a World Bank income group.
  - Income group source: `WB_OGHIST_2026_10_08.xlsx`, downloaded from `ddh-openapi.worldbank.org/resources/DR0095334/download`.
  - For calendar year Y we use classification FY(Y+1), published July of Y.
  - The stable `OGHIST.xlsx` link is stale (ends FY23).
- `research/transplant_godt_year_income_totals.csv` sums **reporting countries only**, by year × HIC/LMIC.
- `research/transplant_godt_year_income_gapfilled.csv` is a **derived crude gap-fill**, built as follows:
  - Per country and organ, transplants per million are linearly interpolated between reported years.
  - The rate is held flat before the first report and after the last.
  - Never-reporting countries count as 0.
  - **Caveat:** for 2000–2003 this projects China's and India's 2004/2008 rates backwards, which is the main source of LMIC uncertainty in early years.

| Year | GODT reported (all) | Gap-filled all | Gap-filled HIC | Gap-filled LMIC | LMIC share |
|---|---|---|---|---|---|
| 2000 | 41,259 | 78,040 | 42,263 | 35,777 | 46% |
| 2001 | 44,329 | 79,352 | 43,079 | 36,273 | 46% |
| 2002 | 45,511 | 82,040 | 46,415 | 35,625 | 43% |
| 2003 | 56,263 | 91,793 | 53,828 | 37,964 | 41% |
| 2004 | 92,762 | 97,377 | 57,645 | 39,732 | 41% |
| 2005 | 84,425 | 96,123 | 57,994 | 38,128 | 40% |
| 2006 | 89,366 | 99,757 | 61,835 | 37,922 | 38% |
| 2007 | 91,436 | 101,221 | 63,061 | 38,160 | 38% |
| 2008 | 100,886 | 102,271 | 62,823 | 39,448 | 39% |
| 2009 | 101,864 | 105,392 | 65,642 | 39,750 | 38% |
| 2010 | 104,321 | 108,221 | 67,745 | 40,475 | 37% |
| 2011 | 112,967 | 113,771 | 70,246 | 43,525 | 38% |
| 2012 | 114,660 | 115,375 | 70,489 | 44,886 | 39% |
| 2013 | 117,437 | 117,658 | 73,450 | 44,208 | 38% |
| 2014 | 119,284 | 120,607 | 75,154 | 45,453 | 38% |
| 2015 | 127,382 | 128,496 | 80,662 | 47,834 | 37% |
| 2016 | 130,182 | 138,634 | 81,735 | 56,899 | 41% |
| 2017 | 142,305 | 146,988 | 84,133 | 62,855 | 43% |
| 2018 | 150,616 | 154,717 | 88,913 | 65,805 | 43% |
| 2019 | 157,491 | 162,095 | 91,014 | 71,081 | 44% |
| 2020 | 129,793 | 133,781 | 82,141 | 51,640 | 39% |
| 2021 | 144,304 | 150,721 | 87,683 | 63,038 | 42% |
| 2022 | 157,523 | 164,481 | 91,747 | 72,734 | 44% |
| 2023 | 172,409 | 182,153 | 100,336 | 81,817 | 45% |
| 2024 | 173,727 | 185,850 | 104,463 | 81,387 | 44% |

- **Central values for modelling (derived):**
  - Global SOT ≈ 78k (2000) → 105k (2010) → 162k (2019) → 134k (2020, COVID dip) → 186k (2024, gap-filled).
  - About 55–60% of procedures are in HIC (2000–2024).
- **Suggested range:**
  - Lower bound: GODT-reported only.
  - Upper bound: gap-filled +10%. The +10% is our judgement, not a sourced figure. It covers non-reporting countries with some activity and possible under-reporting.
  - GODT's "≤ 10% of global needs" statement is about unmet need, not under-reporting, so it does not support this margin.
- **LMIC early-year caveat:** the 2000–2003 LMIC gap-filled values (about 36k) rest mostly on back-projection. China reported 13,210 SOT in 2004. Use a wide range here, ±40%.

## 2. Prevalent SOT recipients (functioning graft) and prevalent/annual ratios

_Compiled by sub-agent research; tables are in research/transplant_prevalence_*.csv and raw files in data/raw/transplant/PREV_*._


Research agent, accessed 2026-12-11. Purpose: turn GODT annual transplant procedures into prevalent recipients using a **prevalent/annual ratio** (R = recipients alive with a functioning graft at a date ÷ transplants performed in that year).
Every source tried is logged in `research/_sources_prevalence_partial.csv`. Raw files are saved unmodified as `data/raw/transplant/PREV_*`.

Labels used below:
- **Measured**: read directly from a registry table or text.
- **Derived**: computed by me (ratios, figure digitization, pmp arithmetic).
- **Recalled, unverified**: from memory. There is almost none of this; it is flagged where it occurs.

### Headline ratios (all derived)

| Registry / geography | Organ | Prevalence date | R (recent) | R (around 2000–2010) | Notes |
|---|---|---|---|---|---|
| USRDS, USA | kidney | 31 Dec | 9.7–10.4 (2019–2024); 10.0 in 2024 | 7.1 (2000) → 9.6 (2009) → 11.2 peak (2014) | Ratio falls after 2015 because the transplant count rises fast (+60% from 2014 to 2024) |
| OPTN/SRTR, USA | kidney | 30 Jun | 10.8 (2020) | 6.7 (2000), 9.2 (2008)* | *2000–2008 uses an older end-of-year count that censors cases lost to follow-up. It sits about 7% below the 2009+ series |
| OPTN/SRTR, USA | liver | 30 Jun | 11.1 (2020) | 5.2 (2000), 7.3 (2008)* | Big jump at the 2008/09 method break (46.2k → 56.5k) |
| OPTN/SRTR, USA | heart | 30 Jun | 10.1 (2020) | 7.3 (2000), 9.5 (2008)* | Same year, two methods: 2008 = 20,442 (old) vs 23,315 (new) |
| OPTN/SRTR, USA | lung | 30 Jun | 5.8–6.6 (2019–2020) | 3.9 (2000), 5.0 (2008) | Lung R is about half of kidney |
| OPTN/SRTR, USA | K+L+H+Lu combined | 30 Jun 2020 | 10.5 | – | 409,039 grafts ÷ 38,863 transplants (GODT) |
| NHSBT, UK | kidney | 31 Mar | 13.9 (2025), 14.4 (2026) | 9.8 (2010), 10.5 (2015) | Denominator is the financial year ending that 31 March |
| NHSBT, UK | liver | 31 Mar | 13.5 (2025) | 11.3 (2010), 9.7 (2015) | |
| NHSBT, UK | cardiothoracic | 31 Mar | 12.3 (2025) | 12.9 (2010), 10.1 (2015) | Heart and lung combined |
| NHSBT, UK | pancreas | 31 Mar | 14.0 (2025) | 7.8 (2015) | |
| NHSBT, UK | all patients | 31 Mar 2025 | 13.6 | – | 62,900 ÷ GODT GBR calendar-2024 SOT total of 4,637 |
| ANZDATA, Australia | kidney | 31 Dec | 13.2 (2024–2025) | 10.1 (2010) | COVID transplant dip pushed R to 15.3 in 2021 |
| ANZDATA, New Zealand | kidney | 31 Dec | 12.2–14.4 (2023–2025) | 13.2 (2010) | Small numbers |
| CIHI CORR, Canada | kidney | 31 Dec | naive 9.6–11.0; Quebec-adjusted 12.3–14.1 (2022–2024) | naive 9.4, adjusted 12.1 (2005) | The prevalence count excludes Quebec; see the Canada section |
| ERA Registry, Europe | kidney | 31 Dec | 10.0 (2023), 10.5 (2022) | 10.0 (2011, pooled individual-data countries) | |
| ERA, European upper-middle-income / LMIC countries | kidney | 31 Dec 2009/2011 | – | Turkey 2.0–3.9, Romania 5.4–5.8, Russia 6.1–6.4, Serbia 6.5–8.7, Bosnia 7.4–8.2, Ukraine 5.4/12.3 | Noisy; registry coverage is incomplete |
| ISN-GKHA, global (around 2018) | kidney | various | HIC 9.4; UMIC 8.6; lower-middle 6.3 | – | Ratio of country **medians** (363/38.5, 80/9.3, 27/4.3) |
| Japan (model) | kidney | 2023 | about 17.6 | – | 31,552 modelled ÷ 1,792 (GODT 2023). Living-donor dominated |

### How to apply the ratios

1. **The ratio depends on the series.** R(t) = P(t)/A(t) works out as the sum over past years of A(t−k)·S(k), divided by A(t), where S(k) is graft-and-patient survival k years after transplant. R therefore rises when transplant volume is flat or falling (US 2008–2014, UK 2021) and falls when volume is growing fast (US 2015–2024). A fixed ratio applied to GODT counts gives a sensible order of magnitude. For a 2000–2024 series, accumulate instead: P(t) = Σ_k A(t−k)·S(k), with survival from the graft-survival agent. Use these ratios to calibrate or validate that accumulation, for example as a check that modelled US kidney P(2024) is about 286k.
2. **HIC central values, kidney:** about 10 in North America and Europe in the 2010s–2020s (USRDS, SRTR, ERA, CIHI naive). About 13–14 in the UK and Australia/NZ, where volume growth is slower and graft survival is high. Range 9–14.
3. **Other organs (US 2020, UK 2025):** liver 11–13.5, heart (or UK cardiothoracic) 10–12, lung about 6, pancreas 8–14. For an all-organ conversion of GODT totals in HIC, about 10.5 (US 2020) to 13.6 (UK 2025).
4. **Ratios were lower around 2000:** US kidney about 7 and US liver about 5 under the older end-of-year method. The modern SRTR method assumes recipients lost to follow-up are still alive with a functioning graft, so it is biased upward. The older method censors them, so it is biased downward. USRDS has one consistent method throughout and gives kidney R of 7.1 in 2000, 8.1 in 2005 and 9.9 in 2010.
5. **LMIC ratios are lower, roughly 4–8 (kidney).** Shorter graft and patient survival, steeply growing programs, and incomplete follow-up all pull R down. Evidence: GKHA medians by income group (lower-middle 6.3, upper-middle 8.6, HIC 9.4) and ERA-reported Turkey, Romania, Russia and Serbia (2–9). Treat this as weak evidence. The GKHA medians are ratios of medians over different country sets, and the ERA aggregated-data countries have coverage problems: Turkey's prevalent count looks undercounted relative to its transplant activity, and the Montenegro and Ukraine values are unstable.
6. **Multi-organ recipients:** SRTR and NHSBT count them under each organ. Summing organs therefore overcounts people slightly. NHSBT's "all patients" figure (62,900 in 2025) is about 3% below the sum of its organ rows (65,000).

---

### 1. USRDS Annual Data Report (USA, kidney)

- **Prevalent:** 2026 ADR reference table `ESKD_Ref_D_Modality_2026.xlsx`, **Table D.1** "Percentages & counts of reported ESKD patients: by treatment modality / Incident & December 31 point prevalent patients", section POINT PREVALENT COUNTS, row "Functioning graft". Covers 1980–2024. File: `data/raw/transplant/PREV_USRDS_ESKD_Ref_D_Modality_2026.xlsx`. URL: https://usrds-adr-api.niddk.nih.gov/api/referenceTables?year=2026&referenceTable=ESKD_Ref_D_Modality_2026. Measured.
  - Selected values: 2000 **107,498**; 2005 141,995; 2010 176,748; 2015 206,262; 2020 245,625; 2023 272,727; 2024 **286,061**. All years are in the CSV.
  - Cross-check: the 2025 ADR D.1 has 273,041 (2023) and 245,641 (2020). Revisions between editions are under 0.2%.
- **Annual kidney transplants:** 2026 ADR `ESKD_Ref_E_TransplantProcess_2026.xlsx`, **Table E.7** "Renal transplants: by donor type", Total column, 2003–2023 (2023: **28,132**). For 2000–2002: 2021 ADR **Table E.8** "Counts of renal transplants, by donor type", row All (15,220 / 15,659 / 16,182). For 2024: GODT (28,493), because USRDS has no 2024 transplant count. Measured.
- **Second source:** SRTR kidney on 30 June 2020 was 255,738, about 4% above USRDS's 31 Dec 2020 count of 245,625. SRTR presumes lost-to-follow-up recipients are alive, and its scope differs. The older SRTR end-of-year count for 2008 was 151,986, below USRDS's 163,505. The two US sources bracket each other.
- Series: `research/transplant_prevalence_usrds.csv` (2000–2024).

### 2. OPTN/SRTR Annual Data Report (USA, all organs)

- **2000–2008 (end of year):** OPTN/SRTR 2010 Annual Report, Tables X.16 "Prevalence of People Living with a Functioning Transplant at End of Year", Total row. The live URLs now redirect to the SRTR home page, so I used Wayback copies of `https://srtr.transplant.hrsa.gov/annual_reports/2010/<nn>16_<org>.pdf`. Files: `PREV_SRTR2010_*.pdf`. Measured.

| Organ (table) | 2000 | 2004 | 2008 |
|---|---|---|---|
| Kidney (5.16) | 90,626 | 120,781 | 151,986 |
| Liver (9.16) | 25,964 | 35,800 | 46,173 |
| Heart (11.16) | 16,412 | 18,470 | 20,442 |
| Lung (12.16) | 3,719 | 5,309 | 7,326 |
| Kidney-pancreas (8.16) | 4,969 | 5,984 | 6,838 |
| Pancreas after kidney (7.16) | 673 | 1,385 | 1,649 |
| Pancreas alone (6.16) | 339 | 651 | 963 |
| Intestine (10.16) | 193 | 437 | 765 |
| Heart-lung (13.16) | 251 | 238 | 245 |

- **2008/2009–2020 (30 June):** OPTN/SRTR 2019 and 2020 ADR web chapters (https://srtr.hrsa.gov/adr/2020/Kidney/ etc.). The figures are "Recipients alive with a functioning [organ] graft on June 30 of the year, by age at transplant": Figure KI 105, LI 89, HR 79 and LU 72 in the 2020 ADR. I digitized the "All" series of each figure from the embedded PNG by pixel colour, using the axis gridlines for calibration. This is **derived**, accurate to about ±0.5%. The digitized values match the values stated in the text:
  - Kidney: text says "reaching 255,738 in 2020 (Figure KI 105)"; digitized 256.1k. The 2019 ADR says "reached 244,000 in 2019"; digitized 243.0k.
  - Liver: text says "As of June 30, 2020, 98842 liver transplant recipients were alive with a functioning graft, of whom 87030 received a liver transplant as adults (Figure LI 89)"; digitized 98.7k. The 2019 ADR gives 93,761.
  - Heart: text says "on June 30, 2020, 37,419 recipients were alive with a functioning graft, versus 23,906 in 2009 (Figure HR 79)"; digitized 37.42k and 23.91k. The 2019 ADR says "versus 23,315 in 2008".
  - Lung: no stated total; digitized 8.25k (2009) to 17.04k (2020).
  - Pancreas: no such figure in 2019 or 2020.
  - Definition (2020 ADR Preface, fetched directly): "counts of recipients alive with function include all recipients of that organ who underwent transplant before June 30 of the given year and who have no evidence of graft loss or death. Multi-organ recipients are counted once per organ … Recipients lost to follow-up are assumed to be alive with a functioning graft until evidence, usually a death date, contradicts this assumption."
- **Method break:** the 2009+ series sits about 7% (kidney), about 22% (liver) and about 14% (heart) above the 2008 end-of-year values. My inference is that the 2010 report censored recipients lost to follow-up while the 2019/2020 ADRs assume they are alive. Do not splice the two series without adjusting.
- **Not available:** the 2021–2024 ADRs no longer publish this figure or the counts. I checked all five organ chapters for each year. The full-report PDF URLs return HTML.
- **Annual counts** for the ratios: GODT USA by organ, from `research/transplant_godt_country_year.csv`. GODT's US data are sourced from OPTN, but this is not an SRTR table.
- Series: `research/transplant_prevalence_srtr.csv`. Text-stated and digitized values are on separate rows, marked by the `measured_or_derived` column.

### 3. NHS Blood and Transplant (UK)

- **Source:** the annual "Organ Donation and Transplantation Activity Report", 2009/10 to 2025/26 (https://www.odt.nhs.uk/statistics-and-reports/annual-activity-report/; PDFs `PREV_NHSBT_*.pdf`). Measured.
  - From 2013/14 onward: **Table 2.5** "Number of transplants reported as functioning at 31 March". The 2025/26 report says: "The total approximate number of patients with a functioning transplant on 31 March 2026 is 64,800 (Table 2.5). This reflects information held on the UK Transplant Registry database and excludes those patients who are known to be lost to follow-up." It gives Kidney 47,200; Pancreas 2,300; Cardiothoracic 4,500; Liver 12,800; Intestinal 180. Footnotes: "Approximate number of patients with a functioning transplant being followed up", and "Multi-organ transplants (excluding intestinal transplants) are counted in each organ."
  - 2009/10 to 2012/13: organ chapter text, for example "At 31 March 2010, there were approximately 26,500 recipients with a functioning kidney transplant (including multi-organ transplants) being followed-up".
- **Kidney on 31 March:** 2010 26,500; 2011 28,000; 2012 29,500; 2013 29,000; 2014 31,000; 2015 32,700; 2016 34,400; 2017 35,800; 2018 37,900; 2019 39,700; 2020 41,000; 2021 42,000; 2022 43,100; 2023 44,200; 2024 44,900; 2025 46,000; 2026 47,200.
- **All patients:** 43,300 (2014) → 64,800 (2026). Liver 8,000 → 12,800; cardiothoracic 3,500 → 4,500 (2010 → 2026).
- **Annual transplants:** "Total kidney/pancreas/cardiothoracic/liver/intestinal transplants" for the financial year, from each report's Section 2 summary table (current-year column). Example from 2025/26: kidney 3,278; pancreas 166; cardiothoracic 406; liver 948; intestinal 17. Measured.
- **Caveats:** NHSBT counts are rounded to 100 and are "being followed up", so cases lost to follow-up are excluded (a downward bias). Despite that, UK ratios are the highest of the HIC series. The 2014 total (43,300) is below the sum of its organ rows (44,800), as published.
- **Second source for the UK:** ERA 2009 and 2011 give UK functioning-graft prevalence of 348 and 419.7 pmp. At about 62–63 million population (recalled, unverified) that is roughly 22k and 26k. Both are below NHSBT's 26.5k (March 2010) and 29.5k (March 2012). The ERA 2009 table also lists "Unknown/missing 21 pmp" for the UK. These are consistent in order of magnitude.
- Series: `research/transplant_prevalence_nhsbt.csv`.

### 4. ERA Registry (Europe, kidney)

- The ERA website blocks automated access (HTTP 403 on the annual-report page and on the summary PDF). The full annual reports, which have per-country functioning-graft counts, are only available as CKJ supplementary PDFs, and I could not download those (PMC JS challenge, Europe PMC 500). **Not obtained:** per-country counts by year 2000–2024.
- **What I could get:** the open-access summary articles, via Europe PMC full-text XML (`PREV_ERA_AR*_summary_PMC*.xml`).
  - **2009 summary** (PMC5783206): Table 6 "Prevalence of RRT p.m.p. on 31 December 2009 by treatment modality, unadjusted" (Tx column) and Table 7 "Renal transplantations performed p.m.p. in 2009 by donor type". 45 countries/regions. Measured.
  - **2011 summary** (PMC4377783): Tables 7–8 (prevalence by modality, Tx pmp, 31 Dec 2011) and Tables 9–10 (renal transplants performed pmp, 2011). Measured. Pooled values: individual-data countries 413.1 pmp prevalent vs 41.5 pmp transplanted (R = 10.0); aggregated-data countries 206.6 vs 27.5 (R = 7.5).
  - **2022 and 2023 summaries** (PMC11852260, PMC13146735), measured text:
    - 2023: "On 31 December 2023, the prevalence of KRT was 1101 pmp … 39% were living with a functioning graft. In 2023, the kidney transplantation rate was 43 pmp".
    - 2022: 1074 pmp, 39%, 40 pmp.
    - Derived: about 429 and 419 pmp functioning graft, giving R of about 10.0 and 10.5. This is approximate: the 39% comes from patient-level registries, while the pmp denominators include countries such as Poland that report dialysis only.
  - 2013 summary Table 3 has Tx prevalence pmp by country (for example Norway 648.7, Austria 532.4, Turkey 123.9, Russia 47.8) but no transplant-rate table. The file is saved and not used in the ratios.
- Selected 2011 country ratios (derived): Norway 10.3; Netherlands 10.2; Sweden 11.5; France 10.6; Spain 10.2; Austria 11.2; Finland 14.5; Greece 12.4; Portugal 12.1; Poland 8.9; Croatia 6.5; Serbia 6.5; Romania 5.8; Russia 6.1; Turkey 2.0.
- Series: `research/transplant_prevalence_era.csv` (pmp-based; country, year, prevalent pmp, transplant pmp, R).

### 5. ANZDATA (Australia, New Zealand, kidney)

- **Prevalent:** 49th Annual Report (2026, data to 2025), Chapter 2 tables, **Table 2.1** "Prevalence (pmp) of Kidney Replacement Therapy, 2006-2025", Transplant column (count and pmp). Measured.
  - Australia: 2006 6,978 (341 pmp); 2010 8,509; 2015 10,472; 2020 12,951; 2024 13,984 (514); 2025 **14,387 (521)**.
  - New Zealand: 2006 1,261; 2010 1,452; 2020 2,192; 2025 **2,454 (461)**.
- **Second ANZDATA table:** 48th report **Table 7.8** "Total Number of Transplants Performed and Functioning at End of 2024". Australia: 32,733 performed, 14,069 functioning (by country of residence; Table 2.1 gives 13,984). New Zealand: 5,935 performed, 2,433 functioning. Measured. This also gives a cumulative-survival fraction: 43% of all grafts ever performed in Australia were still functioning at end-2024.
- **Annual transplants:** 48th report **Table 7.1** "Number of Grafts Performed by Country 2005-2024", Total Transplants. Australia 2024: 1,064; NZ 2024: 198. For 2025: interim summary tables, sheet "No of Transplants" (Australia 1,093; NZ 171). Measured.
- **Gap:** prevalence before 2006 and transplants before 2005 are not in these files (they would need older reports).
- Series: `research/transplant_prevalence_anzdata.csv`.

### 6. CIHI CORR (Canada, kidney)

- **Prevalent:** "Dialysis and Pre-emptive Kidney Transplant 2015–2024 data tables", **Table 15A** "Prevalent rate for patients on dialysis or with a functioning transplant in Canada (excluding Quebec), 2005 to 2024", column Functioning transplant (number, RPMP). Measured: 2005 9,847 (399.3 pmp); 2015 14,866 (540.0); 2024 **19,940 (618.6)**. CIHI's definition: "Patients who have had kidney transplants and are still alive with a functioning graft on December 31". Quebec is excluded "because of under-reporting of dialysis data between 2011 and 2019 and transplant data between 2012 and 2024".
- **Annual transplants:** "Historical ODT volumes 1981–2024", **Table 1**, Adult Kidney Total + Pediatric Kidney Total. This is Canada **including** Quebec (Quebec 2012–2024 supplemented from DAD-HMDB). 2024: 1,823; 2023: 2,012. Measured. GODT gives Canada 2023 kidney as 2,078 and 2024 as 1,929, so the sources are close but not identical.
- **Ratio (derived):** naive R = prevalent (excluding Quebec) ÷ transplants (including Quebec), which is biased low. The adjusted R divides transplants by 0.775, the excluding-Quebec population share. I derived that share from Table 19 for 2020–2024 (0.775–0.781) and applied it to all years. This assumes Quebec's per-capita transplant rate matches the rest of Canada. Adjusted R: 12.1 (2005), 13.0 (2015), 14.1 (2024).
- Other organs: CORR's public tables give extra-renal transplant **volumes** (Table 1) but no prevalent functioning extra-renal grafts.
- Series: `research/transplant_prevalence_cihi.csv`.

### 7. Other

- **Global / LMIC (ISN Global Kidney Health Atlas).** Mudiayi D et al., "Global Estimates of Capacity for Kidney Transplantation in World Countries and Regions", *Transplantation* 2022;106(6), doi:10.1097/TP.0000000000003943 (PMC9128615). Data come from national registries, most recent year available. Table 1 gives median kidney transplant prevalence and incidence (pmp) by World Bank income group. Measured:

| Income group | Incidence pmp (n countries) | Prevalence pmp (n countries) | R, ratio of medians (derived) |
|---|---|---|---|
| High | 38.5 (n=44) | 363.0 (n=43) | 9.4 |
| Upper-middle | 9.3 (n=31) | 80.0 (n=25) | 8.6 |
| Lower-middle | 4.3 (n=22) | 27.0 (n=7) | 6.3 |
| Low | 3.5 (n=1) | no data | – |

  The paper also states: "The median global prevalence of KT was 255 pmp (IQR: 58–432) but varied over 200-fold across countries, from 3 pmp in the Bahamas to 693 pmp in Portugal". Country-level values are in its supplement, which I did not obtain.
- **Japan.** "Estimated Number of Prevalent Kidney Transplant Recipients in Japan From 1964 to 2023", *Transplant International* 2025, doi:10.3389/ti.2025.15732 (PMC12755172). Measured text: "By 2023, a total of 47,466 transplants had been performed … The estimated number of prevalent recipients increased over time, reaching 27,935 living-donor recipients, 3,617 deceased-donor recipients, and a total of 31,552 recipients by 2023." This is a **model** (transplant counts × registry graft survival), not a count. R ≈ 31,552 ÷ 1,792 (GODT Japan 2023 kidney) ≈ 17.6 (derived). It is high because about 88% of transplants are from living donors and graft survival is long.
- **Brazil (ABTO RBT):** not researched. To my knowledge (recalled, unverified) the RBT reports annual transplant activity, not prevalent recipients.
- **Global count of living SOT recipients:** no published global estimate found. The GODT 2023 report's procedure count (about 172,409 SOT in 2023) appeared in search snippets only, and I did not verify it on the page. As a crude derived order of magnitude: about 172k procedures × R of 8–11 gives roughly 1.4–1.9 million people worldwide alive with a functioning solid-organ graft. This is a rough check, not a source.

### Failed or unavailable (details in the sources CSV)

- ERA annual-report pages and PDFs: 403. CKJ supplementary full reports: PMC JS challenge or Europe PMC 500. UHasselt copy: 503.
- SRTR full-report PDFs (2023/2024): redirect to HTML. SRTR 2018 web ADR: 404. SRTR 2021–2024 ADRs: the measure is no longer published. The 2010 tables survive only on Wayback.
- ERA 2021 and 2007 summaries: Europe PMC 500. ERA 2008 and 2015: timeouts.
- ANZDATA old 47th-report URL: 404.
- NHSBT 2004 report: no functioning-transplant count.

## 3. Graft and patient survival after SOT (all measured unless stated otherwise)

### 3a. High-income countries

| Organ | Metric | 1 y | 3 y | 5 y | 10 y / median | Geography, cohort | Exact location | Source |
|---|---|---|---|---|---|---|---|---|
| Kidney, deceased donor (DD) | Graft survival | 95% (95–96) | – | 86% (85–87) | – | UK; 1-y: tx Apr 2020–Mar 2024; 5-y: tx Apr 2016–Mar 2020; first adult kidney-only | Table 6.1, "UK" row | NHSBT Annual Report on Kidney Transplantation 2024/25 (`nhsbt-kidney-transplantation-report-2425.pdf`) |
| Kidney, DD | Patient survival | 96% (96–97) | – | 84% (83–85) | – | same | Table 6.1 | same |
| Kidney, living donor (LD) | Graft survival | 99% (98–99) | – | 94% (93–95) | – | same | Table 6.2 | same |
| Kidney, LD | Patient survival | 99% | – | 94% (93–94) | – | same | Table 6.2 | same |
| Kidney, DD | Graft survival | – | – | DBD 77.4%, DCD 75.8% | – | US, adults, tx 2016–2018 | Fig KI 58 text: "(75.8% versus 77.4%" | OPTN/SRTR 2023 ADR Kidney, AJT 2025 (PMC12414513) |
| Kidney, DD vs LD | Graft survival | – | – | DD 82.2% vs LD 90.0% (age 18–34); DD 66.1% vs LD 80.2% (age ≥65) | – | US | Abstract | same |
| Kidney, DD | Median graft survival (half-life) | – | – | – | 8.2 y (tx 1995–99) → est. 11.7 y (recent era) | US, n=331,216 adult tx 1995–2017 | Abstract: "Median survival for deceased donor transplants increased from 8.2 years in era 1995-1999 to an estimated 11.7 years" | Poggio ED et al. Am J Transplant 2021 (doi 10.1111/ajt.16463), abstract via Europe PMC |
| Kidney, LD | Median graft survival | – | – | – | 12.1 y (1995–99) → est. 19.2 y (2014–17) | same | Abstract | same |
| Kidney, all donors | Overall graft survival | 93.7% | – | 80% | 60.6% at 10 y | Germany, Charité single centre, 1997–2017 | Results/Fig 3 | Mayrdorfer M et al. JASN 2021;32:1513 (PMC8259637) |
| Liver, DD | Graft failure | 7.9% (survival ≈92.1%) | 15.8% | 20.7% | 36.7% failure at 10 y | US adults; tx year 2022 / 2020 / 2018 / 2013 | Fig LI 49 | OPTN/SRTR 2023 ADR Liver (PMC12334193) |
| Liver, all adults | Patient mortality | 6.5% | 14.0% | 19.0% | 34.6% at 10 y | US | Fig LI 51 | same |
| Liver, LD | Graft failure | 6.6% | 13.6% | 21.2% | 40.8% at 10 y | US adults | Fig LI 50 | same |
| Liver, DD elective | Patient survival | 95.1% (94.0–95.9) | – | 83.3% (81.8–84.7) | – | UK; 1-y: tx 2020–24; 5-y: tx 2016–20 | Tables 3.5, 3.6 | NHSBT Liver Transplantation report 2024/25 |
| Heart | Patient survival | 89.0% (86.4–91.2) | – | 74.8% (71.2–78.1) | – | UK, first adult; 1-y: tx 2020–24; 5-y: tx 2016–20 | Tables 6.2, 6.3 | NHSBT Heart Transplantation report 2024/25 |
| Heart | Patient survival | – | – | 80.3% (adult) | – | US ("In 2023, 5-year posttransplant survival was 80.3% in adult recipients") | Abstract | OPTN/SRTR 2023 ADR Heart (PMC12414510) |
| Heart | Median survival | – | – | – | 12.5 y (14.8 y if 1-y survivor) | International (ISHLT registry), tx 2002–2009 | Text, Fig 5–6 | Khush KK et al. ISHLT 36th adult heart report, JHLT 2019 (PMC6816343) |
| Lung | Patient survival | 83.7% (79.7–86.9) | – | 54.8% (50.9–58.6) | – | UK, first adult | Tables 6.2, 6.3 | NHSBT Lung Transplantation report 2024/25 |
| Lung | Patient survival | 88.5% (tx 2022) | 71.3% | 59.7% | 31.8% at 10 y (tx 2013) | US | Fig LU 46 | OPTN/SRTR 2023 ADR Lung (PMC12334194) |
| Lung | Median survival | – | – | – | 6.7 y (8.9 y if 1-y survivor) | International (ISHLT), tx 2010–Jun 2017 | Text, Fig 4 | Chambers DC et al. ISHLT 36th adult lung report, JHLT 2019 (PMC6816340) |
| Pancreas (SPK) | Patient survival / pancreas graft survival | 96% / 89% | – | 93% / 86% | – | UK first SPK | Tables 6.1, 6.2 | NHSBT Pancreas & Islet report 2024/25 |

### 3b. LMIC (kidney only; we found no comparable LMIC registry-level data for other organs)

| Setting | Graft survival | Patient survival | Cohort | Source |
|---|---|---|---|---|
| Brazil (UMIC), Hospital do Rim, São Paulo; n=11,436 | 5-y: LD 83.3% → 93.1%; standard DD 60.7% → 79.7%; ECD 46.5% → 71.5% (1998–2002 → 2011–2014) | 5-y: LD 92.3% → 97.3%; standard DD 79.7% → 89.2% | Single centre (high-volume) | Pestana JM. Braz J Nephrol 2017;39(3), Table 4 |
| South Africa (UMIC), Johannesburg public hospital, 2012–2022, n=194 | 1-y 87.9%, 5-y 65.6% ("The one- and five-year graft survival rates were 87.9% and 65.6%") | 1-y 90.0%, 5-y 77.4% | Single centre | Hussaini SA et al. Pharmaceutics 2026;18(1):132 (PMC12845319) |
| India (LMIC), Armed Forces tertiary centre, DD kidney, n=92 | 3-y 91.6%, 5-y 77.1% | 3-y 83.3%, 5-y 70.8% | Single centre | Mukherjee D et al. Med J Armed Forces India 2020 (PMC6994763), abstract |
| India, CMC Vellore, paediatric/adolescent 1991–2016, n=139 | 5-y 89.9% / 94.2% (two eras) | 5-y 92.1% / 95.3% | Single centre | Mohapatra A et al. Pediatr Transplant 2021 (PMC7615901), abstract |

- Hariharan S et al. (Transplantation 2024, "Long-term Kidney Transplant Survival Across the Globe") compiled national data that include Brazil and India. Its abstract reports only the highest 5-y graft survivals: LD Korea 95%, Singapore 94%, Italy/Finland/Japan 93%; DD Korea 93%, Italy 88%, Japan/Singapore 86%. We did not access the full text, so Brazil and India national values are **not extracted**.
- **Derived reading for modelling:**
  - **HIC 5-y kidney graft survival.** About 86% (UK DD) to 94% (UK LD). US DD is about 76–77% at 5 y, older cohorts. Median DD graft survival is about 11–12 y, LD about 19 y.
  - **LMIC kidney (single-centre, upper-middle-income heavy).** 5-y graft survival is about 65–80% for DD/mixed and about 90% for LD in the best centres. 5-y patient survival is about 70–90%.
  - **Suggested LMIC haircut versus HIC.** About 10–20 percentage points lower 5-y patient/graft survival. This is a judgement from the small studies above, not a pooled estimate.
  - **Heart and lung.** Median survival is about 12.5 y and about 6.7 y (ISHLT, mostly HIC).
  - **Liver.** 10-y patient mortality is about 35% (US), implying a median well beyond 10 y. This is derived and approximate.
- **Gap:** no pooled LMIC survival data for liver, heart or lung were found. The Africa scoping review (Davis 2023, World J Surg) reports no pooled survival in its abstract.

## 4. HSCT activity and survival

_Compiled by sub-agent research; tables are in research/transplant_hsct_*.csv and raw files in data/raw/transplant/HSCT_*._


Accessed 2026-12-11. Raw files are in `data/raw/transplant/HSCT_*`. Year series are in `research/transplant_hsct_*.csv`. Every source tried is logged in `research/_sources_hsct_partial.csv`.

**Labels used below:**
- **measured** = printed in the source text or table.
- **derived** = arithmetic on printed numbers.
- **chart-read** = read by eye from a figure.
- **recalled, unverified** = from memory.

### Definitions

- **WBMT** counts *patients receiving their first HCT* in the survey year. Re-transplants are excluded; they are about 10% of HCT in developed countries (Niederwieser 2022, Discussion).
- **EBMT abstracts** report a *total HCT* figure that includes re-/additional transplants. The allo/auto split they give changes basis:
  - up to 2017 it refers to patients with a first HCT;
  - from 2018 it refers to all HCT.
  - See the `split_basis` column in the CSV.
- **EBMT coverage** is Europe plus collaborating non-European countries. In 2024 that was 42 European and 12 collaborating countries: Algeria, Iraq, Iran, Jordan, Lebanon, Nigeria, Saudi Arabia, Singapore, Syria, Tunisia, UAE and South Africa (2024 report, Methods).
- **CIBMTR US slide counts** are first HCT in recipients registered with CIBMTR.
  - Allogeneic reporting is mandatory (SCTOD), so allo counts are complete.
  - Autologous reporting is not mandatory, so auto counts are an undercount. CIBMTR estimated 13,924 auto HCT in 2018 against about 11,950 registered.

### 1. WBMT global activity

Full year-by-region table: `transplant_hsct_wbmt_global_by_year.csv`.

| Year | Total | Allo | Auto | Teams / countries | Source (all measured unless noted) |
|---|---|---|---|---|---|
| 2006 | 50,417 (first report) / 46,563 (revised) | 21,516 / 20,333 | 28,901 / 26,230 | 1,327 / 71 | Gratwohl JAMA 2010 abstract; Niederwieser Haematologica 2022 Table 1 |
| 2007 | 48,709 | 21,904 | 26,805 | – / 68 | Atsuta Haematologica 2024 Table 1 |
| 2008 | 51,536 | – | – | 1,407 | Gratwohl Haematologica 2013: "increased from 46,563 in 2006 to 51,536 in 2008 (+10%)" |
| 2012 | 68,146 | 31,926 | 36,220 | 1,566 / 77 | Niederwieser BMT 2016, Table 1 "TOTAL PATIENTS" |
| 2013 | 71,036 | 33,572 | 37,464 | 1,570 / 78 | Niederwieser BMT 2019, Table 1; world TR 128.5/10M |
| 2016 | 82,718 | 38,425 | 44,293 | 1,662 / 86 | Niederwieser 2022 Table 1 (the paper calls 2016+ data "prediction based on currently available incomplete and non-validated data") |
| 2017 | ≥86,844 (projection) | | | | Niederwieser 2022 text |
| 2018 | 93,105 | 44,425 | 48,680 | 1,768 / 89 | Atsuta 2024 abstract and Table 1 |

**Cumulative totals:**
- Niederwieser 2022 abstract: "bringing the total to 1,298,897 procedures. Assuming a frequency of 84,000/year, 1.5 million HCT were performed by 2019 since 1957."
- Niederwieser 2022 text: "10,000 in 1985, to 500,000 in 2005 and doubled to 1 million HCT by 2012."
- Lancet Haematol 2015 (Gratwohl, abstract): "an estimated 1 million by December, 2012".

**Transplant rate (TR, per 10M population) by region, 2016** (Niederwieser 2022 abstract, measured):
- North America 560.8; Europe 438.5; Latin America 76.7; SEA/WPR 53.6; AFR/EMR 27.8.
- The text splits AFR/EMR further: EMR 36, Africa 9.
- Country allogeneic TR ranged from 0.3 (Morocco) to 414.0 (Israel), median 47.6. Country autologous TR ranged from 0.1 (Egypt) to 705.9 (Iceland), median 99.1.

**Regional counts:**

| Region | 2006 (allo / auto) | 2016 (allo / auto) | 2018 (allo / auto) |
|---|---|---|---|
| EUR | 9,128 / 15,088 | 15,422 / 21,946 | 17,031 / 23,272 |
| North America | 5,458 / 6,730 | 8,138 / 12,006 | 8,787 / 12,679 |
| SEAR/WPR | 4,058 / 3,038 | 11,905 / 6,884 | 14,587 / 8,111 |
| Latin America | 886 / 947 | 1,635 / 2,561 | 2,172 / 3,163 |
| EMR/AFR | 803 / 427 | 1,325 / 896 | 1,848 / 1,455 |

**Income-related findings:**
- **No HSCT below income thresholds:** none were performed in countries with GNI per capita below US$680 (2006; JAMA 2010) or below US$1,260 (2012; BMT 2016 / Lancet Haematol 2015).
- **Correlation with GNI per capita, 2018** (Atsuta 2024, Table 2): r = 0.79 for autologous, 0.66 for allogeneic, 0.68 for unrelated-donor allogeneic.
- **2006–2008 trend by income group** (Gratwohl 2013): "positive and increasing linear trend (P=0.02, total HSCT) for the absolute number of HSCT in high income countries but none for the middle (P=0.57) and low (P=0.35) income countries". Figure 2 splits 146,808 HSCT by World Bank category, but only as a chart; there are no printed numbers.
- **No WBMT table of counts by World Bank income group was found.** A HIC/LMIC split would have to be derived from regional or country data, e.g. EUR + North America ≈ HIC, with exceptions such as Turkey and Russia being non-HIC inside EUR, and Japan, Korea and Australia being HIC inside SEAR/WPR. Country-level tables exist only as maps.

**After 2018:** no WBMT global survey with data for 2019 or later was found (failure logged). Regional LMIC registries partly fill the gap (`transplant_hsct_lmic_registries_by_year.csv`):
- **China (CBMTRG)**, mostly allo; autologous is under-reported:
  - 2019: 12,323 total (9,597 allo)
  - 2020: 13,415 (10,042 allo)
  - 2021: 18,110 (12,744 allo)
  - 2022: 18,194 (12,632 allo)
  - 2023: 21,714 (allo >15,000)
- **LABMT (Latin America):**
  - 2018: 5,642 HCT in 14 countries
  - 2022: 6,767 HCT in 12 countries (2,646 allo / 4,121 auto), TR 103/10M
- **Pakistan:** 806 HCT over 2021–22 (595 allo).
- **India (ISBMT):** 26,843 HCT cumulative over 1983–2022 (15,677 allo / 11,166 auto); 114 centres.

### 2. EBMT annual activity, 1999–2024

Full series: `transplant_hsct_ebmt_by_year.csv`. All values come from the survey abstracts (measured). Totals for 2001–2007 are derived as first HCT plus re-/multiple transplants.

| Year | Total HCT | Allo | Auto | Centres / countries |
|---|---|---|---|---|
| 2000 | 19,136 (basis unclear) | 33% | 67% | 619 / – |
| 2005 | 27,941 (derived) | 8,890 (first) | 15,278 (first) | 597 / 43 |
| 2010 | 33,362 | 12,276 (patients) | 17,736 (patients) | 634 / 48 |
| 2015 | 42,171 | 16,030 (patients) | 21,596 (patients) | 655 / 48 |
| 2019 | 48,512 | 19,798 | 28,714 | 700 / 51 |
| 2020 | 45,364 | 18,796 | 26,568 | 690 / – |
| 2024 | 47,204 | 21,023 | 26,181 | 688 / 53 |

- **Milestones:** the 2024 report says the survey "surpassed one million HCTs reported since 1990".
- **Spread of rates within EBMT, 2024 allo TR:** 2.7/10M (Georgia) to 422.75/10M (Lithuania), median 148.4. Auto TR ranged from 1.96 (Azerbaijan) to 496.5 (Netherlands), median 239.5.
- **Income groups:** the 2009 abstract reports trend tests by World Bank category: "allogeneic HSCT increased in all World Bank Categories… autologous HSCT increased in middle- and low-income countries".

### 3. CIBMTR — United States

Full series: `transplant_hsct_cibmtr_us_by_year.csv`. Annual 2000–2024 values are **chart-read** (about ±200) from the 2025 US Summary Slides, slide 3, "First cellular therapies in US, per year, 1980–2024". The slide is an image only, with no data labels.

**Chart-read values:**

| Year | Allo | Auto |
|---|---|---|
| 2000 | ≈3,700 | ≈4,850 |
| 2010 | ≈6,600 | ≈8,450 |
| 2019 | ≈8,750 | ≈12,150 |
| 2020 | ≈8,300 | ≈11,550 |
| 2024 | ≈9,550 | ≈11,400 |

CAR-T in 2024 was about 5,500.

**Exact checks (measured):**
- **2018** (D'Souza BBMT 2020): "an estimated 13,924 autologous, 2,371 HLA-matched related donor, 4,309 unrelated adult donor, 1,503 haploidentical… and 466 cord blood transplants". The allo categories sum to 8,649 (derived).
- **2019** (Auletta TCT 2022): "a total of 23,535 transplantations were reported", and "Among the 9,299 allogeneic HCTs". That leaves 14,236 auto (derived).

**HRSA bloodstemcell.hrsa.gov** returned 403 Access Denied to both curl and WebFetch, so it could not be used as a second source.

### 4. Overall survival

Full table with CIs: `transplant_hsct_survival.csv`.

**High-income — United States** (CIBMTR 2025 Summary Slides 60–61). The 3-year values are measured from the speaker notes; the 1- and 2-year values are chart-read (±2 percentage points).

| Cohort | Allo 1y | Allo 2y | Allo 3y | Auto 1y | Auto 2y | Auto 3y |
|---|---|---|---|---|---|---|
| 2019–23 (allo n=43,494; auto n=59,171) | ≈76 | ≈67 | 63.6 (63.1–64.1) | ≈94 | ≈89 | 83.9 (83.5–84.2) |
| 2014–18 | ≈72 | ≈62 | 58.6 | ≈92 | ≈86 | 81.2 |
| 2009–13 | ≈67 | ≈57 | 52.8 | ≈91 | ≈84 | 77.8 |
| 2004–08 | ≈62 | ≈52 | 47.6 | ≈87 | ≈78 | 70.8 |

Other US figures (measured):
- 100-day OS in 2018: allo 92%, auto 98% (D'Souza 2020).
- 2010–19 adults, allo: 100-day 90%, 3-year 53%. Children: 93% and 74% (Auletta 2022).

**Upper-middle income — Brazil** (HCTBR, SBTMO–CIBMTR; 44 centres; 2012–2023; Simione, JBMTCT 2025; measured):
- **Allo (n=5,984):** OS 68.5% at 1 year, 59.8% at 2 years.
  - 2-year OS by donor: matched related 61.8, mismatched related 54.0, unrelated 63.3.
  - 2-year non-relapse mortality (NRM) 21.6%.
- **Auto (n=5,226):** OS 88.9% at 1 year, 82.0% at 2 years; 2-year NRM 8.0%.
- Brazil's 1-year allo OS (68.5%) sits close to the US 2009–2013 cohort (≈67%), about 7 percentage points below the US 2019–23 cohort.

**Contrasts by country resources** (measured):
- **CIBMTR, ALL, 38 countries, 2005–2013** (Wood BBMT 2018): transplants in the lowest Human Development Index (HDI) quartile had HR 2.42 (1.64–3.57) for mortality. That meant 100-day OS of 77% versus 88% in all other quartiles.
- **WBMT, upfront auto-HCT for myeloma, 61,725 patients, 9 registries, 2013–2017** (Am J Hematol 2024 abstract): 3-year OS ranged from 69% to 84% across registries; NRM was 1–3% at 12 months. The variability is attributed partly to "macroeconomic factors". Full text was blocked, so the per-registry figures were not obtained.
- **India:** no registry-level 1- or 2-year OS was found. The review by Nair (MJAFI 2023, Tables 3 and 4) gives only 5-year OS from single centres:
  - allo 40.1–47.0%;
  - mixed allo + auto 65%;
  - paediatric allo 36–68% (no time point stated).
- **No African registry OS was found.**

### Caveats

- **WBMT versus EBMT basis:** WBMT counts first HCT, while EBMT totals include re-transplants (about 8–10%). Don't add the two series together or mix them without adjusting.
- **2006 has two WBMT values:** 50,417 (JAMA 2010) and the later revised 46,563. Prefer 46,563, because the later trend series uses it.
- **China 2022 does not add up:** the abstract's 12,632 allo + 6,562 auto = 19,194, not the 18,194 stated.
- **Unverified Indian allo counts:** ISBMT allogeneic counts of 560 (2013) and 1,665 (2022) appeared only in a search snippet and are marked "NOT verified" in the CSV.
