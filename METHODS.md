# Immunocompromised people by World Bank income group, 2000–2024: methods

Reproduce: `uv run python -I build.py`. `fetch.py` re-downloads the World Bank and WHO API files. Every other raw file sits under `data/raw/`, unmodified. Parameters and their sources are in `params.yaml`; the log of every source tried is in `sources.csv`.

## 1. Definition (main estimate)

Point prevalence: people in at least one of these groups in a given year.

| Component | Operationalisation |
|---|---|
| HIV | Untreated PLHIV + PLHIV on ART with CD4 < 200 |
| Solid organ transplant (SOT) | Recipients alive with a functioning graft |
| HSCT | Recipients within 2 years of transplant + allogeneic long-term survivors still on immunosuppression |
| Cancer, systemic therapy | Non-haematological cancer patients receiving systemic anticancer therapy at a point in time |
| Haematological malignancy | GLOBOCAN 5-year prevalence (leukaemia, lymphomas, myeloma) |
| Immunosuppressive drugs | Oral glucocorticoids for ≥ 3 months, plus users of L04A (conventional immunosuppressants, biologics, JAK inhibitors) |
| PID, asplenia | Diagnosed primary immunodeficiency; living after splenectomy |

Groups:
- HIC = World Bank high income.
- LMIC = upper-middle + lower-middle + low income.
- The latest classification (FY2027, July 2026) applies to every year. Economies with no current group take their last historical group; Venezuela is LM, per OGHIST FY27.

## 2. Bottom-up construction

All components are built country × year, 2000–2024. Population comes from WDI 5-year age and sex bands.

**HIV**
- Source: UNAIDS 2025 estimates. WHO GHO fills gaps.
- Countries without published estimates (USA, China, India, Russia, Japan, most of Western Europe) get the UNAIDS **regional residual** (region total minus published countries).
- The residual is split by time-varying national anchors (`params.yaml: hiv.national_anchors`, each verified against its source). Where no anchor exists, the nearest observed prevalence is used, then the regional median.
- Imputed countries get the residual ART share. Before 2010 the UNAIDS regional ART counts omit unpublished countries (Western/Central Europe and North America coverage jumps from 27% to 58% between 2009 and 2010), so for those years the coverage of reporting countries in the region is used instead.
- Global PLHIV reproduces UNAIDS exactly.
- CD4 < 200 share:
  - On ART: 15% in 2005, falling to 5.8% from 2016.
  - Untreated: everyone counted. The `hiv_ahd_only` sub-column shows the count if only untreated people with CD4 < 200 (17%) were counted.

**SOT**
- Source: GODT procedures by organ.
- Gaps are filled per country and organ:
  - Interpolated inside the series.
  - Carried flat for ≤ 3 years after the last report.
  - Back-cast with the income-group median log-slope.
  - Countries that never reported take the peer median rate per million.
- Prevalence is a stock–flow model, P(t) = P(t−1)(1 − λ(t)) + T(t). Graft-loss-or-death rates λ and the initial stock/annual ratio are calibrated to USRDS/SRTR for the US and NHSBT/ANZDATA for other HIC. LMIC use 1.5× loss and 0.6× initial ratio (assumed).
- Validation is in `output/sanity_checks.csv`: US kidney 2024 at 0.98 of USRDS; UK kidney 0.93; Australia 0.96; GKHA LMIC kidney prevalent/annual ratios matched within 10%.

**HSCT**
- WBMT world activity for 2006–2018. Back-cast at 4%/yr and extrapolated at 2.5%/yr after 2018 (flagged).
- Split by HIC share (83% → 75%) and allogeneic share; 2-year survival person-years in the window.
- 85% of HSCT recipients are already counted in haematological 5-year prevalence and are removed (assumed). Only the remainder appears as "HSCT".

**Cancer**
- GLOBOCAN 2024 country incidence (excluding NMSC) and 5-year prevalence.
- Back-cast to 2000 using:
  1. Demographic change: GLOBOCAN 2024 age-specific rates by income group × WDI age structure.
  2. An age-standardised rate trend per income group, calibrated so that growth matches GBD 2023 counts.
- The back-cast reproduces earlier GLOBOCAN editions within 1% for 2018–2022 and 7–11% higher for 2002–2012. Those older editions are partly non-comparable.
- On therapy = incidence × indication (Wilson 2019: 55–60%) × share of need met (assumed, rising over time) × months on therapy / 12 (Daniels 2021: 4.6 → 6.9 months in HIC).

**Drugs**
- Long-term oral corticosteroids = adults × point prevalence: 0.85% in HIC (US NHANES 1.2%, UK THIN 0.79%, France 0.6–0.7%, population-weighted); 0.45% in LMIC (assumed). Held flat over time.
- Non-glucocorticoid immunosuppressants: the Swedish and Norwegian registry L04A users per capita are the trend, from 3.7/1000 in 2000 (back-extrapolated) to 16.7/1000 in 2024. This rate is then:
  - × 0.9, removing L04A agents prescribed for non-immunosuppressive indications;
  - × 0.8, converting annual users to point prevalence;
  - × 0.8 for HIC, × 0.15 / 0.06 / 0.03 for UM / LM / L.
- 20% of steroid users are also on L04A and 10% have active cancer; both are removed.

**PID and asplenia**
- Fixed rates per 100k (H vs LMIC), derived from registry and surgical incidence evidence (see `params.yaml`). Weak evidence; wide ranges.

**Overlap deduplication (explicit)**

| Overlap | Handling | Basis |
|---|---|---|
| HSCT ⊂ haem malignancy | Remove 85% | Assumed; most HSCT indications are haematological malignancies |
| Steroids ∩ L04A | Remove 20% of steroid users | Assumed, informed by the Wallace 2020 drug mix, whose categories sum to ~120% |
| Steroids ∩ active cancer | Remove 10% | Assumed |
| SOT recipients on immunosuppressants | Not counted under drugs | Nordic L04A users are mostly non-transplant; the 10% L04A exclusion absorbs this |
| HIV ∩ others, cancer on SACT ∩ heme | Ignored | Small; GLOBOCAN non-heme incidence excludes heme codes |

Remaining double counting is probably < 5% of totals. Residual triple overlap (for example a transplant recipient with cancer) is ignored.

## 3. Uncertainty

- Monte Carlo: 4,000 draws, seed 20261211.
- Parameters with ranges get triangular draws (low, mode, high). The HIV uncertainty factor uses the UNAIDS global bound ratios, drawn comonotonically.
- Reported intervals are the 2.5–97.5 percentiles for each group-year. LMIC = sum of UM + LM + L within each draw.
- Intervals cover parameter uncertainty only, not structural uncertainty (the definition, how comparable the anchors are). They are too narrow for LMIC drug use and for back-cast years.

## 4. Top-down cross-check (HIC)

- Weighted least squares of log prevalence on year, using core anchors:

  | Anchor | Year(s) | Prevalence |
  |---|---|---|
  | Harpaz (US NHIS) | 2013 | 2.7% |
  | German SHI claims | 2020–22 | 2.7–2.8% |
  | EPOCH-US claims | 2022 | 2.9% |
  | Maccabi (Israel) | 2019 | 2.0% |
  | France SNDS | 2018 | 1.4% |

- Uncertainty: bootstrap by study; slope clipped to ±5%/yr.
- Excluded as not comparable: NHIS 2021 (6.6%, new self-report questions), INFORM broad (3.9%, includes any solid tumour within 5 years), OpenSAFELY.
- Result: bottom-up / top-down = 0.96 (2013), 1.01 (2018), 1.04 (2021), 1.07 (2024).
- In 2000 the ratio is 0.79 (13.9M vs 17.5M), within the 30% threshold. The top-down estimate before 2013 extrapolates the fitted trend. The bottom-up trend is steeper (+3.1%/yr vs +1.8%/yr), driven by the Nordic L04A growth (4.5× over 2000–2024). The anchors span only 2013–2022, so they cannot test that slope.

**Sanity checks** (`output/sanity_checks.csv`)

| Check | Model | Reference |
|---|---|---|
| PLHIV 2000 | 27.87M | 27.9M |
| PLHIV 2024 | 40.79M | 40.8M |
| SOT procedures 2023, reported countries | 172,409 | 172,409 |
| SOT procedures 2023, gap-filled | 180,667 | — (adds imputed non-reporters, +5%) |
| US adults 2013 | 2.2% | Harpaz 2.7% |
| US adults 2021 | 2.6% | NHIS 6.6% |

On the US comparisons:
- Harpaz counts self-reported conditions, including some outside this definition.
- The NHIS 2021 figure uses a broad self-report item ("weakened immune system due to a condition or medication"), so it is not comparable.
- The model lies between France (1.4%, strict) and Germany (2.8%, broader). It is low against German and US claims, possibly because HIC steroid or L04A use outside the Nordics is under-estimated.

## 5. Sensitivity variants (columns in the output CSV)

| Column | Change |
|---|---|
| `var_all_plhiv` | All PLHIV instead of advanced HIV only |
| `add_diabetes` | NCD-RisC crude adult prevalence × adults; 2023–24 extrapolated |
| `add_severe_wasting` | UNICEF/WHO/WB JME severe wasting numbers (children < 5) by income group |
| `add_dialysis` | ISN GKHA 2023 dialysis per million × population, with assumed growth |
| `add_sickle_cell_functional_asplenia` | GBD 2021 sickle cell prevalence (2.5% in HIC) |
| `var_year_specific_classification` | Country central estimates re-aggregated by each year's World Bank group (OGHIST: calendar year Y uses FY(Y+1)) |

**Year-specific classification:**

| Year | HIC (latest groups) | HIC (year-specific) | LMIC (latest) | LMIC (year-specific) |
|---|---|---|---|---|
| 2000 | 13.9M | 10.3M | 41.4M | 45.1M |
| 2010 | 19.8M | 16.6M | 44.9M | 48.1M |
| 2024 | 29.0M | 28.9M | 40.1M | 40.2M |

- The HIC gap in 2000 comes from 39 economies that later graduated, including Russia, South Korea, Poland, Romania, Hungary, Czechia, Chile, Saudi Arabia, Uruguay and the Baltics.
- The year-specific HIC series rises faster (+181% vs +108%).
- Sub-groups shift much more: India was low income until FY2008.

## 6. Interpolation, extrapolation and imputation

Every country-year that is not directly reported is flagged in `output/flags_country_year.csv`. Main cases:
- HIV regional-residual imputation (including USA, CHN, IND, RUS, JPN, Western Europe).
- GODT gap-fills and back-casts.
- 35 territories without GLOBOCAN data (peer rates).
- Cancer for all years before 2024 (modelled back-cast).
- Nordic L04A 2000–2005 (back-extrapolated).
- HSCT outside 2006–2018.
- Diabetes 2023–24.
- Sickle cell after 2021.

## 7. Most influential assumptions

Ranked by Spearman r² against the 2024 total (`output/sensitivity_ranking.csv`):

1. **Non-Nordic HIC vs Nordic L04A use** (`drugs.hic_vs_nordic`, 0.8 [0.55–1.10]): r² = 0.55 for HIC. There is no multi-country HIC series for L04A point prevalence.
2. **Long-term oral steroid prevalence**: LMIC 0.45% [0.25–0.70%], r² = 0.36 for LMIC, assumed with no LMIC data; HIC 0.85%, r² = 0.13.
3. **LMIC immunosuppressant use relative to Nordic** (`drugs.lmic_vs_nordic.*`) and **LMIC asplenia prevalence**: r² 0.16 and 0.19 for LMIC. Both are assumptions.

Structurally, the shape of the LMIC curve is set by HIV:
- The treated-CD4 < 200 share and the "all untreated" convention decide the 2000–2010 level (26M of 41M).
- ART scale-up produces the decline after 2010.

## 8. Main biases

- HIC drug use is anchored on Sweden and Norway, which have high biologic access and register-quality data. Other HIC may be lower (scaled 0.8) or higher for steroids (US).
- LMIC drug use and asplenia rest on assumptions. They are the largest uncertainty in the LMIC total and are probably overstated in low-income countries, where steroid use is often short-course and not recorded.
- Untreated HIV is counted in full, whatever the CD4 count, as the definition requires. This dominates LMIC 2000–2010 and is the reason LMIC exceeds HIC.
- Cancer before 2024 and HSCT outside 2006–2018 are modelled, not observed.
- The intervals omit structural uncertainty; read the LMIC interval as a lower bound on the true uncertainty.

## 9. Manual download: IHME GBD (login required)

GBD 2023 country-year results require a free IHME account. They were not substituted silently: cancer trends use published GBD 2023 income-group totals (Lancet 2025, Table 1) instead.

To enable country-specific cancer trends and an autoimmune cross-check:
1. Log in at https://vizhub.healthdata.org/gbd-results/.
2. Select:
   - GBD Estimate: Cause of death or injury.
   - Measure: Incidence and Prevalence.
   - Metric: Number.
   - Cause: Total cancers, Non-melanoma skin cancer, Rheumatoid arthritis, Inflammatory bowel disease, Multiple sclerosis, Psoriasis.
   - Location: All countries and territories.
   - Age: All ages.
   - Sex: Both.
   - Year: 2000–2023.
3. Download the CSV(s) and place them, unzipped and unmodified, in `data/raw/manual/gbd/` (any `*.csv` name).
4. Re-run `build.py`. The 2000–2021 cancer trend then comes from GBD by country (flagged); the build writes `output/gbd_autoimmune_by_group.csv` and lists unmatched location names in `output/gbd_unmatched_locations.txt`.

The hook has been tested on synthetic data, not on a real GBD export.

## 10. Sources that failed or were inaccessible

The full log is in `sources.csv`: 448 rows, 146 not fully successful. The most important:
- **IHME GBD Results Tool**: login required (see §9). OWID GBD mirrors return 403 (not redistributable).
- **CDC HIV surveillance pages and Stacks PDFs**: HTTP 403 to scripts; the denial pages are kept in `data/raw/hiv_national/*_ACCESS_DENIED.html`. The US figure was taken from hiv.gov.
- **World Bank stable OGHIST/CLASS links**: stale (stop at FY23). The current dated file `WB_OGHIST_2026_10_08.xlsx` was used. The data catalog API returned 429.
- **GLOBOCAN 2022 country data**: no longer served by the API (2024 only).
- **Wilson 2019 appendix** (chemotherapy indications by country): paywalled.
- **SRTR**: functioning-graft counts not published after 2020; USRDS used for kidney.
- **WBMT**: no global HSCT activity after 2018.
- **Medstat.dk** (Denmark): closed; Sundhedsdatabanken is a JavaScript app with no static download.
- **Li & Kotton 2024 and other PMC/PubMed pages**: bot checks or cookie walls.
- **GODT "export all"**: HTTP 500; per-question POST exports were used instead.
