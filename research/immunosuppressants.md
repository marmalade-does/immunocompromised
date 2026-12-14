# Long-term systemic immunosuppressive drug use: findings

Scope: people on long-term oral glucocorticoids (GC, ≥3 months), conventional immunosuppressants, biologics and JAK inhibitors, mostly for autoimmune/inflammatory disease. Accessed 2026-12-11. Full source log: `sources_immunosuppressants.csv`. Raw files: `data/raw/immunosuppressants/`.

Each item is tagged **[M]** (measured: read on the page/PDF/data, quoted or tabulated) or **[D]** (derived by me from measured inputs; the arithmetic is shown). Nothing here comes from memory without a tag. Where I add context from memory, it is tagged **[recall, unverified]**.

---

## 1. Long-term oral glucocorticoid use, population prevalence

| Geography / years | Value | Definition | Source & location | Tag |
|---|---|---|---|---|
| UK (THIN), adults, 1989→2008 | **0.59% (0.52–0.67) → 0.79% (0.78–0.80)**; average 0.75% | ≥3 months oral GC | Fardet, Petersen, Nazareth, *Rheumatology* 2011;50:1982, abstract: "an average of 0.75% (95% CI 0.74, 0.75) … rose from 0.59% (0.52, 0.67) in 1989 to 0.79% (0.78, 0.80) in 2008". Same source: RA 13.6%, PMR/GCA 66.5% on long-term GC in 2008. https://pubmed.ncbi.nlm.nih.gov/21393338/ | M |
| UK (GPRD, England & Wales), adults, ~1988–97 | **0.9%** (any current use, point prevalence); 2.5% at age 70–79 | Current oral GC use at any point in time | van Staa et al., *QJM* 2000;93:105, abstract: "At any point in time, oral corticosteroids were being used by 0.9% of the total adult GPRD population." https://pubmed.ncbi.nlm.nih.gov/10700481/ | M |
| USA (NHANES 1999–2008), age ≥20 | **1.2% (1.1–1.4)**, ≈2.51 million people; mean duration 1,605.7 days | Self-reported current oral GC use (survey), mostly long-duration | Overman, Yeh, Deal, *Arthritis Care Res* 2013;65:294, abstract. https://pubmed.ncbi.nlm.nih.gov/22807233/ | M |
| France (EGB 1/97 sample), adults, 2007→2014 | **0.6–0.7%** with ≥6 reimbursements/yr ("0.7% in 2014"); any use 14.7% → 17.1% | ≥6 reimbursements/year | Bénard-Laribière et al., *BMJ Open* 2017;7:e015905, Results: "the percentage of individuals with ≥6 reimbursements per year remained stable and ranged between 0.6% and 0.7%". https://pmc.ncbi.nlm.nih.gov/articles/PMC5642779/ | M |
| France (PACA + Corsica, claims), age ≥15, 2009–11 | **1%** | ≥7.5 mg prednisone-eq/day for ≥90 consecutive days | Trijau et al., *RMD Open* 2016, abstract: "32 812 patients … yielding 1% prevalence". https://pmc.ncbi.nlm.nih.gov/articles/PMC4947732/ | M |
| Iceland (national Rx register), all ages, 2003–2020 | **0.5–0.7%** long-term; 3.8% annual any oral GC (3.3% in 2006, 4.3% in 2017); long-term = 12.2–18.1% of users | >90 DDD/yr (the methods use the ≥90 DDD wording) | Bjornsdottir et al., *SAGE Open Med* 2024, Results: "chronic users (>90 DDD/year) ranged from 12.2% to 18.1%, representing 0.5%–0.7% of the population". https://pmc.ncbi.nlm.nih.gov/articles/PMC10956150/ | M |
| Denmark, all ages, 1999–2015 | **~3%** annual any-use systemic GC (oral + injectable); not long-term | ≥1 redemption/yr | Laugesen et al., *BMJ Open* 2017 abstract; *Eur J Endocrinol* 2019 abstract ("annual prevalence was ≈ 3%"). The 2017 Discussion says: "Due to use of aggregated data, we were not able to investigate long-term use." https://pmc.ncbi.nlm.nih.gov/articles/PMC5729989/ ; https://pubmed.ncbi.nlm.nih.gov/31269470/ | M |
| England 2022 (INFORM, 25% NHS sample, age ≥12) | **0.03%** (4,130) | Strict: IMID + ≥20 mg for >10 days in last month, or 10 mg for >4 weeks in last 3 months, or >40 mg for >1 week | Evans et al., *Lancet Reg Health Eur* 2023, Table 2. This is a high-dose definition and is not comparable with the ≥3-month definitions. https://pmc.ncbi.nlm.nih.gov/articles/PMC10730312/ | M |
| South Korea (NHIS-NSC), adults, 2003→2012 | any OCS use **20.8% → 29.2%**; mid- and long-term (≥6 Rx/yr) use "increased steadily" | n/a | Research Square preprint, doi:10.21203/rs.3.rs-6706699/v1, abstract (via Europe PMC PPR1039328). The abstract gives no long-term % of population. | M |
| **Nordic any-use series** | see §2 table (H02AB users per 1000) | ≥1 dispensing/yr | Socialstyrelsen; FHI LMR | M |
| **Derived Nordic long-term proxy, 2024** | Sweden 42.6/1000 any use × 12.2–18.1% = **0.52–0.77%**; Norway 46.4/1000 × 12.2–18.1% = **0.57–0.84%** | Applies the Icelandic long-term share of users to Swedish/Norwegian any-use counts | Inputs: `immunosuppressants_sweden_atc_users.csv`, `immunosuppressants_norway_atc_users.csv`, Iceland paper above | D |

**Suggested HIC parameter (D):** long-term oral GC ≈ **0.75% of the total population** (range 0.5–1.2%). The low end is Iceland's ≥90 DDD figure. The high end is US NHANES, which covers adults only, so it overstates an all-ages rate. The trend is roughly flat to slowly rising: UK +34% 1989–2008, France ≥6 reimbursements stable, Iceland long-term stable. For years without measurements, track the Nordic any-use H02AB series, which was flat at ~42–46/1000 from 2010 to 2025.

## 2. Immunosuppressive drug use: prevalence and trends (measured national series)

Files: `research/immunosuppressants_sweden_atc_users.csv` (2006–2025), `research/immunosuppressants_norway_atc_users.csv` (2004–2025), `research/immunosuppressants_denmark_atc_users.csv` (2020–2025). Users = persons with ≥1 outpatient-pharmacy dispensing in the year.

**Caveat:** these counts exclude hospital-administered drugs (IV infliximab, rituximab [ATC L01], IV tocilizumab, natalizumab and others), so they understate biologic use. L04A includes transplant drugs (L04AD, mycophenolate L04AA06), MS drugs (L04AE and others), and myeloma IMiDs (L04AX02/04/06).

Selected values **[M]** (users; per 1000 in brackets):

| Series | 2006 | 2010 | 2015 | 2020 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| SE H02AB (systemic glucocorticoids, any use) | 383,210 (42.4) | 415,807 (44.5) | 454,214 (46.6) | 432,613 (41.9) | 449,199 (42.6) | 435,547 (41.1) |
| NO H02AB | 156,388 | 196,943 (40.5) | 230,859 (44.7) | 227,585 (42.4) | 257,661 (46.4) | 255,364 (45.7) |
| SE L04A (immunosuppressants) | 64,537 (7.1) | 84,813 (9.1) | 109,575 (11.2) | 138,958 (13.5) | 168,826 (16.0) | 176,812 (16.7) |
| NO L04A | 29,428 | 41,127 (8.5) | 61,187 (11.8) | 77,918 (14.5) | 96,732 (17.4) | 102,776 (18.4) |
| SE L04AB (TNF inhibitors) | 7,987 (0.9) | 14,480 (1.6) | 23,391 (2.4) | 37,829 (3.7) | 53,319 (5.1) | 57,378 (5.4) |
| NO L04AB | 5,535 | 9,649 (2.0) | 15,163 (2.9) | 23,505 (4.4) | 35,805 (6.5) | 39,321 (7.0) |
| SE L04AX03 (methotrexate) | 39,146 (4.3) | 50,663 (5.4) | 60,362 (6.2) | 68,106 (6.6) | 73,641 (7.0) | 74,137 (7.0) |
| NO L04AX03 | — | 23,377 (4.8) | 31,708 (6.1) | 38,706 (7.2) | 44,473 (8.0) | 45,640 (8.2) |
| SE L04AF (JAK inhibitors) | 0 | 0 | 3 | 3,200 | 6,960 | 8,058 |
| NO L04AF | 0 | 0 | 0 | 1,239 (0.23) | 3,432 (0.62) | 3,656 (0.65) |
| SE L04AC (IL inhibitors) | 166 | 312 | 1,860 | 7,939 | 15,365 | 18,400 |
| NO L04AD (calcineurin inhibitors, mostly transplant) | 4,164 | 4,799 | 5,979 | 6,685 | 6,987 | 7,123 |
| SE L04AD | 8,327 | 9,184 | 10,558 | 12,004 | 12,876 | 13,221 |

**Denmark [M]** (DST table MEDI1, persons): H02 154,832 in 2024 (153,750 in 2020); L (all antineoplastic + immunomodulating) 63,298 in 2024 (42,541 in 2020). The L count is implausibly low next to Norway's L04A alone (~97k). MEDI1 probably uses a narrower dispensing definition, so check its documentation before using it. Medstat.dk, which held ATC-level user counts, has been closed.

**Other national estimates:**
- **USA, commercially insured adults 18–64, 2018–19 [M]:** 2.8% (89,925/3,169,441) had "drug-induced immunosuppression". The definition is ≥30 days oral GC, ≥90 days of another oral/SC immunosuppressant, ≥2 IV non-steroid immunosuppressant doses, or ≥1 antineoplastic dose in 365 days. 67.7% received oral GC and 40.9% oral GC ≥30 days; methotrexate 24.5%; TNF inhibitors 22.7%; other biologics/JAK 13.7%; antineoplastic 18.0%. Wallace et al., *JAMA Netw Open* 2021;4:e214920, Results and Table 2. https://pmc.ncbi.nlm.nih.gov/articles/PMC8138687/
- **USA, MarketScan 2012–17 [M]:** immunosuppressive conditions in 6.2% of adults 18–64 (2.6% of children). 37% of these were "related to immunosuppressive medications without the presence of an immunosuppressive medical condition", which counts systemic steroids only beyond 14 days. Patel et al., *Emerg Infect Dis* 2020, Results. https://pmc.ncbi.nlm.nih.gov/articles/PMC7392442/
- **USA, NHIS self-report:** 6.6% (2021) and 7.4% (2022) **[M]**, Li & Kotton, *OFID* 2024 (PMC11295206). Harpaz 2016 gave 2.7% for 2013, but that figure was seen only in secondary news coverage; the primary source was not accessible, so it is unverified.
- **England 2022, age ≥12 [M]:** "Secondary immunodeficiency" (immunosuppressive therapy within ≤12 months) 89,885 = 0.70%. "Active treatment with non-corticosteroid immunosuppressive or immunomodulatory therapy" 11,365 = 0.09%. All immunocompromised groups combined: 3.9%. INFORM, Table 2. https://pmc.ncbi.nlm.nih.gov/articles/PMC10730312/
- **Biologic/JAK uptake outside the Nordics:** no country time series found. IQVIA publishes spending only, and its report is registration-gated. OpenPrescribing (England primary care) was blocked by a Cloudflare challenge.

**Suggested HIC parameter (D):** non-GC systemic immunosuppressant users (outpatient L04A) ≈ **0.63–0.71% of the population in 2006** (NO 6.3, SE 7.1 per 1000), rising to **1.6–1.7% in 2024** (Sweden/Norway). Hospital-only biologics and the overlap with GC users are not included. The L04A trend is near-linear, about +0.05 percentage points per year; back-extrapolating to 2000 gives about 0.4–0.5% (D, extrapolation).

## 3. Autoimmune/inflammatory disease prevalence and treatment access by income

Disease prevalence:

| Disease | Value | Source | Tag |
|---|---|---|---|
| RA | 17.6 m (15.8–20.3) worldwide in 2020; age-standardised 208.8/100k. High-income super-region 288.1/100k; Latin America & Caribbean 269.7; sub-Saharan Africa 96.3; N Africa & Middle East 116.8. 31.7 m forecast for 2050. | GBD 2021 RA Collaborators, *Lancet Rheumatol* 2023, abstract and Results. https://pmc.ncbi.nlm.nih.gov/articles/PMC10546867/ | M |
| IBD | 3.8 m in 2021; incidence rises with SDI | GBD 2021 IBD, *Gastroenterol Rep* 2025, abstract (PMC12448184) | M |
| MS | 2.8 m (35.9/100k) in 2020. Data quality rated moderate/high in 10% of low-income vs 70% of high-income countries. | Walton et al., Atlas of MS 3rd ed., *Mult Scler* 2020 (PMC7720355) | M |
| SLE | 3.41 m; 43.7/100k (15.87–108.92); "occurs more frequently in high-income countries" | Tian et al., *Ann Rheum Dis* 2023 (PMC9933169) | M |
| Psoriasis | 0.14% (East Asia) to 1.99% (Australasia); W Europe 1.92%; N America 1.50% | Parisi et al., *BMJ* 2020 (PMC7254147) | M |

Treatment share HIC vs LMIC (RA, specialist-clinic cohorts, so not population-representative):
- **QUEST-RA, 25 countries, 2005–08 [M]**, Sokka et al., *Ann Rheum Dis* 2009, Table 1. https://pmc.ncbi.nlm.nih.gov/articles/PMC2756954/
  - Prednisone now: 42% in high-GDP vs **60%** in low-GDP countries.
  - Biologics now: 25% vs **7.5%**.
  - Methotrexate now: 63% vs 62%.
  - Text: methotrexate 69–98%, prednisone 30–97%, biologics 1–54% across countries.
- **COVAD-2, 2026 [M]:** advanced (b/ts) therapy 29.6% overall; Europe 44.0%, N America/Oceania 33.9%, S America 31.1%, Asia 11.7%, Africa 5.3%. By HDI: low 2.7% vs very high 38.8%. "Regions with limited access relied more on glucocorticoids." Ziade et al., *Rheumatol Int* 2026, abstract. https://pubmed.ncbi.nlm.nih.gov/42126605/
- **Ethiopia (Addis Ababa tertiary clinic, n=206) [M]:** methotrexate 82.5%; prednisolone 67.5% (139/206), of whom 122 took it for 6 months. *Open Access Rheumatol* 2022 (PMC9581569).
- **Europe [M]:** 10 of 46 countries reimbursed no bDMARD, and a year of bDMARD cost more than GDP per capita in 26. Putrik et al., *Ann Rheum Dis* 2014, abstract.

**Implication (D):** in LMICs, the RA patients who are treated are *more* often on long-term GC (about 60–70%) and rarely on biologics (about 3–8%). Diagnosed and treated prevalence is lower, though, so the population share on immunosuppression is lower.

## 4. Long-term steroid/immunosuppressant use in LMICs (population level)

- **India, rural Kerala 2019 (n=1,734) [M]:** any GC in the past 6 months 1.8%; **oral GC >1 month 0.46%** (8/1,734); inappropriate use 0.63%. The authors put North Bihar GC misuse at about 8.0% of the population. That figure is their own derivation from a household-level study, so it is effectively D by them. *Indian J Endocrinol Metab* 2022, Table and Discussion. https://pmc.ncbi.nlm.nih.gov/articles/PMC9555379/
- **China (SW China primary care, 2018–21) [M]:** prescription-level data only. 73.18% of systemic GC prescriptions had inappropriate indications, 68.9% were for respiratory disease. No population prevalence. (PMC10749547)
- **Brazil, South Africa, Latin America:** no population-level long-term GC or immunosuppressant prevalence found within this search. PNAUM 2014 covers only respiratory medicines (title seen, not opened).
- **Suggested LMIC parameter (D, weak):** long-term GC about **0.3–0.6%** of the population, anchored on Kerala's 0.46%. Sources pull both ways: the QUEST-RA and COVAD findings of heavier GC reliance push it up, while lower diagnosis and smaller elderly shares push it down. Non-GC immunosuppressants (mostly methotrexate/azathioprine) would be a fraction of HIC levels. As an anchor, scale HIC L04A by the ratio of RA prevalence (SSA 96 vs HIC 288/100k ≈ 0.33) and by the biologic access ratio (≈0.1–0.3). That gives roughly **0.1–0.3%** in 2024. This is speculative and should be treated as a wide-uncertainty prior.

## 5. Overlap with cancer, transplant, HIV (deduplication)

- **Wallace 2021 (US) [M]:** among drug-immunosuppressed adults, 73.8% had a malignant-neoplasm diagnosis code and 7.9% organ transplant (Table 2). The cancer figure includes any coded diagnosis in 2018–19 and 18.0% received antineoplastics, so it overstates true overlap.
- **Patel 2020 (MarketScan) [M]:** of all immunosuppressed, 36% had "solid malignancies, organ transplant, or rheumatologic/inflammatory conditions treated with immunosuppressive medications" and 37% medication-only, with no immunosuppressive condition. The 3 groups were mutually exclusive.
- **INFORM England 2022 [M]:** groups were not mutually exclusive, "with most overlap occurring with solid organ transplant (20% of ESKD and 3% of secondary immunodeficiency patients)".
- **Nordic ATC proxies, 2024 [M→D]:**
  - Transplant: calcineurin inhibitors L04AD are 6,987/96,732 = **7.2%** of Norway's L04A users, and 12,876/168,826 = **7.6%** in Sweden.
  - Myeloma: NO 2024 lenalidomide 1,663 + thalidomide 20 + pomalidomide 251 = 1,934 = **2.0%** of L04A.
  - Remove both from L04A to avoid double-counting with the transplant and cancer modules. Mycophenolate (L04AA06: NO 6,308, SE 11,292) is mixed transplant/autoimmune.
- **HIV:** no direct estimate found. [recall, unverified] Overlap is probably negligible in HICs.
- **Suggested dedup factor (D):** subtract about 10% of L04A users (transplant + myeloma). For GC users, Fardet shows long-term GC is dominated by PMR/GCA, RA, COPD/asthma and IBD; Wallace's cancer overlap is a coding upper bound, so assume about 5–15% overlap with active cancer.

## Notes and limits
- Nordic counts are users with ≥1 dispensing, not long-term users. For L04A most users are chronic. For H02AB only about 12–18% are long-term (Iceland).
- The Norway 2004 H02AB value is lower (29/1000), possibly a start-of-register effect; I would start the series at 2005 or later.
- Sweden's L04AF series has fewer age-band records, but the values above sum the available bands; no cells were flagged as suppressed.
