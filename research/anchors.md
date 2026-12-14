# Anchors: direct prevalence, fungal-burden denominators, PID and asplenia

Compiled 2026-12-11. Source log: `research/sources_anchors.csv`. Raw files: `data/raw/anchors/`.

Conventions:
- **Read** = I saw the number on the page, PDF or XML. The quote and its location are given.
- **Derived** = my own arithmetic on numbers I read. The formula is shown.
- **Recalled** = from memory and not verified this session. Do not use these without checking them.
- Definitions differ a lot between sources: self-report vs claims vs EHR, look-back windows, whether solid cancer ≤5 years counts, and age ranges. That matters more than sampling error. Compare like with like.

---

## A. Direct population-prevalence anchors (all high-income)

### Summary table

| # | Geography | Year | Age | Prevalence (central) | Range / CI | Definition type | Measured / derived | Source |
|---|---|---|---|---|---|---|---|---|
| A1 | US | 2013 | adults 18+ | **2.7%** | 95% CI 2.4–2.9; sensitivity range 1.8–3.1% | Self-report, NHIS 2013 | Measured (survey) | Harpaz, Dahl, Dooling, JAMA 2016;316:2547 |
| A2 | US | 2021 | adults 18+ | **6.6%** | 95% CI 6.2–6.9 | Self-report, NHIS 2021 (different questions, 12-month window) | Measured (survey) | Martinson & Lapham, JAMA 2024;331:880 |
| A3 | US (commercially insured) | 2018–19 | 18–64 | **2.8%** drug-induced only | – | Pharmacy claims (Optum) | Measured (claims) | Wallace et al., JAMA Netw Open 2021 |
| A4 | US (commercially insured, HIRD) | 2022 | all ages in HIRD | **2.9%** | – | Claims, conditions plus treatments | Measured (claims) | Ketkar et al. (EPOCH-US), Adv Ther 2024 |
| A5 | England | 2022 | ≥12 | **3.9%** broad; **0.7%** stringent | – | EHR (GDPPR, HES), 25% random sample | Measured (EHR) | Evans et al. (INFORM), Lancet Reg Health Eur 2023 |
| A6 | England | 2023 | ≥12 | **4.0%** | – | Same as A5 | Measured (EHR) | Quint et al. (INFORM), J Infect 2025 |
| A7 | England (OpenSAFELY-TPP) | 2020–2024 | 18–110 | **~2.5%**, stable | 475k–509k people per wave | Primary-care codes only; steroids excluded | Measured (EHR) | Parker et al., EBioMedicine 2026 |
| A8 | Germany (SHI) | 2020 / 2021 / 2022 | ≥12 | **2.77%** (derived) / **2.81%** / **2.68%** | – | Claims, extrapolated to the SHI population | Measured (claims) | Häckl et al., DMW 2024; Weinmann-Menke et al., Infection 2025 |
| A9 | France (general scheme, SNDS) | 2018 | adults | **570,035 people, ≈1.4%** (derived) | – | Claims algorithms | Count measured; % derived | Wyplosz et al., Infect Dis Now 2021 |
| A10 | Israel (Maccabi) | 2019 | adults | **2%** crude | – | HMO registry | Measured (registry) | Shapiro Ben David et al., Vaccines 2022 |
| A11 | Israel (Clalit) | 2022 | ≥12 | 19,161 eligible severely IC, **≈0.4%** of members (derived) | – | Severe IC eligible for AZD7442 PrEP | Count measured; % derived | Hayek et al., Infect Dis Ther 2024 |
| A12 | Canada | 2022 | all ages | **1.8% F / 1.9% M** | Depends on the assumed hospitalisation rate | Modelled from DAD hospital discharges | Derived (model) | Finès, medRxiv 2025 (abstract) |
| A13 | UK | 2021 | ≥12 | ~400–500k "severely immunosuppressed" | – | JCVI third-dose cohort | Press estimate | Press only (see below) |
| A14 | Australia | 2021 | – | "up to 500,000" severely IC | – | ATAGI third-dose cohort | Press estimate | SBS News 8 Oct 2021 |
| A15 | Netherlands | 2021 | – | ~700,000 possible vaccine non-responders | – | Not an IC definition | Press estimate | DutchNews 18 Aug 2021 (van Dissel, RIVM) |
| A16 | Sweden | 2021 | 18+ | "minst 40 000" eligible for third dose | – | Severe IC, decided by a physician | Search snippet only (unverified) | Läkartidningen (not opened) |
| A17 | Norway | 2021 | all | ~120,000 in active cancer treatment; ~7,000 organ-transplanted (component counts only) | – | FHI assessment | Stated estimate | FHI, Svar på oppdrag 47 |
| – | Denmark | – | – | **No published population prevalence found.** A 2026 paper states that none exists. | – | – | – | Fonseca et al., Hum Vaccin Immunother 2026 |
| – | Japan | – | – | **Nothing found** (Europe PMC search of JMDC, MDV and NDB returned nothing relevant) | – | – | – | – |
| – | Any LMIC | – | – | **No direct population prevalence found** | – | – | – | – |

### A1. Harpaz, Dahl, Dooling. JAMA 2016;316(23):2547–2548 (doi:10.1001/jama.2016.16477; PMID 27792809)
- **Value:** 2.7% of US adults (95% CI 2.4–2.9). Sensitivity range: 1.8% (95% CI 1.6–2.0) to 3.1% (95% CI 2.9–3.3).
- **Year and age:** 2013 NHIS, adults (18+), non-institutionalised. Prevalence peaked at ages 50–59.
- **Definition:** Respondents were asked whether a doctor or health professional had ever told them their immune system was weakened. They counted as immunosuppressed only if they also reported "use of immunosuppressive medications or treatments or occurrence of immunosuppressive medical conditions (i.e., hematopoietic cancers or HIV)". Frequent colds or infections alone did not count. Neither did chronic disease or solid cancer without immunosuppressive treatment. The medication window was 6 months (per Martinson 2024).
- **Counts:** "Of 34,426 eligible adult respondents … 4.2 percent (n = 1,442)" had ever been told their immune system was weakened. "2.8 percent (n = 951) reported current immunosuppression and additional evidence of immunosuppression".
- **Sources:** The JAMA page itself failed (403/404), so the figures are read from two independent secondary reports of the paper:
  - EurekAlert press release, https://www.eurekalert.org/news-releases/846688
  - Healio, https://www.healio.com/news/infectious-disease/20161213/nearly-3-of-us-adult-population-immunosuppressed (gives the CI and the sensitivity range)
  - Wallace 2021 (JAMA Netw Open, read in full text) also cites "2.7% of US adults were immunosuppressed in 2013".
- **Status:** Measured (survey, self-report). Excludes children and institutionalised adults.

### A2. Martinson & Lapham. JAMA 2024;331(10):880–882 (doi:10.1001/jama.2023.28019; PMC10870224)
- **Value:** "6.6% (95% CI, 6.2%-6.9%)" of US adults (weighted) currently immunosuppressed, 2021 NHIS.
- **Breakdowns:**
  - Women 7.9% (7.4–8.4); men 5.2% (4.8–5.7).
  - By age: 18–29 3.3%; 30–39 4.5%; 40–49 6.6%; 50–59 8.7%; 60–69 9.5% (8.6–10.5); 70–79 8.9%; 80+ 6.6%.
- **Sample:** 29,164 unweighted eligible adults (18+).
- **Definition:** Five NHIS items. Two examples: "Do you currently have a health condition that a doctor or other health professional told you weakens the immune system?", and prescription medications or treatments "during the past 12 months". Immunosuppressed = reported "immunosuppressive health conditions, medication use, or treatments within the past 12 months", or haematologic cancer within the past 2 years.
- **Why 2021 is higher than 2013 (authors' discussion):**
  1. More use of immunosuppressive medications (example given: adalimumab Medicaid prescriptions rose sharply 2014–2021).
  2. More immunosuppressive conditions, or more awareness of immunosuppression during the COVID-19 pandemic.
  3. Different question wording and a different medication window (12 months in 2021 vs 6 months in 2013).
  4. Self-report with no specific causes recorded.
- **Author's own view:** In the UW News Q&A, Martinson says: "we can't answer this question definitively with the available data". She also lists possible COVID-linked autoimmunity.
- **Implication for this project:** Part of the 2.7% → 6.6% rise is a measurement artefact. Do not read it as a pure 2.4-fold real increase.
- **URLs:** https://jamanetwork.com/journals/jama/fullarticle/2815274 (read via WebFetch); https://www.washington.edu/news/2024/03/13/qa-melissa-martinson-immunosuppression/
- **Status:** Measured (survey, self-report).

### A3. Wallace et al. JAMA Netw Open 2021;4(5):e214920 (PMC8138687)
- **Value:** "Of the 3 169 441 continuously enrolled patients, 89 925 (2.8%) met the criteria for drug-induced immunosuppression during the period January 1, 2018, through December 31, 2019."
- **Population:** Optum Clinformatics, commercially insured, ages 18–64.
- **Definition:** Any of the following in a 365-day period:
  - ≥1 dose of an antineoplastic immunosuppressive drug
  - ≥30 days of oral glucocorticoids
  - 90 days of another oral or subcutaneous immunosuppressant
  - 2 IV doses of a non-corticosteroid immunosuppressant
- **Drug mix:** 67.7% received oral corticosteroids; 53.0% received prednisone.
- **Status:** Measured (claims). Drug-induced only, so HIV, PID and untreated haematological malignancy are excluded. File: `wallace_2021_JAMANO_IS_drug_use_PMC8138687.xml`.

### A4. Ketkar et al. (EPOCH-US). Adv Ther 2024 (doi:10.1007/s12325-023-02754-0)
- **Value:** "These updated results showed a 2.9% prevalence of immune compromise in the population". The abstract also says IC individuals were "~ 3% of the population" in 2022.
- **Population:** HIRD (Elevance) commercially insured, ≥12 months enrolment.
- **Status:** Measured (claims), abstract only.

### A5. INFORM 2022. Evans RA et al. Lancet Reg Health Eur 2023;35:100747 (PMC10730312)
- **File:** `evans_2023_INFORM_LancetRHE_PMC10730312.xml`
- **Study population:** a random 25% sample of England aged ≥12 registered on 1 Jan 2022, n = 11,990,730.
- **Headline:** "The prevalence of immunocompromised individuals was 3.9% when broadly-defined (n = 470,910) and 0.7% when stringently-defined (n = 83,185) (Table 2)". The paper scales these to England as "∼1.9 million" broad and "∼360,000" stringent (≥12 years).
- **Broad definition** (≥1 of the following, before 1 Jan 2022):
  - PID ≤5 years
  - Immunosuppressive therapy ≤12 months
  - High-dose or long-term moderate-dose steroids
  - ESKD ≤5 years
  - Solid organ transplant ≤5 years
  - HSCT ≤2 years
  - **Solid tumour ≤5 years**
  - Haematological malignancy ≤5 years
  - Advanced HIV (AIDS-defining codes only, because CD4 counts were unavailable)
- **Stringent definition:** aligned with UK pandemic (Green Book) guidance. It requires active treatment, a ≤2-year transplant window, and moderate-to-severe PID.
- **Table 2 counts in the 25% sample (multiply by 4 for England ≥12):**
  - Solid tumour ≤5 years: 309,395 (2.6%). This is the dominant driver of the broad figure.
    - With active treatment ≤6 months: 27,700
  - Secondary immunodeficiency: 89,885 (0.7%)
    - Active non-steroid IS therapy: 11,365
  - Haematological malignancy ≤5 years: 60,270 (0.5%)
  - ESKD: 23,315 (0.2%)
  - PID: 9,320 (0.08%)
    - Moderate-to-severe: 1,270
  - Solid organ transplant ≤5 years: 7,375
  - High-dose or long-term steroids: 4,130
  - HSCT ≤2 years: 1,435
  - Advanced HIV: 580
- **Caveats:**
  - Advanced HIV is undercounted because CD4 counts were unavailable.
  - Note that 3.9% vs 0.7% shows that the definition changes the number about 5-fold.
- **Status:** Measured (EHR).

### A6. INFORM 2023. Quint JK et al. J Infect 2025;106432 (doi:10.1016/j.jinf.2025.106432)
- **Value:** "Immunocompromised individuals represented 4.0% of 12,056,685 individuals studied". Same design as A5 (≥12, 25% sample of England), for 2023.
- **Status:** Measured (EHR), abstract via Europe PMC.

### A7. OpenSAFELY-TPP. Parker EPK et al. EBioMedicine 2026;106327 (PMC13324492). Trend evidence.
- **Counts per wave:** "We identified 481,990 immunocompromised individuals in wave 1, 479,485 in the alpha wave, 484,565 in the delta wave, 475,360 in the BA.1/BA.2 wave, and 508,545 in the JN.1 wave … This corresponds to an overall prevalence of immunocompromised individuals of ∼2.5%".
- **Time span:** wave 1 began Mar 2020; JN.1 began Dec 2023.
- **Definition:** adults 18–110 with any of:
  - Any history of SOT
  - Any history of haematological malignancy or BMT
  - Radio- or chemotherapy ≤6 months
  - Immunosuppressive medication ≤6 months
  - Any history of PID or acquired immunodeficiency
- **Caveats:** Primary-care codes only. Steroids are excluded. Hospital-supplied biologics and chemotherapy are under-captured, so this is a lower bound.
- **Trend reading:** roughly flat, ~2.5%, from 2020 to 2024, with a +5.5% rise in absolute count between wave 1 and JN.1.
- **Status:** Measured (EHR). File: `parker_2026_OpenSAFELY_immunocompromised_EBioMedicine_PMC13324492.xml`.
- **Also from the paper's introduction:** "In the UK, immunocompromised individuals make up approximately 4% of the population", citing INFORM.

### A8. Germany, statutory health insurance (SHI) claims (WIG2 database, ~2.7–4 million insurees, extrapolated)
- **2020:** Häckl et al. DMW 2024 (PMC10937099). "Die Risikogruppe umfasst ca. 1,82 Mio. GKV-Versicherte. Die Gruppe ohne Risiko umfasst etwa 64,05 Millionen". Exact count 1,823,978, age ≥12.
  - Derived: 1,823,978 / (1,823,978 + 64.05m) = **2.77%**.
  - The DMW definition is labelled "risk of inadequate immune response to COVID vaccination".
- **2021 and 2022:** Weinmann-Menke et al. Infection 2025;53:1887 (Table 1). "1,846,763 SHI-insurees (2.81% of the SHI population) in 2021, and 1,726,071 (2.68%) in 2022".
  - The Infection paper's subgroups are:

    | Subgroup | 2021 |
    |---|---|
    | Cancer under therapy | 1.2% |
    | Autoimmune disease under IS | 0.7% |
    | Hepatic fibrosis or cirrhosis | 0.5% |
    | Primary or secondary immunodeficiency | 0.4% |
    | Dialysis CKD | 0.2% |
    | Haematological malignancy under therapy | 0.2% |
    | Organ transplant | 0.1% |

  - Note that cirrhosis is included.
- **Comparability:** The two papers have the same lead group (Häckl, Dang, Jah) and likely use the same definition, but I have not confirmed this in Table S1.
- **Status:** Measured (claims), extrapolated.

### A9. France. Wyplosz B et al. Infect Dis Now 2021 (doi:10.1016/j.idnow.2021.07.006), abstract
- **Value:** On 1 Jan 2018, "570,035 were immunocompromised (of these, 191,527 were treated with immunosuppressive drugs or biotherapy, 152,255 with chemotherapy for cancer, and 100,604 for HIV)".
- **Population:** the General health insurance scheme, which covers 76% of the population.
- **Denominator:** The 4,045,021 at-risk patients were "10% of the studied adult population", so the studied adults number about 40.45m.
- **Derived:** 570,035 / 40.45m ≈ **1.4%** of adults.
- **Trend:** The at-risk total (mostly chronic disease) rose 11% from 2014 to 2018. The trend for the immunocompromised subset alone is not in the abstract.
- **Press figure:** "250 000–350 000 sévèrement immunodéprimés" appears in Ipsos material and a parliamentary question (search snippets only, method unknown). Not used.

### A10. Israel, Maccabi (about 2.4 million members). Shapiro Ben David et al. Vaccines 2022;10:1654 (PMC9612260)
- **Quotes:** "On 1 October 2019, 32,637 adult immune-compromised patients were identified by the registry." "The crude rate of immune compromise among adult MHS members was 2%."
- **Definition:**
  - IS therapy (including chemo or radiotherapy) in the past 6 months
  - HIV on cART
  - eGFR <30 or dialysis
  - SOT or HSCT
  - Asplenia
- **Table 1 counts:**
  - IS therapy: 22,851 (the text says 23,216)
  - Advanced CKD: 5,462
  - Asplenia: 2,354
  - Transplant: 1,824
  - HIV: 1,647
- **Internal inconsistencies in the paper:** Table 1's header gives the total as 32,367, not 32,637. The IS therapy and CKD counts also differ between Table 1 and Table 2.
- **Status:** Measured (registry). The adult denominator is not given.

### A11. Israel, Clalit (>4.7 million members, ~53% of the population). Hayek et al. Infect Dis Ther 2024 (PMC11128413)
- **Value:** "19,161 IC individuals eligible for AZD7442 PrEP between February 13 and November 24, 2022". Eligibility follows the Israeli MoH severe-IC criteria, age ≥12.
- **Derived:** 19,161 / 4.7m ≈ **0.41%** of all members. This is a severe-IC subset, comparable to INFORM's stringent definition, not to broad definitions.

### A12. Canada. Finès P. medRxiv 2025 (doi:10.1101/2025.02.05.25321738), abstract
- **Quote:** "For all ICs combined and conservatively assuming a hospitalization rate of 0.1, general population prevalence rates is estimated at 1.8% for females and 1.9% for males".
- **Method:** Uses 14 years of Discharge Abstract Database diagnoses.
- **Also stated:** "no estimates of prevalence rates of ICs exist in Canada".
- **Status:** Derived (model). The result is highly sensitive to the assumed hospitalisation rate.
- **Searched but not found:** Ontario/ICES and BC CEV counts (Bahremand 2023 full text failed).

### A13–A17. Vaccine-programme cohort sizes (severe IC; mostly press reports)
- **UK (A13):** JCVI advice of 1 Sep 2021 defines severe immunosuppression but gives **no cohort size** (read). The HuffPost UK press report says "around half-a-million immunocompromised people will be offered a third dose". A search-engine summary also reports "around 400-500,000 people across the UK". I could not open a government page that states that number.
  - Recalled, not verified: UK population ~67m, which makes ~0.75%.
- **UK Shielding/CEV (context, not IC):** ONS bulletin, 22–31 March 2021 (read). "2.2 million CEV people were on the Shielded Patient List" (Feb 2021). "3.7 million people have been identified as being clinically extremely vulnerable", including 1.5m added by the QCovid population risk assessment from 16 Feb 2021.
  - The CEV list covers much more than immunosuppression: cancer, respiratory disease, rare disease, pregnancy with heart disease, and others.
  - The NHS Digital SPL disease-group breakdown failed (403).
- **Australia (A14):** SBS News 8 Oct 2021: "Up to 500,000 people will be able to receive a booster shot" (read). The Department of Health pages failed (403 or timeout).
- **Netherlands (A15):** RIVM's van Dissel estimated "around 700,000 Dutch people may be 'non-responders'" (DutchNews, 18 Aug 2021). This is a vaccine-response concept, not an IC prevalence.
- **Sweden (A16):** Folkhälsomyndigheten estimated "minst 40 000 personer" aged 18+ for a third dose (Aug 2021). This comes from a search-result summary of Läkartidningen and SVT; I did not open the pages, so treat it as unverified.
- **Norway (A17):** FHI, Svar på oppdrag 47 (2021), read. "Det er omtrent 120 000 pasienter i aktiv kreftbehandling, inkludert de med maligne blodsykdommer" and "Det er omtrent 7.000 personer i Norge som er organtransplantert". There is no overall total. File: `norway_FHI_2021_oppdrag47_immunsupprimerte.pdf`.
- **Denmark:** Fonseca et al. 2026 (read): "No population prevalence data are available for immunocompromised status in Denmark". The Sundhedsstyrelsen third-dose plan returned HTTP 429.

### Trend evidence (A summary)

| Source | Years | Change | Caveat |
|---|---|---|---|
| US NHIS | 2013 → 2021 | 2.7% → 6.6% | Instrument changed (6- vs 12-month window, new questions) |
| Germany SHI | 2020 → 2021 → 2022 | 2.77% → 2.81% → 2.68% | Flat |
| England INFORM | 2022 → 2023 | 3.9% → 4.0% | Flat |
| England OpenSAFELY | 2020 → 2024 | ~2.5%, flat; count +5.5% (481,990 → 508,545) | Primary-care codes only |
| France SNDS | 2014 → 2018 | All pneumococcal at-risk adults +11% | Not IC-specific |
| US immunosuppressive drug use | 2014–2021 | Rising (Martinson cites a rise in adalimumab Medicaid prescriptions) | Supports a real increase in drug-induced IS. No population prevalence series found. |

**Bottom line for HIC calibration:** Record-based estimates using a broad definition cluster at **2.5–4%** of the whole population, or of those aged ≥12. Severe or stringent definitions give **0.4–0.8%**. US self-report reaches 6.6% for adults, using an inclusive 12-month self-report definition. No direct LMIC prevalence anchor was found. LMIC estimates must be built from components such as HIV, cancer and transplant; see section B for the at-risk counts that exist.

---

## B. Fungal-burden denominators

A research sub-agent gathered this section. I spot-checked these against the raw files and they matched:
- Denning Table 1 values: 426,500 ICU beds; 20,758,400 medical ICU admissions; 55,000 allogeneic HSCT; and the solid organ transplant exclusion.
- Kenya: 21,919 adults with CD4<200.
- India: 963,090 adults with CD4<200.

The raw files are `data/raw/anchors/fungal_*`.

### B1. Denning DW. Global incidence and mortality of severe fungal disease. Lancet Infect Dis 2024;24:e428–38
- **Access:** not open access, and the Lancet site returned 403. I read the copy hosted by the Fungal Infection Trust: https://fungalinfectiontrust.org/wp-content/uploads/2025/06/Denning-Global-incidence-and-mortality-fungal-diseases-Lancet-Infect-Dis-2024.pdf (saved as `fungal_Denning2024_LancetID_global_incidence.pdf`).
- **Method:** "Population at risk denominators were used to estimate annual incidence for 2019-21". These were built from more than 85 country and global burden papers.
- **Table 1 global denominators** (point estimate; range in thousands):

| Risk population | Value | Range | Basis | Measured / derived |
|---|---|---|---|---|
| COPD | 552,301,000 | 212,336–552,301k | Hammond 2020; Momtazmanesh 2023 | Derived |
| COPD hospital admissions/yr | 57,991,563 | 16,569–224,788k | "10·5% of prevalence" | Derived |
| ICU beds | 426,500 | – | "Conservative as includes only OECD countries plus China, India, Brazil, Argentina, South Africa, Colombia, and Ecuador" | Compiled |
| Medical ICU admissions/yr | 20,758,400 | – | "Assumes 80% of ICU beds are medical and median stay duration is 6 days" | Derived |
| Leukaemia | 474,419 | – | GLOBOCAN 2020 | Model |
| AML | 118,629 | 86–197k | 23.1% of leukaemia | Derived |
| Allogeneic HSCT/yr | 55,000 | – | "Uplifted from 38 425 in 2016" (Niederwieser 2022) | Registry, uplifted |
| Lung cancer | 2,206,771 | 2,207–2,260k | GLOBOCAN | Model |
| Pulmonary TB | 8,093,400 | 7,607–8,660k | WHO ("645 340 in people with HIV") | WHO estimate |
| Asthma (adults) | 199,710,000 | – | – | Derived |

- **Gaps in Denning's denominators:**
  - There is **no global HIV with CD4<200 denominator** and **no solid organ transplant denominator**. Quote: "figures do not specifically include recipients of solid organ transplant".
  - HIV-related disease was summed from country papers, e.g. PCP in 84 countries, 376,638 cases, uplifted to about 400,000.
  - There is no corticosteroid-user denominator and no HIC/LMIC split.

### B2. GAFFI country burden papers: at-risk counts (from each paper's Table 1 or text)

How the figures were obtained:
- HIV counts are UNAIDS/Spectrum estimates.
- CD4<200 counts are author-derived.
- Cancer counts are GLOBOCAN estimates.
- COPD admissions are prevalence × ~10%.
- Transplant counts are registry-measured.

World Bank income groups below are recalled, not read from a source.

| Country (WB) | Paper (data yr) | People with HIV | On ART | Adults CD4<200 | Other counts |
|---|---|---|---|---|---|
| Kenya (LMIC) | Mycology 2023 (2019–21) | 1.4M | 1,160,570 | 21,919 | PTB 86,447; COPD admissions 388,665; leukaemia 1,367; renal Tx 470, liver 12, allo-HSCT 0 |
| Uganda (LIC) | Ther Adv ID 2024 (2020) | 1.4M | 1.3M | ≈64,571 (39,500 + 25,000) | PTB 85,500; AML 1,372 |
| India (LMIC) | OFID 2022 | 2,349,000 | 1,479,870 | 963,090 (41% late-diagnosis share applied to all people with HIV; likely too high) | COPD admissions 6.14M; AML 25,224; renal Tx 2,234, liver 728, heart 125; ICU beds 94,961 |
| Vietnam (LMIC) | Mycoses 2023 (2020) | 213,724 | 155,973 | 5,387 new AIDS + 11,230 virological failure | COPD admissions 574,162; kidney Tx 553, liver 35 |
| Ethiopia (LIC) | J Fungi 2019 (2017) | 610,000 | 440,000 | ~184,500 | PTB 105,200; AML 3,000; critical-care beds 1,500 |
| Ghana (LMIC) | J Fungi 2019 (2017) | 310,000 | 125,667 | 48,269 | COPD admissions 16,143 |
| Cameroon (LMIC) | J Fungi 2018 (2016) | 613,731 | – | ~120,000 | – |
| Malawi (LIC) | J Fungi 2018 | 979,896 | – | – | – |
| Mozambique (LIC) | J Fungi 2018 (2016) | 1.8M | 802,659 | – | TB notifications 73,470 |
| Sierra Leone (LIC) | Ther Adv ID 2021 (2019) | 78,667 | 32,468 | 69.6% advanced HIV | AML 191; transplants 0 |
| Morocco (LMIC) | J Fungi 2022 (2020) | 22,000 | 16,500 | – | COPD admissions ~85,450; AML ~800 |
| Burkina Faso (LIC) | J Fungi 2018 (2016) | 95,000 | – | – | TB 5,918 |
| Colombia (UMIC) | J Fungi 2018 (2014–17) | 73,465 | 65,044 | 34% of 8,209 new diagnoses | Renal Tx 732, liver 211, allo-SCT 172; ICU beds ~2,310 |
| Malaysia (UMIC) | J Fungi 2018 (2012) | ~82,000 | – | ~35,000 with CD4<350 not on ART | – |
| Uruguay (HIC) | J Fungi 2018 (2016) | 12,000 | – | – | AML 126; allo-HSCT 30; SOT 134 |
| Oman (HIC) | J Fungi 2021 (2018) | 1,566 | 1,317 | – | AML 116; COPD admissions 13,510 |

**Use for LMIC validation:**
- Six LMIC/LIC papers give an adult CD4<200 count: Kenya, Uganda, India, Ghana, Cameroon and Ethiopia. Vietnam gives AIDS and treatment-failure counts instead.
- All of these derive from UNAIDS with differing methods, so they are **consistency checks, not independent measurements**.
- Registry transplant counts are the only truly measured at-risk counts. They exist for Kenya, India, Vietnam, Colombia and Uruguay.
- **Not retrieved:**
  - Not open access: Nigeria, Brazil, Mexico, Bangladesh, Tanzania, UK, France, Germany.
  - Download failed: South Africa, Netherlands, Zimbabwe.
  - Not attempted: Pakistan, Egypt, Peru, Indonesia, Philippines.

---

_Section C was compiled by a research sub-agent. I spot-checked these against the raw XML and they matched: GBD SCD births of 515,000 (2021); JMF totals of 258,392 followed and 114,189 with a specific PID; ESID n=30,628._

## C. Primary immunodeficiency and asplenia

Raw files: /home/lroberts/Work/immunocompromised/data/raw/anchors/ (pid_*, asplenia_*). "Derived" = my arithmetic; "recalled" = not read in a source this session.

### C1. PID / IEI diagnosed prevalence

| Parameter | Value | Range | Year | Geography | Source / location | Type |
|---|---|---|---|---|---|---|
| Registry-diagnosed PID prevalence, France (CEREDIH) | 4.4 /100,000 | - | registry 2005-2009 | France (HIC) | CEREDIH, Clin Immunol 2010 (PMID 20399414) abstract: "The registry comprises a total of 3,083 patients (mainly children), with an overall prevalence of 4.4 cases per 100,000 inhabitants. Predominantly B-cell immunodeficiencies are the most common diseases observed (43%)." | measured (registry; minimal) |
| ESID highest documented national prevalence | 5 /100,000 (France) | - | data to 2011 | Europe, 41 countries, 13,708 pts | Gathmann et al. Clin Exp Immunol 2012 (PMID 22288591) abstract: "The total documented prevalence of PID is highest in France, with five patients per 100,000 inhabitants." Also "The highest reported incidence of PID per 100,000 live births was 16·2 for the period 1999-2002 in France." | measured (minimal) |
| ESID registry size | 30,628 pts, 194 centres, 33 countries | - | March 2024 | Europe + neighbours | Kindle et al. J Hum Immun 2025 (PMC12674179), Results: "the ESID-R contained data for 30,628 IEI/PID patients from 194 participating centers in 33 European and other, mostly neighboring, countries." Alive at last news 20,680 (67.5%) (Table 1). Country prevalence per 100,000 is in Table S1 / Fig S2 (supplement, NOT obtained). Discussion: "an underestimation of the prevalence of IEI/PID ... of around 30% was demonstrated (20)" | measured |
| US diagnosed PID, telephone survey | ~1 in 1,200 (~83/100,000 derived) | paper reports 95% range 152,000-361,000 persons (per search snippet of full text; not read directly) | ~2005 survey, publ. 2007 | USA | Boyle & Buckley, J Clin Immunol 2007;27:497 (PMID 17577648) abstract: "These findings suggest a population prevalence of diagnosed PID in the United States at approximately 1 in 1,200 persons." Based on 23 members in 18 households with specific dx, of ~27,000 household members. | measured (survey, self-report; likely upper bound) |
| US diagnosed PIDD, claims | 50.5 /100,000 private; 41.1 public | 2001: 38.9 / 29.1 | 2001-2007 | USA | Kobrynski et al. J Clin Immunol 2014 (PMID 25257253) abstract: "prevalence of any PIDD diagnosis increased from 38.9 to 50.5 per 100,000 among privately insured and from 29.1 to 41.1 per 100,000 among publicly insured persons. B cell defects predominated." | measured (ICD-9 279.x incl. IgA/IgG subclass defic.) |
| JMF network patients followed | 258,392 global; US 79,638; W Europe 86,399; E Europe 54,743; Latin America 12,257; Middle East 9,823; Asia 5,178; Africa 2,936; Canada 5,440; Australia 1,978 | 2013 total 138,847; 2018 187,988 | 2021 | 9 regions | Quinn et al. Allergy Asthma Clin Immunol 2022 (PMC8896271), Table 1 | measured (physician-reported survey; not population-based) |
| JMF patients with specific PI defect identified | 114,189 global (US 33,396; Latin America 9,531; Africa 1,792; Asia 4,212) | 2013 77,193; 2018 94,024 | 2021 | 9 regions | same, Table 1 | measured |
| JMF HIC vs other split (followed) | HIC-type regions (US+Canada+W Europe+Australia) 173,455 (67%); other regions 84,937 (33%) | E Europe & Middle East mix HIC and LMIC | 2021 | - | derived from Table 1 | derived |
| Global registered PID patients (all registries) | 104,614 registered | + >=10,590 additional, "mainly from countries located in Asia and Africa" | 1981-June 2020 | global | Abolhassani et al. Expert Rev Clin Immunol 2020 (PMID 32720819) abstract | measured (systematic review) |
| Theoretical true PID frequency | "may affect up to 1% of the population" | - | - | global | Quinn 2022 abstract (claim, includes mild IEI e.g. IgA deficiency) | asserted, not measured |

Severity / treatment shares
- JMF 2021 (Quinn 2022, Table 2 / text): "Predominantly Antibody Deficiencies accounted for 56% of patients with a specific PI defect in the US, 37% internationally, and 42% globally." Combined immunodeficiencies affecting cellular and humoral immunity: 7,551 of ~134,000 categorised (Table 2; ~5.6% derived); CID with syndromic features 16,569 (12%).
- JMF IgG replacement: "A total of 32% of all patients with a PI defect receive immunoglobulin replacement therapy." Table 4: 36,170 on IgG globally in 2021 (US 9,984; international 26,186); 2013 17,225. By region (Table 5): W Europe 13,957, E Europe 3,402, Latin America 3,104, Middle East 2,021, Asia 730, Africa 541, Canada 1,251, Australia 1,180. HSCT cumulative 7,032 (Table 7). Derived: US IgG/identified = 9,984/33,396 = 30%; Africa 541/1,792 = 30%; global 36,170/114,189 = 31.7%.
- ESID 2025 (Kindle, Results): "About half of all patients suffer from primary antibody deficiencies (PAD; n = 15,123), followed ... by CID with syndromic features (n = 4,239), phagocytic disorders (n = 2,548), CID (n = 2,531), and ... PIRD (n = 2,171)". Derived: PAD 49%, CID 8.3%. IGRT share by category is in Table S3 (not obtained).
- CEREDIH 2010: B-cell (antibody) deficiencies 43%.
- Gathmann 2012: "The most frequently reported long-term medication is immunoglobulin replacement."

Interpretation note: registry minimal prevalence (~4-5/100,000 in best HIC registries) vs US claims (~40-50/100,000) vs US survey (~83/100,000) differ ~20-fold, driven mainly by mild antibody deficiencies (IgA, IgG subclass) and registry completeness. For "immunocompromised" purposes, a clinically significant PID estimate is probably nearer the registry/IgG-treated range (e.g., IgG-treated ~30% of diagnosed).

Not obtained: Mahlaoui et al. 2017 is actually J Allergy Clin Immunol 2017;140:1731-3 ("Prevalence of primary immunodeficiencies in France is underestimated", PMID 28732644), not JACI Pract; content not accessed. Gathmann 2014 (CVID), USIDNET counts, LASID 2024 (PMID 39436497), APSID, Iran/India registry counts were not obtained. ESID Table S1 country prevalences not obtained.

### C2. Asplenia - surgical

| Parameter | Value | Range | Year | Geography | Source / location | Type |
|---|---|---|---|---|---|---|
| Splenectomies, Denmark | 3,812 persons over 10 years (~381/yr) | - | 1996-2005 | Denmark | Thomsen et al. Ann Intern Med 2009 (PMID 19841456) abstract: "All 3812 persons in Denmark who underwent splenectomy from 1996 to 2005." | measured |
| Implied Danish incidence | ~7 /100,000/yr | - | 1996-2005 | Denmark | 381 / ~5.3-5.4M population (population recalled, not read) | derived |
| Splenectomies, USA | ~22,000/yr | - | ~2014 | USA | Kristinsson et al. Haematologica 2014 (haematologica.org/article/view/6942) abstract: "about 22,000 splenectomies are still conducted annually in the USA" | quoted claim (secondary) |
| Implied US incidence | ~7 /100,000/yr | - | - | USA | 22,000 / ~315M (population recalled) | derived |
| Post-splenectomy infection risk (Denmark) | HR 2.5 (2.2-2.8) for hospital-contact infection >365 days after splenectomy vs general population | 90-day aOR 18.1 | 1996-2005 | Denmark | Thomsen 2009 abstract | measured |
| Victorian Spleen Registry | 3,274 registrants (221 dead) at March 2014 | - | 2003-2014 | Victoria, Australia | Chong et al. Epidemiol Infect 2017 - from search snippet only, paper not opened | unverified |

Not found: a sourced "~1 million asplenic Americans" figure, or a population prevalence of asplenia. If needed, prevalent surgical asplenia could be derived as incidence (~7/100,000/yr) x mean survival post-splenectomy - an assumption, not a measurement.

### C3. Functional asplenia - sickle cell disease

| Parameter | Value | 95% UI | Year | Geography | Source / location | Type |
|---|---|---|---|---|---|---|
| People living with SCD | 5.46 million | 4.62-6.45 | 2000 | global | GBD 2021 SCD Collaborators, Lancet Haematol 2023;10:e585-99 (PMC10390339), Summary: "The number of people living with sickle cell disease globally increased by 41·4% (38·3–44·9), from 5·46 million (4·62–6·45) in 2000 to 7·74 million (6·51–9·2) in 2021." | modelled (GBD) |
| People living with SCD | 7.74 million | 6.51-9.2 | 2021 | global | same | modelled |
| SCD prevalence, sub-Saharan Africa | 5.68 million (+67.4% since 2000) | 4.78-6.62 | 2021 | SSA (almost all LMIC) | same, Results: "all-age prevalence in 2021 was 5·68 million cases (4·78–6·62), a 67·4% (62·9–71·5) increase since 2000" | modelled |
| Derived SSA 2000 | ~3.39 million | - | 2000 | SSA | 5.68 / 1.674 | derived |
| Outside SSA | ~2.06 million (2021) | - | 2021 | rest of world (India etc.) | 7.74 - 5.68 | derived |
| Births with SCD | 515,000 (+13.7% since 2000) | 425,000-614,000 | 2021 | global | same, Summary | modelled |
| Births with SCD, SSA | 405,000 (+27.2% since 2000) | 343,000-478,000 | 2021 | SSA | same, Results | modelled |
| US people with SCD | ~100,000 | - | 2010 estimates | USA (HIC) | CDC SCD Data & Statistics: "Two studies published in 2010 estimated that SCD affects approximately 100,000 people in the United States." Also "about 1 out of every 365 Black or African American births". | estimate (secondary) |

Country/super-region prevalence by year (incl. high-income super-region) is only in the GBD appendix pp 67-94 / GBD Results tool - not extracted. HIC SCD is small relative to global (US ~0.1M of 7.74M).

### C4. Guideline classification of asplenia / SCD

- CDC/ACIP General Best Practice Guidelines, Altered Immunocompetence (cdc.gov/vaccines/hcp/imz-best-practices/altered-immunocompetence.html): "Certain conditions like asplenia and chronic renal disease also can cause altered immunocompetence." "Persons with anatomic asplenia (e.g., surgical removal or congenital absence of the spleen) or functional asplenia (as occurs in persons with sickle cell disease) are at increased risk for infection by encapsulated bacteria". In Table 8-1, asplenia appears under the "Secondary" immunodeficiency heading. -> Classified as altered immunocompetence (secondary).
- UK Green Book Ch.7 (Jan 2020), separate heading "Asplenia (absent or dysfunctional spleen)", distinct from the "Immunosuppression" section: "In addition to surgical splenectomy, certain conditions, such as sickle cell disease and other haemoglobinopathies, are accompanied by functional hyposplenism. Around 30% of adults with coeliac disease have defective splenic function." Clinical risk table: "Asplenia or dysfunction of the spleen (including sickle cell)". -> Separate risk group, not labelled "immunosuppressed".
- IDSA 2013 (Rubin et al., Clin Infect Dis 2014;58:e44): Scope lists populations "...stem cell or solid organ transplant (SOT), sickle cell diseases, and surgical asplenia;" and the Results describe "sections on vaccines for specific immunocompromising conditions (primary immune deficiency, HIV infection, oncology, ..." which include asplenia. Section XXII "Recommendations for vaccination of patients with asplenia or sickle cell diseases" (Recs 113-118). -> Included within the immunocompromised-host guideline. (Full scope sentence >125 chars; only excerpt quoted.)

Bottom line: US (ACIP, IDSA) treat anatomic/functional asplenia incl. SCD as an immunocompromising condition; UK Green Book treats it as a separate clinical risk group. Recommend counting asplenia/SCD as a separable sub-category for sensitivity analysis.

### C-extra. A PID cross-check from INFORM (England 2022, read from the paper's Table 2)
- **Any PID ≤5 years:** 9,320 of 11,990,730 people aged ≥12, which is 0.078%, or about **78 per 100,000 (≈1 in 1,290)**. This is close to the Boyle & Buckley figure of about 1 in 1,200.
- **Moderate to severe PID** (CVID, SCID, DiGeorge, Wiskott-Aldrich): 1,270, which is **≈11 per 100,000**.
- These are coded diagnoses in an EHR. They are measured, not taken from a registry.
- **Asplenia in Israel (Maccabi 2019, section A10):** 2,354 people with asplenia among about 2.4 million members. I derive ≈98 per 100,000 members. That is a crude rate, and the Maccabi registry counts adults only.
