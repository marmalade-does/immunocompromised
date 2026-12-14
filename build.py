"""Estimate immunocompromised people by World Bank income group, 2000-2024.

One command reproduces every output from data/raw + params.yaml:
    uv run python -I build.py
(fetch.py downloads the API-based raw files; literature files are in data/raw/<topic>/.)
"""
from __future__ import annotations

import json
import pathlib
import warnings

import numpy as np
import pandas as pd
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
YEARS = np.arange(2000, 2025)
GROUPS = ["H", "UM", "LM", "L"]
GROUP_NAMES = {"H": "High income", "UM": "Upper middle income", "LM": "Lower middle income", "L": "Low income"}
LMIC = ["UM", "LM", "L"]
N_DRAWS = 4000
RNG = np.random.default_rng(20261211)
warnings.simplefilter("ignore", category=FutureWarning)

PARAMS = yaml.safe_load((ROOT / "params.yaml").read_text())


def P(name):
    """Return the parameter dict (value, low, high, ...) for a dotted name."""
    node = PARAMS
    for k in name.split("."):
        node = node[k]
    return node


def draw(name, n=N_DRAWS):
    """Monte Carlo draws: triangular(low, central, high) unless dist given."""
    p = P(name)
    c, lo, hi = float(p["value"]), float(p.get("low", p["value"])), float(p.get("high", p["value"]))
    if hi == lo:
        return np.full(n, c)
    if p.get("dist") == "loguniform":
        return np.exp(RNG.uniform(np.log(lo), np.log(hi), n))
    if p.get("dist") == "uniform":
        return RNG.uniform(lo, hi, n)
    return RNG.triangular(lo, c, hi, n)


def scen(name, which):
    p = P(name)
    return float({"central": p["value"], "low": p.get("low", p["value"]),
                  "high": p.get("high", p["value"])}[which])


# --------------------------------------------------------------------------- population & income


def wdi(ind):
    rows = json.loads((RAW / "worldbank" / f"wdi_{ind}.json").read_text())[1]
    df = pd.DataFrame([{"iso3": r["countryiso3code"], "year": int(r["date"]), "v": r["value"]}
                       for r in rows if r["countryiso3code"]])
    return df.pivot(index="iso3", columns="year", values="v")


def load_countries():
    c = json.loads((RAW / "worldbank" / "countries.json").read_text())[1]
    m = {"High income": "H", "Upper middle income": "UM", "Lower middle income": "LM", "Low income": "L"}
    df = pd.DataFrame([{"iso3": r["id"], "name": r["name"], "region": r["region"]["value"].strip(),
                        "group": m.get(r["incomeLevel"]["value"])} for r in c
                       if r["region"]["value"] != "Aggregates"]).set_index("iso3")
    # Venezuela is unclassified since FY2022; use its last classification (UM, OGHIST/DataHub).
    hist = load_income_history()
    for iso in df.index[df.group.isna()]:
        last = hist.loc[iso].dropna() if iso in hist.index else pd.Series(dtype=object)
        df.loc[iso, "group"] = last.iloc[-1] if len(last) else None
        df.loc[iso, "group_note"] = "unclassified in latest list; last available classification used"
    return df


def load_income_history():
    """Year-specific group: calendar year Y uses the classification published July Y (FY Y+1).
    Source: World Bank OGHIST_2026_10_08.xlsx (dated file; the stable OGHIST link stops at FY23).
    Verified identical to the DataHub mirror for all 5,638 overlapping country-years."""
    t = pd.read_excel(RAW / "transplant" / "WB_OGHIST_2026_10_08.xlsx", "Country Analytical History", header=None)
    hdr = t.iloc[4]
    fy = [c for c in t.columns if isinstance(hdr[c], str) and hdr[c].startswith("FY")]
    d = t.iloc[11:].dropna(subset=[0]).set_index(0)[fy]
    d.columns = [(2000 if int(hdr[c][2:]) < 50 else 1900) + int(hdr[c][2:]) - 1 for c in fy]  # FY -> calendar year
    d = d.replace({"LM*": "LM", "..": np.nan})
    return d.where(d.isin(GROUPS))


AGE_BANDS = ["0004", "0509", "1014", "1519", "2024", "2529", "3034", "3539", "4044", "4549",
             "5054", "5559", "6064", "6569", "7074", "7579", "80UP"]


def load_population(countries):
    tot = wdi("SP.POP.TOTL")
    ages = {a: wdi(f"SP.POP.{a}.MA").add(wdi(f"SP.POP.{a}.FE"), fill_value=0) for a in AGE_BANDS}
    adult20 = sum(ages[a] for a in AGE_BANDS[4:])
    pop = {
        "total": tot,
        "adult18": adult20 + 0.4 * ages["1519"],  # ages 18-19 = 2/5 of 15-19 band
        "age65": sum(ages[a] for a in AGE_BANDS[13:]),
        "under5": ages["0004"],
        "age20_79": sum(ages[a] for a in AGE_BANDS[4:16]),
        "age45_64": sum(ages[a] for a in AGE_BANDS[9:13]),
        "age15_49": sum(ages[a] for a in AGE_BANDS[3:10]),
        "adult18_m": sum(wdi(f"SP.POP.{a}.MA") for a in AGE_BANDS[4:]) + 0.4 * wdi("SP.POP.1519.MA"),
        "adult18_f": sum(wdi(f"SP.POP.{a}.FE") for a in AGE_BANDS[4:]) + 0.4 * wdi("SP.POP.1519.FE"),
    }
    # Territories without age breakdown: scale total by income-group mean age shares later.
    return {k: v.reindex(index=countries.index, columns=YEARS) for k, v in pop.items()}


# --------------------------------------------------------------------------- generic helpers


def interp_flags(df: pd.DataFrame, max_extrap: int = 3):
    """Linear interpolation inside each row, flat extrapolation up to max_extrap years.

    Returns (filled, flag) where flag is '' (observed), 'interp', 'extrap' or NaN-left.
    """
    df = df.reindex(columns=YEARS).astype(float)
    flag = pd.DataFrame("", index=df.index, columns=YEARS)
    filled = df.interpolate(axis=1, limit_area="inside")
    flag[(df.isna()) & filled.notna()] = "interp"
    ext = filled.ffill(axis=1, limit=max_extrap).bfill(axis=1, limit=max_extrap)
    flag[filled.isna() & ext.notna()] = "extrap"
    flag[ext.isna()] = "missing"
    return ext, flag


# --------------------------------------------------------------------------- HIV
# UNAIDS region of each economy: World Bank region with documented exceptions
# (UNAIDS regional definitions; mapping validated by non-negative residuals, see METHODS.md).
EECA = set("ALB ARM AZE BLR BIH GEO KAZ KGZ MDA MNE MKD RUS SRB TJK TKM UKR UZB XKX".split())
CARIB = set("ATG BHS BRB CUB DMA DOM GRD HTI JAM KNA LCA VCT TTO ABW CUW CYM MAF SXM TCA VGB VIR PRI GUY SUR".split())
ESA = set("AGO BWA COM ERI ETH KEN LSO MDG MWI MUS MOZ NAM RWA SYC ZAF SSD SWZ UGA TZA ZMB ZWE".split())
MENA_EXTRA = {"DJI", "SOM", "SDN"}
ASIAPAC_EXTRA = {"IRN", "AFG", "PAK"}  # UNAIDS counts Iran in Asia-Pacific (residual check)
WCENA_EXTRA = {"ISR", "MLT", "TUR", "CYP"}


def unaids_region(iso, wb_region):
    if iso in ASIAPAC_EXTRA:
        return "Asia and the Pacific"
    if iso in EECA:
        return "Eastern Europe and Central Asia"
    if iso in WCENA_EXTRA or wb_region in ("North America", "Europe & Central Asia"):
        return "Western & Central Europe and North America"
    if iso in MENA_EXTRA or wb_region == "Middle East, North Africa, Afghanistan & Pakistan" and iso not in ("AFG", "PAK"):
        return "Middle East and North Africa"
    if wb_region.startswith("Middle East"):
        return "Asia and the Pacific"  # AFG, PAK are in the UNAIDS Asia-Pacific region
    if wb_region in ("East Asia & Pacific", "South Asia"):
        return "Asia and the Pacific"
    if iso in CARIB:
        return "Caribbean"
    if wb_region == "Latin America & Caribbean":
        return "Latin America"
    if iso in ESA:
        return "East and Southern Africa"
    return "West and Central Africa"


def load_unaids():
    """Extract the needed rows of the UNAIDS 2025 bulk estimates (cached in data/interim)."""
    cache = ROOT / "data" / "interim" / "unaids2025_subset.csv.gz"
    if not cache.exists():
        import zipfile
        keep = {"People living with HIV", "People receiving antiretroviral therapy",
                "Coverage of people living with HIV receiving ART",
                "Percent of people on ART who achieve viral suppression"}
        z = zipfile.ZipFile(RAW / "hiv_sens" / "UNAIDS_AIDSinfo_Estimates_2025_en.zip")
        parts = []
        with z.open(z.namelist()[0]) as f:
            for ch in pd.read_csv(f, chunksize=500_000, low_memory=False,
                                  usecols=["Indicator", "Unit", "Subgroup", "Area", "Area ID",
                                           "Area Level", "Time Period", "Data value"]):
                parts.append(ch[ch.Indicator.isin(keep) & ch["Area Level"].isin([1, 2])
                                & ch.Subgroup.str.startswith("All ages", na=False)])
        cache.parent.mkdir(exist_ok=True)
        pd.concat(parts).to_csv(cache, index=False)
    return pd.read_csv(cache)


def gho(ind):
    d = pd.DataFrame(json.loads((RAW / "who_gho" / f"{ind}.json").read_text())["value"])
    d = d[d.SpatialDimType == "COUNTRY"]
    return d.pivot(index="SpatialDim", columns="TimeDim", values="NumericValue").reindex(columns=YEARS)


def anchor_prevalence(pop):
    """Per-year prevalence (of total population) for countries with national HIV anchors."""
    out = {}
    tot, a1549 = pop["total"], pop["age15_49"]
    for iso, a in P("hiv.national_anchors").items():
        pts = {int(y): v / tot.loc[iso, int(y)] for y, v in a["points"].items()}
        if "adult_prev_trend" in a:
            ref_y, ref_v = next(iter(a["points"].items()))
            tr = a["adult_prev_trend"]
            for y, ap in tr.items():
                cnt = ref_v * ap / tr[ref_y] * a1549.loc[iso, int(y)] / a1549.loc[iso, int(ref_y)]
                pts[int(y)] = cnt / tot.loc[iso, int(y)]
        s = pd.Series(pts).sort_index()
        lp = np.interp(YEARS, s.index, np.log(s.values))  # flat outside anchor years
        out[iso] = pd.Series(np.exp(lp), index=YEARS)
    return out


def hiv_component(pop, countries):
    u = load_unaids()

    def piv(ind, sub, level=2):
        x = u[(u.Indicator == ind) & (u.Subgroup == sub) & (u["Area Level"] == level)]
        key = "Area ID" if level == 2 else "Area"
        return x.pivot_table(index=key, columns="Time Period", values="Data value").reindex(columns=YEARS)

    pl = piv("People living with HIV", "All ages estimate").reindex(countries.index)
    art = piv("People receiving antiretroviral therapy", "All ages").reindex(countries.index)
    flag = pd.DataFrame("", index=pl.index, columns=YEARS)
    # 1) fill country-years missing in UNAIDS 2025 from WHO GHO (UNAIDS 2026 release)
    g_pl = gho("HIV_0000000001").reindex(pl.index)
    g_cov = gho("HIV_ARTCOVERAGE").reindex(pl.index) / 100
    m = pl.isna() & g_pl.notna()
    flag[m] = "WHO-GHO"
    pl = pl.where(~m, g_pl)
    art = art.where(~(art.isna() & g_pl.notna() & g_cov.notna()), g_pl * g_cov)
    # 2) interpolate within series (flat extrapolation <= 3 years)
    pl_f, fl = interp_flags(pl)
    flag = flag.where(fl == "", fl.where(flag == "", flag + "+" + fl))
    cov = (art / pl).clip(upper=1.0)
    cov_f, _ = interp_flags(cov)
    # 3) regional residual allocation (keeps UNAIDS regional totals exactly)
    reg_pl = piv("People living with HIV", "All ages estimate", 1)
    reg_art = piv("People receiving antiretroviral therapy", "All ages", 1)
    reg_of = pd.Series({i: unaids_region(i, countries.loc[i, "region"]) for i in countries.index})
    tot = pop["total"].reindex(pl.index)
    anchor_prev = anchor_prevalence(pop)
    # nearest observed prevalence for partial series
    obs_prev = (pl / tot).ffill(axis=1).bfill(axis=1)
    resid_log = []
    for reg in reg_pl.index.drop("All countries"):
        members = reg_of.index[reg_of == reg]
        for y in YEARS:
            known = pl_f.loc[members, y].dropna()
            miss = [c for c in members if pd.isna(pl_f.loc[c, y]) and pd.notna(tot.loc[c, y])]
            R = reg_pl.loc[reg, y] - known.sum()
            known_art = (pl_f.loc[known.index, y] * cov_f.loc[known.index, y]).sum()
            R_art = reg_art.loc[reg, y] - known_art if reg in reg_art.index else np.nan
            resid_log.append({"region": reg, "year": y, "residual_plhiv": R, "residual_art": R_art,
                              "n_missing": len(miss)})
            if not miss:
                continue
            if R < 0:
                print(f"WARNING negative PLHIV residual {reg} {y}: {R:.0f}")
                R = 0.0
            med = (known / tot.loc[known.index, y]).median() if len(known) else 0.001
            w = pd.Series({c: ((anchor_prev[c][y] if c in anchor_prev else None) or (obs_prev.loc[c, y] if pd.notna(obs_prev.loc[c, y]) else med))
                           * tot.loc[c, y] for c in miss})
            pl_f.loc[miss, y] = R * w / w.sum()
            c_res = np.clip(R_art / R, 0, 1) if R > 0 and pd.notna(R_art) else np.nan
            if y < 2010:
                # UNAIDS regional ART counts before 2010 omit countries without published estimates
                # (WCENA coverage jumps 27% -> 58% in 2009 -> 2010); use reporting countries' coverage.
                kc = cov_f.loc[known.index, y]
                ok = kc.notna()
                c_res = float((kc[ok] * known[ok]).sum() / known[ok].sum()) if ok.any() else c_res
            cov_f.loc[miss, y] = cov_f.loc[miss, y].fillna(c_res)
            for c in miss:
                flag.loc[c, y] = ("imputed:regional-residual" + ("(anchor-weighted)" if c in anchor_prev else "")
                                  + ("; ART coverage = reporting countries in region (pre-2010)" if y < 2010 else ""))
    cov_f = cov_f.fillna(0.0)
    hiv = {"plhiv": pl_f.fillna(0.0), "on_art": pl_f.fillna(0.0) * cov_f, "flag": flag,
           "residuals": pd.DataFrame(resid_log)}
    # global PLHIV bounds -> relative uncertainty factors
    glob = {s: piv("People living with HIV", f"All ages {s}", 1).loc["All countries"]
            for s in ("estimate", "lower estimate", "upper estimate")}
    hiv["rel_low"] = glob["lower estimate"] / glob["estimate"]
    hiv["rel_high"] = glob["upper estimate"] / glob["estimate"]
    hiv["global_plhiv_unaids"] = glob["estimate"]
    return hiv


# --------------------------------------------------------------------------- optional GBD (manual download)
GBD_DIR = RAW / "manual" / "gbd"
GBD_EXTRA_NAMES = {"United States of America": "USA", "Russian Federation": "RUS", "Republic of Korea": "KOR",
                   "Iran (Islamic Republic of)": "IRN", "Viet Nam": "VNM", "Türkiye": "TUR", "Turkey": "TUR",
                   "Egypt": "EGY", "Democratic Republic of the Congo": "COD", "Congo": "COG",
                   "United Republic of Tanzania": "TZA", "Bolivia (Plurinational State of)": "BOL",
                   "Venezuela (Bolivarian Republic of)": "VEN", "Lao People's Democratic Republic": "LAO",
                   "Republic of Moldova": "MDA", "Syrian Arab Republic": "SYR", "Yemen": "YEM",
                   "Côte d'Ivoire": "CIV", "Czechia": "CZE", "Slovakia": "SVK", "Kyrgyzstan": "KGZ",
                   "Micronesia (Federated States of)": "FSM", "Gambia": "GMB", "Bahamas": "BHS",
                   "Democratic People's Republic of Korea": "PRK", "North Macedonia": "MKD", "Palestine": "PSE",
                   "Taiwan (Province of China)": None, "Saint Lucia": "LCA", "Saint Kitts and Nevis": "KNA",
                   "Saint Vincent and the Grenadines": "VCT", "Cabo Verde": "CPV", "Somalia": "SOM",
                   "Libya": "LBY", "Puerto Rico": "PRI", "United States Virgin Islands": "VIR",
                   "Northern Mariana Islands": "MNP", "Guam": "GUM", "American Samoa": "ASM",
                   "Hong Kong Special Administrative Region of China": "HKG",
                   "Macao Special Administrative Region of China": "MAC"}


def load_gbd(countries):
    """Read every CSV in data/raw/manual/gbd/ (GBD Results Tool export format). Returns None if absent."""
    files = sorted(GBD_DIR.glob("*.csv")) + sorted(GBD_DIR.glob("*.zip"))
    if not files:
        return None
    parts = [pd.read_csv(f) for f in files]
    g = pd.concat(parts, ignore_index=True)
    names = {n: i for i, n in countries["name"].items()}
    names.update(GODT_NAMES)
    names.update(GBD_EXTRA_NAMES)
    g["iso3"] = g.location_name.map(names)
    unmatched = sorted(g.loc[g.iso3.isna(), "location_name"].unique())
    (OUT / "gbd_unmatched_locations.txt").write_text("\n".join(map(str, unmatched)))
    return g[g.iso3.isin(countries.index)]


def gbd_cancer_trend(gbd):
    """Country-year ratio inc(t)/inc(2021) of GBD total cancers minus NMSC (incidence, number, both sexes, all ages)."""
    if gbd is None:
        return None
    x = gbd[(gbd.measure_name == "Incidence") & (gbd.metric_name == "Number")
            & (gbd.sex_name.isin(["Both"])) & (gbd.age_name.isin(["All ages", "All Ages"]))]
    tot = x[x.cause_name == "Total cancers"].pivot_table(index="iso3", columns="year", values="val")
    nm = x[x.cause_name == "Non-melanoma skin cancer"].pivot_table(index="iso3", columns="year", values="val")
    if tot.empty:
        return None
    inc = tot.sub(nm.reindex_like(tot).fillna(0))
    return inc.div(inc[2021], axis=0)


def gbd_autoimmune_check(gbd, countries, pop):
    if gbd is None:
        return None
    causes = ["Rheumatoid arthritis", "Inflammatory bowel disease", "Multiple sclerosis", "Psoriasis"]
    x = gbd[(gbd.measure_name == "Prevalence") & (gbd.metric_name == "Number") & gbd.cause_name.isin(causes)
            & (gbd.sex_name == "Both") & gbd.age_name.isin(["All ages", "All Ages"])]
    if x.empty:
        return None
    rows = []
    for (c, y), d in x.groupby(["cause_name", "year"]):
        s = d.set_index("iso3").val
        for g in GROUPS:
            mem = s.index.intersection(countries.index[countries.group == g])
            if y in pop["total"].columns and len(mem):
                rows.append({"cause": c, "year": y, "group": g, "prevalent": s.loc[mem].sum(),
                             "per_100k": 1e5 * s.loc[mem].sum() / pop["total"].loc[mem, y].sum()})
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "gbd_autoimmune_by_group.csv", index=False)
    return out


# --------------------------------------------------------------------------- cancer
GCO_GROUP = {987: "H", 988: "UM", 989: "LM", 990: "L"}


def gco_country(type_, code, prev_time=None):
    d = json.loads((RAW / "cancer" / f"gco2024_type{type_}_sex0_allcountries_cancer{code}.json").read_text())["dataset"]
    if prev_time is not None:
        d = [r for r in d if r.get("prev_time") == prev_time]
    meta = json.loads((RAW / "cancer" / "gco2024_meta_populations.json").read_text())
    iso = {m["country_code"]: m["country_iso3"] for m in meta if m.get("country_iso3")}
    return pd.Series({iso[r["country_code"]]: r["total"] for r in d if r["country_code"] in iso})


def age_rates_2024():
    """GLOBOCAN 2024 age-specific incidence (all cancers excl. NMSC) per income group.
    Bands 0..14 = 0-4..70-74 from the API; 75+ = all-ages total minus the sum of bands."""
    rates = {}
    allages = json.loads((RAW / "cancer_age" / "gco2024_inc_cancer40_incomegroups_age0-17.json").read_text())["dataset"]
    cases = {r["country_code"]: 0 for r in allages}
    pops = dict(cases)
    for a in range(15):
        for r in json.loads((RAW / "cancer_age" / f"gco2024_inc_cancer40_incomegroups_age{a}.json").read_text())["dataset"]:
            rates.setdefault(GCO_GROUP.get(r["country_code"]), {})[a] = r["total"] / r["total_pop"]
            cases[r["country_code"]] += r["total"]
            pops[r["country_code"]] += r["total_pop"]
    for r in allages:
        g = GCO_GROUP.get(r["country_code"])
        if g:
            rates[g][15] = (r["total"] - cases[r["country_code"]]) / (r["total_pop"] - pops[r["country_code"]])
    return {g: rates[g] for g in GROUPS}


def demographic_factor(countries, ages_by_band):
    """Expected cases from 2024 age-specific rates of the country's (latest) income group."""
    rates = age_rates_2024()
    exp = {}
    for iso in countries.index:
        g = countries.loc[iso, "group"]
        r = rates[g]
        tot = 0
        for i, band in enumerate(AGE_BANDS):
            tot = tot + ages_by_band[band].reindex([iso]).iloc[0] * r[min(i, 15)]
        exp[iso] = tot
    e = pd.DataFrame(exp).T.reindex(columns=YEARS)
    return e.div(e[2024], axis=0)


def cancer_component(pop, countries):
    ages = {a: wdi(f"SP.POP.{a}.MA").add(wdi(f"SP.POP.{a}.FE"), fill_value=0) for a in AGE_BANDS}
    D = demographic_factor(countries, ages)
    inc = gco_country(0, 40).reindex(countries.index)
    heme_codes = [33, 34, 35, 36]
    heme_inc = sum(gco_country(0, c).reindex(countries.index).fillna(0) for c in heme_codes)
    heme_p5 = sum(gco_country(2, c, 5).reindex(countries.index).fillna(0) for c in heme_codes)
    heme_p3 = sum(gco_country(2, c, 3).reindex(countries.index).fillna(0) for c in heme_codes)
    flag = pd.Series("", index=countries.index)
    # economies not covered by GLOBOCAN: impute crude rates from same income group & region (median)
    tot24 = pop["total"][2024]
    for s_name, s in (("inc", inc),):
        rate = s / tot24
        missing = rate.index[rate.isna() & tot24.notna()]
        for iso in missing:
            peers = countries.index[(countries.group == countries.loc[iso, "group"])
                                    & (countries.region == countries.loc[iso, "region"])]
            med = rate.reindex(peers).median()
            if pd.isna(med):
                med = rate.reindex(countries.index[countries.group == countries.loc[iso, "group"]]).median()
            inc[iso] = med * tot24[iso]
            hr = (heme_inc / gco_country(0, 40).reindex(countries.index)).reindex(peers).median()
            heme_inc[iso] = inc[iso] * (hr if pd.notna(hr) else 0.065)
            pr5 = (heme_p5 / tot24).reindex(peers).median()
            pr3 = (heme_p3 / tot24).reindex(peers).median()
            heme_p5[iso] = (pr5 if pd.notna(pr5) else 0) * tot24[iso]
            heme_p3[iso] = (pr3 if pd.notna(pr3) else 0) * tot24[iso]
            flag[iso] = "imputed:income-group+region median crude rate (no GLOBOCAN estimate)"
    # age-standardised trend: count growth (GBD 1990->2023 by income group) minus demographic growth
    trend = {}
    for g in GROUPS:
        members = countries.index[countries.group == g]
        dg = (D.loc[members].mul(inc.reindex(members), axis=0).sum() / inc.reindex(members).sum())
        demo_rate = (dg[2024] / dg[2000]) ** (1 / 24) - 1
        count_rate = (1 + P(f"cancer.gbd_incidence_change_1990_2023.{g}.value")) ** (1 / 33) - 1
        trend[g] = (count_rate - demo_rate)
    asr = pd.DataFrame({iso: (1 + trend[countries.loc[iso, "group"]]) ** (YEARS - 2024)
                        for iso in countries.index}, index=YEARS).T
    F = (D * asr).fillna(0)
    gbd_tr = gbd_cancer_trend(load_gbd(countries))
    if gbd_tr is not None:
        for iso in gbd_tr.index.intersection(F.index):
            r = gbd_tr.loc[iso].reindex(YEARS)
            yrs = [y for y in YEARS if y <= 2021 and pd.notna(r[y])]
            F.loc[iso, yrs] = F.loc[iso, 2021] * r[yrs].values
            flag[iso] = (flag[iso] + "; " if flag[iso] else "") + "2000-2021 trend from GBD (manual file)"
    return {"inc": F.mul(inc, axis=0), "heme_inc": F.mul(heme_inc, axis=0),
            "heme_p5": F.mul(heme_p5, axis=0), "heme_p3": F.mul(heme_p3, axis=0),
            "flag": flag, "asr_trend": trend, "D": D}


# --------------------------------------------------------------------------- sensitivity variants


def diabetes_variant(pop, countries):
    """NCD-RisC crude adult (18+) diabetes prevalence x adult population, by sex.
    2023-2024: linear extrapolation of each country's 2018-2022 trend (flagged)."""
    d = pd.read_csv(RAW / "hiv_sens" / "NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv")
    col = "Prevalence of diabetes (18+ years)"
    out = {}
    for sex, key in (("Men", "adult18_m"), ("Women", "adult18_f")):
        pv = d[d.Sex == sex].pivot(index="ISO", columns="Year", values=col).reindex(index=countries.index)
        slope = (pv[2022] - pv[2018]) / 4
        for y in (2023, 2024):
            pv[y] = pv[2022] + slope * (y - 2022)
        pv = pv.reindex(columns=YEARS)
        # economies without NCD-RisC estimate: income group + region median
        for iso in pv.index[pv[2000].isna()]:
            peers = countries.index[(countries.group == countries.loc[iso, "group"])
                                    & (countries.region == countries.loc[iso, "region"])]
            pv.loc[iso] = pv.reindex(peers).median()
        out[sex] = pv * pop[key]
    flag = pd.Series("2023-2024 extrapolated (NCD-RisC ends 2022)", index=countries.index)
    return (out["Men"] + out["Women"]).fillna(0), flag


def wasting_variant():
    """JME March 2026: severe wasting, children <5, millions, by World Bank income group
    (JME uses the FY2026 classification for all years; only group totals are published)."""
    d = pd.read_excel(RAW / "hiv_sens" / "WHO_jme-regional-global-estimates-march2026.xlsx",
                      "Severe Wasting Numbers Affected")
    d = d[d.Classification == "World Bank Income Classification"]
    m = {"High Income": "H", "Upper-middle income": "UM", "Lower-middle income": "LM", "Low Income": "L"}
    d = d[d.Aggregate.isin(m)].assign(g=lambda x: x.Aggregate.map(m))
    cols = {"Both Sexes - Point Estimate": "central", "Both Sexes - Lower Limit": "low",
            "Both Sexes - Upper Limit": "high"}
    res = {}
    for c, k in cols.items():
        res[k] = d.pivot(index="g", columns="Year", values=c).astype(float).reindex(columns=YEARS) * 1e6
    return res


def dialysis_variant(pop, countries, which="central"):
    """ISN GKHA 2023 median chronic-dialysis prevalence (pmp) by income group, applied to the
    group population; the pmp rate is back-cast from 2022 with an assumed annual growth."""
    out = {}
    for g in GROUPS:
        pmp = scen(f"dialysis.pmp_2022.{g}", which)
        gr = scen(f"dialysis.rate_growth.{'H' if g == 'H' else 'LMIC'}", which)
        tot = pop["total"].loc[countries.index[countries.group == g]].sum()
        out[g] = pmp / 1e6 * tot * (1 + gr) ** (YEARS - 2022)
    return pd.DataFrame(out).T


# --------------------------------------------------------------------------- immunosuppressive drugs


def nordic_l04a_per_capita():
    """Outpatient users of L04A (immunosuppressants) per capita, mean of Sweden and Norway.
    Sweden: Socialstyrelsen API (measure 1 = patients, summed over age bands; measure 9 = population).
    Norway: FHI Legemiddelregisteret table 825. 2000-2003 (NO) / 2000-2005 (SE): linear back-extrapolation
    of the first 6 observed years (flagged)."""
    d = RAW / "immunosuppressants"

    def se(atc, matt):
        rows = json.loads((d / f"socialstyrelsen_lakemedel_matt{matt}_{atc}_2006_2025.json").read_text())["data"]
        s = {}
        for r in rows:
            try:
                s[r["ar"]] = s.get(r["ar"], 0) + float(r["varde"])
            except (TypeError, ValueError):
                pass  # suppressed cell
        return pd.Series(s)
    popfile = json.loads((d / "socialstyrelsen_lakemedel_matt9_population_2006_2025.json").read_text())["data"]
    sepop = pd.DataFrame(popfile).assign(v=lambda x: pd.to_numeric(x.varde, errors="coerce")).groupby("ar").v.sum()
    sw = se("L04A", 1) / sepop
    no = pd.read_csv(d / "fhi_lmr_table825_H02AB_L04A_2004_2025.csv", sep=";")
    no = no[no["ATC-kode"].str.startswith("L04A ") & (no["Kjønn"] == "Begge kjønn") & (no["Alder"] == "Alle aldre")]
    nw = no.set_index("År")["Antall individ per 1000 innbyggere"].astype(float) / 1000
    out, flags = {}, {}
    for name, s in (("SE", sw), ("NO", nw)):
        s = s.sort_index()
        first = s.index.min()
        fit = np.polyfit(s.index[:6], s.values[:6], 1)
        full = pd.Series({y: (s[y] if y in s.index else max(np.polyval(fit, y), 0)) for y in YEARS})
        out[name] = full
        flags[name] = pd.Series({y: ("extrap(linear)" if y < first else "") for y in YEARS})
    return (out["SE"] + out["NO"]) / 2, out, flags


def drug_component(pop, countries):
    """Returns per-country-year base quantities; parameters are applied per draw in combine()."""
    nordic, series, flags = nordic_l04a_per_capita()
    return {"nordic_l04a": nordic, "nordic_series": series, "nordic_flags": flags}


# --------------------------------------------------------------------------- solid organ transplant
GODT_NAMES = {
    "Bahamas": "BHS", "Bolivia (Plurinational State of)": "BOL", "Cape Verde": "CPV", "Congo": "COG",
    "Czech Republic": "CZE", "Côte d’Ivoire": "CIV", "Democratic People's Republic of Korea": "PRK",
    "Democratic Republic of The Congo": "COD", "Egypt": "EGY", "Gambia": "GMB",
    "Iran (Islamic Republic of)": "IRN", "Kyrgyzstan": "KGZ", "Lao People's Democratic Republic": "LAO",
    "Micronesia (Federated States of)": "FSM", "Nauru": "NRU", "Republic of Korea": "KOR",
    "Republic of Moldova": "MDA", "Republic of North Macedonia": "MKD", "Saint Kitts and Nevis": "KNA",
    "Saint Lucia": "LCA", "Saint Vincent and the Grenadines": "VCT", "Slovakia": "SVK", "Somalia": "SOM",
    "State of Libya": "LBY", "Türkiye": "TUR", "United Republic of Tanzania": "TZA",
    "United States of America": "USA", "Venezuela (Bolivarian Republic of)": "VEN", "Yemen": "YEM",
}
ORGANS = {"kidney": "TOTAL Kidney Tx", "liver": "TOTAL Liver TX", "heart": "Total Heart TX",
          "lung": "TOTAL Lung Tx", "pancreas": "Pancreas Tx", "small_bowel": "Small Bowel Tx"}


def godt_procedures(pop, countries):
    """Annual SOT procedures by country, organ and year (2000-2024) from the raw GODT export.

    Gap-filling (per country and organ, on procedures per million):
      reported years kept; gaps inside the reported range linearly interpolated ('interp');
      up to 3 years after the last report held flat ('extrap');
      years before the first report back-cast with the pooled growth of reporting countries
      of the same income group ('backcast:group-trend');
      countries/organs never reported: income-group+region median rate of reporting
      countries, which is 0 when most peers report none ('imputed:peer-median').
    """
    g = pd.read_excel(RAW / "transplant" / "GODT_downloads_organTx_allcountries_2000-2025.xlsx")
    wbnames = {n: i for i, n in countries["name"].items()}
    g["iso3"] = g.COUNTRY.str.strip().map(lambda n: GODT_NAMES.get(n, wbnames.get(n)))
    g = g[g.iso3.isin(countries.index) & g.REPORTYEAR.between(2000, 2024)]
    tot = pop["total"]
    out, flags, growth = {}, {}, {}
    for organ, col in ORGANS.items():
        cnt = (g.groupby(["iso3", "REPORTYEAR"])[col].sum(min_count=1).unstack()
               .reindex(index=countries.index, columns=YEARS))
        rate = cnt / tot * 1e6
        flag = pd.DataFrame("", index=rate.index, columns=YEARS)
        inside = rate.interpolate(axis=1, limit_area="inside")
        flag[rate.isna() & inside.notna()] = "interp"
        after = inside.ffill(axis=1, limit=3)
        flag[inside.isna() & after.notna()] = "extrap"
        filled = after.copy()
        # group growth: median of per-country log-linear slopes (countries with >=5 positive reports)
        for grp in GROUPS:
            mem = countries.index[countries.group == grp]
            slopes = []
            for iso in mem:
                r = rate.loc[iso].dropna()
                r = r[r > 0]
                if len(r) >= 5:
                    slopes.append(np.polyfit(r.index, np.log(r.values), 1)[0])
            gslope = float(np.clip(np.median(slopes), -0.05, 0.15)) if slopes else 0.0
            growth[(organ, grp)] = gslope
            for iso in mem:
                s_ = filled.loc[iso]
                if s_.notna().any():
                    first = s_.first_valid_index()
                    for y in YEARS[YEARS < first]:
                        filled.loc[iso, y] = s_[first] * np.exp(gslope * (y - first))
                        flag.loc[iso, y] = "backcast:group-trend"
        for iso in filled.index[filled.isna().all(axis=1)]:
            peers = countries.index[(countries.group == countries.loc[iso, "group"])
                                    & (countries.region == countries.loc[iso, "region"])]
            med = rate.reindex(peers).median(axis=0).fillna(0.0)
            filled.loc[iso] = med.values
            flag.loc[iso] = "imputed:peer-median"
        filled = filled.fillna(0.0)
        flag[filled.isna()] = "missing->0"
        out[organ] = filled * tot / 1e6
        flags[organ] = flag
    return out, flags, growth


def sot_prevalent(tx, countries, which="central"):
    """Stock-flow model of recipients alive with a functioning graft, per country and organ:
        P(t) = P(t-1) * (1 - loss(t)) + T(t)
    loss(t): annual graft-loss rate per organ, calibrated on US registry series (USRDS kidney
    2000-2024; OPTN/SRTR 2010 report liver/heart/lung/intestine 2000-2008), declining over time in
    proportion to the measured kidney decline; LMIC multiplied by an assumed factor.
    P(1999) = T(2000) x initial stock ratio (US 2000 ratio; LMIC scaled by an assumed factor)."""
    out = {}
    kid = P("sot.loss_rate.kidney")
    decline = pd.Series(np.interp(YEARS, [2001, 2024], [1.0, kid["y2024"] / kid["value"]]), index=YEARS)
    for organ, T in tx.items():
        base_loss = scen(f"sot.loss_rate.{organ}", which)
        ratio0 = scen(f"sot.initial_ratio.{organ}", which)
        oh_loss = scen(f"sot.other_hic.loss_rate_2001.{organ}", which)
        oh_ratio = scen(f"sot.other_hic.initial_ratio.{organ}", which)
        grp = countries.group.reindex(T.index)
        is_lmic = (grp != "H").values
        is_us = (T.index == "USA")
        lmic_loss = scen("sot.lmic_loss_multiplier", which)
        lmic_ratio = scen("sot.lmic_initial_ratio_multiplier", which)
        loss_c = np.where(is_lmic, base_loss * lmic_loss, np.where(is_us, base_loss, oh_loss))
        stock = T[2000].values * np.where(is_lmic, ratio0 * lmic_ratio, np.where(is_us, ratio0, oh_ratio))
        rows = {}
        for y in YEARS:
            loss = np.clip(loss_c * decline[y], 0, 0.9)
            stock = stock * (1 - loss) + T[y].values
            rows[y] = stock
        out[organ] = pd.DataFrame(rows, index=T.index)
    return out


# --------------------------------------------------------------------------- HSCT


def hsct_annual():
    """World first-HSCT per year 2000-2024 (WBMT points, interpolated; back/forward-extrapolated)."""
    pts = pd.Series(P("hsct.global_points.points")).sort_index()
    pts.index = pts.index.astype(int)
    s = pd.Series(np.interp(YEARS, pts.index, pts.values), index=YEARS)
    flag = pd.Series("interp", index=YEARS)
    flag[pts.index] = ""
    return s, flag, pts


def hsct_component(draws):
    """Group-level people within 2y of HSCT (+ long-term allo on IS), per draw. Returns {g: (n, years)}."""
    s, _, pts = hsct_annual()
    first, last = pts.index.min(), pts.index.max()
    n = len(draws["hsct.growth_before_2006"])
    world = np.tile(s.values, (n, 1))
    yrs = YEARS
    for j, y in enumerate(yrs):
        if y < first:
            world[:, j] = pts[first] * (1 + draws["hsct.growth_before_2006"]) ** (y - first)
        if y > last:
            world[:, j] = pts[last] * (1 + draws["hsct.growth_after_2018"]) ** (y - last)
    w = np.clip((yrs - 2006) / 12, 0, 1)
    hic_share = draws["hsct.hic_share.y2006"][:, None] * (1 - w) + draws["hsct.hic_share.y2018"][:, None] * w
    allo = P("hsct.allo_share.y2006") * (1 - w) + P("hsct.allo_share.y2018") * w
    out = {}
    for g in GROUPS:
        share = hic_share if g == "H" else (1 - hic_share) * P(f"hsct.lmic_split.{g}")
        tx = world * share
        sfx = "hic" if g == "H" else "lmic"
        window = tx * (allo * draws[f"hsct.person_years_in_window.allo_{sfx}"][:, None]
                       + (1 - allo) * draws[f"hsct.person_years_in_window.auto_{sfx}"][:, None])
        # cohorts 2-5 years earlier (allo, on IS)
        lagged = np.zeros_like(tx)
        for j in range(len(yrs)):
            idx = [k for k in (j - 2, j - 3, j - 4) if k >= 0]
            prior = tx[:, idx].sum(axis=1) if idx else tx[:, 0] * 3
            lagged[:, j] = prior
        longterm = lagged * allo * 0.636 * draws["hsct.allo_long_term_on_is"][:, None]
        out[g] = window + longterm
    return out


# --------------------------------------------------------------------------- parameter draws


class Draws:
    """Lazily draws each named parameter once (shared by every unit that uses it).
    mode='central' returns the central value; mode='mc' returns N_DRAWS triangular draws."""

    def __init__(self, mode="mc", n=N_DRAWS):
        self.mode, self.n, self.cache = mode, (n if mode == "mc" else 1), {}

    def __getitem__(self, name):
        if name not in self.cache:
            p = P(name)
            if self.mode == "central":
                self.cache[name] = np.array([float(p["value"])])
            else:
                self.cache[name] = draw(name, self.n)
        return self.cache[name]

    def custom(self, name, central, sampler):
        if name not in self.cache:
            self.cache[name] = np.array([central]) if self.mode == "central" else sampler(self.n)
        return self.cache[name]


def lerp_param(d, base, y0, y1, years=YEARS):
    """Linear interpolation between params base.y2000 and base.y2024 (shape n x years)."""
    w = ((years - y0) / (y1 - y0)).clip(0, 1)
    return d[f"{base}.y{y0}"][:, None] * (1 - w) + d[f"{base}.y{y1}"][:, None] * w


# --------------------------------------------------------------------------- component engine


def components_for_units(B, pg, d, hiv_rel):
    """Compute every component for a set of units (income groups or countries).

    B: dict of DataFrames (unit x YEARS) of base quantities; pg: Series unit -> parameter group.
    d: Draws. hiv_rel: (rel_low, rel_high) Series by year for the UNAIDS uncertainty factor.
    Returns {component: {unit: array (n, years)}}.
    """
    n = d.n
    yrs = YEARS.astype(float)
    # HIV uncertainty factor (comonotonic across units and years)
    z = d.custom("hiv.z", 0.0, lambda k: RNG.triangular(-1, 0, 1, k))[:, None]
    lo, hi = hiv_rel[0].reindex(YEARS).values, hiv_rel[1].reindex(YEARS).values
    f = np.where(z > 0, 1 + z * (hi - 1), 1 + z * (1 - lo))
    w_cd4 = ((yrs - 2005) / 11).clip(0, 1)
    p_cd4 = d["hiv_ahd.cd4_on_art_2005"][:, None] * (1 - w_cd4) + d["hiv_ahd.cd4_on_art_2016plus"][:, None] * w_cd4
    nordic = B["_nordic"].values  # per-capita L04A users (years)
    comp = {k: {} for k in ["hiv", "hiv_all_plhiv", "hiv_ahd_only", "cancer_sact", "heme", "drugs",
                            "drugs_ocs", "drugs_nongc", "pid", "asplenia"]}
    for u in B["pop"].index:
        g = pg[u]
        lm = "H" if g == "H" else "LMIC"
        row = lambda k: B[k].loc[u].values.astype(float)[None, :]  # noqa: E731
        # HIV
        plhiv = row("plhiv") * f
        onart = np.minimum(row("onart"), plhiv)
        untreated = plhiv - onart
        comp["hiv"][u] = untreated + onart * p_cd4
        comp["hiv_all_plhiv"][u] = plhiv
        comp["hiv_ahd_only"][u] = untreated * d["hiv_ahd.cd4_untreated"][:, None] + onart * p_cd4
        # cancer
        met = lerp_param(d, f"cancer.need_met.{g}", 2000, 2024)
        months = lerp_param(d, f"cancer.months_on_therapy.{lm}", 2000, 2024)
        comp["cancer_sact"][u] = row("nonheme_inc") * d[f"cancer.chemo_indication.{g}"][:, None] * met * months / 12
        p5, p3 = row("heme_p5"), row("heme_p3")
        r35 = float(B["heme_p3"].loc[u].sum() / max(B["heme_p5"].loc[u].sum(), 1))
        mult = d.custom(f"heme.mult.{g}", 1.0, lambda k: RNG.triangular(r35, 1.0, 1.23, k))[:, None]
        comp["heme"][u] = p5 * mult
        # drugs
        ocs_rate = d["drugs.ocs_long_term_hic"] if g == "H" else d["drugs.ocs_long_term_lmic"]
        ocs = row("adult18") * ocs_rate[:, None]
        rel = d["drugs.hic_vs_nordic"] if g == "H" else d[f"drugs.lmic_vs_nordic.{g}"]
        nongc = (row("pop") * nordic[None, :] * (1 - d["drugs.l04a_exclusion"][:, None])
                 * d["drugs.point_vs_annual_users"][:, None] * rel[:, None])
        ocs_unique = ocs * (1 - d["drugs.ocs_also_on_l04a"][:, None] - d["drugs.ocs_with_active_cancer"][:, None])
        comp["drugs_ocs"][u] = ocs_unique
        comp["drugs_nongc"][u] = nongc
        comp["drugs"][u] = ocs_unique + nongc
        # small groups
        comp["pid"][u] = row("pop") * d[f"small_groups.pid_per_100k.{lm}"][:, None] / 1e5
        comp["asplenia"][u] = row("pop") * d[f"small_groups.asplenia_per_100k.{lm}"][:, None] / 1e5
    return comp


def sot_mc(T_by, d):
    """Stock-flow SOT prevalence on (group, class, organ) aggregates; exact because the model is
    linear in T and parameters are uniform within class. Returns {group: array(n, years)}."""
    kid = P("sot.loss_rate.kidney")
    decl = np.interp(YEARS, [2001, 2024], [1.0, kid["y2024"] / kid["value"]])
    res = {g: np.zeros((d.n, len(YEARS))) for g in GROUPS}
    for (g, cls, organ), T in T_by.items():
        if cls == "US":
            loss, r = d[f"sot.loss_rate.{organ}"], d[f"sot.initial_ratio.{organ}"]
        elif cls == "oH":
            loss, r = d[f"sot.other_hic.loss_rate_2001.{organ}"], d[f"sot.other_hic.initial_ratio.{organ}"]
        else:
            loss = d[f"sot.loss_rate.{organ}"] * d["sot.lmic_loss_multiplier"]
            r = d[f"sot.initial_ratio.{organ}"] * d["sot.lmic_initial_ratio_multiplier"]
        stock = T[0] * r
        for j in range(len(YEARS)):
            stock = stock * (1 - np.clip(loss * decl[j], 0, 0.9)) + T[j]
            res[g][:, j] += stock
    return res


MAIN_COMPONENTS = ["hiv", "sot", "hsct", "cancer_sact", "heme", "drugs", "pid", "asplenia"]
COMPONENT_LABELS = {"hiv": "HIV (untreated, or on ART with CD4<200)", "sot": "Solid organ transplant recipients",
                    "hsct": "Stem cell transplant (not in haem. malignancy)", "cancer_sact": "Cancer on systemic therapy",
                    "heme": "Haematological malignancy", "drugs": "Long-term immunosuppressive drugs",
                    "pid": "Primary immunodeficiency", "asplenia": "Asplenia"}


def run_groups(B_group, T_by, d, hiv_rel):
    pg = pd.Series({g: g for g in GROUPS})
    comp = components_for_units(B_group, pg, d, hiv_rel)
    comp["sot"] = sot_mc(T_by, d)
    hs = hsct_component(d)
    ov = d["overlap.hsct_in_heme_prevalence"][:, None]
    comp["hsct"] = {g: hs[g] * (1 - ov) for g in GROUPS}
    comp["hsct_gross"] = hs
    return comp


# --------------------------------------------------------------------------- top-down (HIC)


def topdown(adult18_hic, mode_draws=N_DRAWS):
    """Log-linear trend fitted to direct prevalence anchors (core set), bootstrapped over anchors."""
    A = pd.DataFrame(P("topdown.anchors"))
    core = A[A.core]
    t0 = 2020

    def fit(df):
        w = df.weight.values
        X = np.c_[np.ones(len(df)), df.year.values - t0]
        y = np.log(df.prevalence.values)
        W = np.diag(w)
        beta = np.linalg.lstsq(np.sqrt(W) @ X, np.sqrt(W) @ y, rcond=None)[0]
        return beta

    beta = fit(core)
    groups = core.study.unique()
    boot = []
    for _ in range(mode_draws):
        pick = RNG.choice(groups, len(groups), replace=True)
        df = pd.concat([core[core.study == s] for s in pick])
        if df.year.nunique() < 2:
            continue
        boot.append(fit(df))
    boot = np.array(boot)
    clip = P("topdown.max_abs_slope.value")
    boot[:, 1] = boot[:, 1].clip(-clip, clip)
    prev_c = np.exp(beta[0] + beta[1] * (YEARS - t0))
    prev_b = np.exp(boot[:, [0]] + boot[:, [1]] * (YEARS - t0))
    a = adult18_hic.values[None, :]
    return {"beta": beta, "central": prev_c * adult18_hic.values, "draws": prev_b * a,
            "prev_central": prev_c, "anchors": A}


# --------------------------------------------------------------------------- assembly


def gsum(df, memb):
    """Sum a unit x YEARS frame into income groups; memb is a Series (fixed) or frame (by year)."""
    if isinstance(memb, pd.Series):
        return df.groupby(memb).sum().reindex(GROUPS).fillna(0.0)
    return pd.DataFrame({y: df[y].groupby(memb[y]).sum() for y in YEARS}).reindex(GROUPS).fillna(0.0)


def total_main(comp, u):
    return sum(comp[c][u] for c in MAIN_COMPONENTS)


def pct(a, q):
    return np.percentile(a, q, axis=0)


def build_all():
    countries = load_countries()
    latest = countries.group
    hist = load_income_history()
    ys_memb = hist.reindex(index=countries.index, columns=YEARS)
    ys_memb = ys_memb.apply(lambda col: col.fillna(latest))
    pop = load_population(countries)
    hiv = hiv_component(pop, countries)
    can = cancer_component(pop, countries)
    tx, txflags, txgrowth = godt_procedures(pop, countries)
    nordic, nseries, nflags = nordic_l04a_per_capita()
    nordic = nordic.reindex(YEARS)

    Bc = {"pop": pop["total"], "adult18": pop["adult18"], "plhiv": hiv["plhiv"], "onart": hiv["on_art"],
          "nonheme_inc": (can["inc"] - can["heme_inc"]).clip(lower=0), "heme_p5": can["heme_p5"],
          "heme_p3": can["heme_p3"]}
    Bc = {k: v.reindex(index=countries.index, columns=YEARS).astype(float).fillna(0.0) for k, v in Bc.items()}
    Bg = {k: gsum(v, latest) for k, v in Bc.items()}
    Bc["_nordic"] = Bg["_nordic"] = nordic

    T_by = {}
    for organ, T in tx.items():
        for g in GROUPS:
            mem = countries.index[latest == g]
            if g == "H":
                T_by[(g, "US", organ)] = T.loc[["USA"]].sum().values
                T_by[(g, "oH", organ)] = T.loc[mem.drop("USA")].sum().values
            else:
                T_by[(g, "LMIC", organ)] = T.loc[mem].sum().values
    hiv_rel = (hiv["rel_low"], hiv["rel_high"])

    dC, dM = Draws("central"), Draws("mc")
    cen = run_groups(Bg, T_by, dC, hiv_rel)
    mc = run_groups(Bg, T_by, dM, hiv_rel)

    # ---- country-level central (consistency check + year-specific classification variant)
    dCc = Draws("central")
    cc = components_for_units(Bc, latest, dCc, hiv_rel)
    sotc = sum(sot_prevalent(tx, countries, "central").values())
    tx_tot = sum(tx.values())
    hs_c = {g: cen["hsct"][g][0] for g in GROUPS}
    cc["sot"], cc["hsct"] = {}, {}
    for g in GROUPS:
        mem = countries.index[latest == g]
        share = tx_tot.loc[mem] / tx_tot.loc[mem].sum().replace(0, np.nan)
        share = share.fillna(1 / len(mem))
        for iso in mem:
            cc["hsct"][iso] = (share.loc[iso].values * hs_c[g])[None, :]
    for iso in countries.index:
        cc["sot"][iso] = sotc.loc[iso].values[None, :]
    country_total = pd.DataFrame({iso: total_main(cc, iso)[0] for iso in countries.index}, index=YEARS).T
    country_comp = {c: pd.DataFrame({iso: cc[c][iso][0] for iso in countries.index}, index=YEARS).T
                    for c in MAIN_COMPONENTS + ["hiv_all_plhiv"]}

    return dict(countries=countries, latest=latest, ys_memb=ys_memb, pop=pop, hiv=hiv, can=can, tx=tx,
                txflags=txflags, txgrowth=txgrowth, nordic=nordic, nseries=nseries, nflags=nflags,
                Bc=Bc, Bg=Bg, cen=cen, mc=mc, dM=dM, T_by=T_by, country_total=country_total,
                country_comp=country_comp)


# --------------------------------------------------------------------------- outputs

GROUP_SETS = {"HIC": ["H"], "LMIC": LMIC, "Upper middle income": ["UM"], "Lower middle income": ["LM"],
              "Low income": ["L"], "World": GROUPS}


def agg(comp_c, gs):
    return sum(comp_c[g] for g in gs)


def sickle_cell_counts():
    pts = pd.Series(P("sickle_cell.points")).sort_index()
    pts.index = pts.index.astype(int)
    slope = (pts.iloc[-1] - pts.iloc[0]) / (pts.index[-1] - pts.index[0])
    return pd.Series({y: pts.iloc[0] + slope * (y - pts.index[0]) for y in YEARS})


def sensitivity_ranking(R, d_mc, year=2024):
    """Squared Spearman rank correlation between each parameter draw and the group total."""
    mc = R["mc"]
    j = list(YEARS).index(year)
    rows = []
    for label, gs in (("HIC", ["H"]), ("LMIC", LMIC)):
        tot = sum(total_main(mc, g)[:, j] for g in gs)
        rt = pd.Series(tot).rank().values
        for name, v in d_mc.cache.items():
            if len(v) != len(tot) or np.ptp(v) == 0:
                continue
            r = np.corrcoef(pd.Series(v).rank().values, rt)[0, 1]
            rows.append({"group": label, "parameter": name, "spearman_r": r, "r2": r * r})
    return pd.DataFrame(rows).sort_values(["group", "r2"], ascending=[True, False])


def main():
    R = build_all()
    countries, cen, mc = R["countries"], R["cen"], R["mc"]
    pop = R["pop"]
    rows = []
    # sensitivity-variant inputs
    diab, diab_flag = diabetes_variant(pop, countries)
    diab_g = gsum(diab.reindex(columns=YEARS).fillna(0), R["latest"])
    wast = wasting_variant()
    dial = {w: dialysis_variant(pop, countries, w) for w in ("low", "central", "high")}
    scd = sickle_cell_counts()
    scd_hic = P("sickle_cell.hic_share")
    ys_total = gsum(R["country_total"], R["ys_memb"])
    ys_plhiv = gsum(R["country_comp"]["hiv_all_plhiv"], R["ys_memb"])
    td = topdown(R["Bg"]["adult18"].loc["H"])

    for label, gs in GROUP_SETS.items():
        t_c = agg({g: total_main(cen, g)[0] for g in GROUPS}, gs)
        t_m = agg({g: total_main(mc, g) for g in GROUPS}, gs)
        allp_m = t_m - agg(mc["hiv"], gs) + agg(mc["hiv_all_plhiv"], gs)
        allp_c = t_c - agg(cen["hiv"], gs)[0] + agg(cen["hiv_all_plhiv"], gs)[0]
        for j, y in enumerate(YEARS):
            r = {"year": y, "group": label, "central": t_c[j], "low": pct(t_m, 2.5)[j],
                 "high": pct(t_m, 97.5)[j], "mc_median": pct(t_m, 50)[j],
                 "population": R["Bg"]["pop"].loc[gs, y].sum(), "adults18": R["Bg"]["adult18"].loc[gs, y].sum()}
            for c in MAIN_COMPONENTS:
                r[f"comp_{c}"] = agg(cen[c], gs)[0][j]
                r[f"comp_{c}_low"] = pct(agg(mc[c], gs), 2.5)[j]
                r[f"comp_{c}_high"] = pct(agg(mc[c], gs), 97.5)[j]
            r["sub_drugs_ocs"] = agg(cen["drugs_ocs"], gs)[0][j]
            r["sub_drugs_nongc"] = agg(cen["drugs_nongc"], gs)[0][j]
            r["sub_hsct_gross"] = agg(cen["hsct_gross"], gs)[0][j]
            r["sub_hiv_all_plhiv"] = agg(cen["hiv_all_plhiv"], gs)[0][j]
            r["sub_hiv_ahd_only"] = agg(cen["hiv_ahd_only"], gs)[0][j]
            r["var_all_plhiv"] = allp_c[j]
            r["var_all_plhiv_low"], r["var_all_plhiv_high"] = pct(allp_m, 2.5)[j], pct(allp_m, 97.5)[j]
            r["add_diabetes"] = diab_g.loc[gs, y].sum()
            r["add_severe_wasting"] = wast["central"].loc[gs, y].sum()
            r["add_severe_wasting_low"] = wast["low"].loc[gs, y].sum()
            r["add_severe_wasting_high"] = wast["high"].loc[gs, y].sum()
            r["add_dialysis"] = dial["central"].loc[gs, y].sum()
            r["add_dialysis_low"] = dial["low"].loc[gs, y].sum()
            r["add_dialysis_high"] = dial["high"].loc[gs, y].sum()
            hs = scd_hic["value"]
            frac = {"HIC": hs, "LMIC": 1 - hs, "World": 1.0}.get(label, np.nan)
            r["add_sickle_cell_functional_asplenia"] = scd[y] * frac
            r["var_plus_diabetes"] = r["central"] + r["add_diabetes"]
            r["var_plus_severe_wasting"] = r["central"] + r["add_severe_wasting"]
            r["var_plus_dialysis"] = r["central"] + r["add_dialysis"]
            r["var_plus_sickle_cell"] = r["central"] + r["add_sickle_cell_functional_asplenia"]
            r["var_year_specific_classification"] = ys_total.loc[gs, y].sum()
            r["var_year_specific_all_plhiv"] = (ys_total.loc[gs, y].sum() - 0)  # placeholder overwritten below
            if label == "HIC":
                r["topdown_central"] = td["central"][j]
                r["topdown_low"], r["topdown_high"] = pct(td["draws"], 2.5)[j], pct(td["draws"], 97.5)[j]
                r["topdown_prevalence"] = td["prev_central"][j]
            rows.append(r)
    df = pd.DataFrame(rows)
    df = df.drop(columns=["var_year_specific_all_plhiv"])
    flags_note = ("flags: see output/flags_country_year.csv; HSCT 2000-2005 back-cast and 2019-2024 "
                  "extrapolated; drugs 2000-2005 Nordic series back-extrapolated; diabetes 2023-24 extrapolated")
    df["notes"] = flags_note
    num = [c for c in df.columns if c not in ("year", "group", "notes", "topdown_prevalence")]
    df[num] = df[num].round(0)
    df["topdown_prevalence"] = df["topdown_prevalence"].round(5)
    df.to_csv(OUT / "immunocompromised_by_income.csv", index=False)
    sens = sensitivity_ranking(R, R["dM"])
    sens.to_csv(OUT / "sensitivity_ranking.csv", index=False, float_format="%.4f")
    write_flags(R)
    checks = sanity_checks(R, df)
    checks.to_csv(OUT / "sanity_checks.csv", index=False)
    gbd_autoimmune_check(load_gbd(R["countries"]), R["countries"], pop)
    make_charts(df, R)
    write_sources()
    make_site(df, td, checks, sens)
    print(df[df.group.isin(["HIC", "LMIC"]) & df.year.isin([2000, 2010, 2024])][
        ["year", "group", "central", "low", "high", "var_year_specific_classification", "topdown_central"]]
        .assign(**{c: lambda x, c=c: (x[c] / 1e6).round(1) for c in
                   ["central", "low", "high", "var_year_specific_classification", "topdown_central"]}).to_string())
    print(checks.to_string())
    print(sens.groupby("group").head(6).to_string())
    return R, df, td



def write_flags(R):
    rows = []

    def add(comp, frame):
        st = frame.stack()
        st = st[st.astype(str) != ""]
        for (iso, y), f in st.items():
            rows.append({"component": comp, "iso3": iso, "year": int(y), "flag": f})
    add("hiv_plhiv", R["hiv"]["flag"])
    for organ, fr in R["txflags"].items():
        add(f"sot_procedures_{organ}", fr)
    cf = R["can"]["flag"]
    for iso, f in cf[cf != ""].items():
        rows.append({"component": "cancer_incidence_prevalence", "iso3": iso, "year": "all", "flag": f})
    for iso, f in R["countries"].get("group_note", pd.Series(dtype=object)).dropna().items():
        rows.append({"component": "income_group", "iso3": iso, "year": "latest", "flag": f})
    for name, fl in R["nflags"].items():
        for y, f in fl[fl != ""].items():
            rows.append({"component": f"drugs_nordic_L04A_{name}", "iso3": name, "year": y, "flag": f})
    _, hflag, pts = hsct_annual()
    for y in YEARS:
        f = ("backcast" if y < pts.index.min() else "extrap" if y > pts.index.max() else hflag[y])
        if f:
            rows.append({"component": "hsct_world_annual", "iso3": "WLD", "year": y, "flag": f})
    for y in (2023, 2024):
        rows.append({"component": "diabetes_variant", "iso3": "all", "year": y, "flag": "extrap (NCD-RisC ends 2022)"})
    for y in (2022, 2023, 2024):
        rows.append({"component": "sickle_cell_variant", "iso3": "WLD", "year": y, "flag": "extrap (GBD 2021)"})
    rows.append({"component": "cancer_all_years", "iso3": "all", "year": "2000-2023",
                 "flag": "modelled: GLOBOCAN 2024 back-cast by demography + GBD-calibrated trend"})
    pd.DataFrame(rows).to_csv(OUT / "flags_country_year.csv", index=False)


def sanity_checks(R, df):
    rows = []

    def add(name, model, anchor, source, note=""):
        rows.append({"check": name, "model": model, "anchor": anchor,
                     "ratio_model_to_anchor": (model / anchor) if anchor else np.nan, "anchor_source": source,
                     "note": note})
    pl = R["hiv"]["plhiv"].sum()
    add("Global PLHIV 2000 (M)", pl[2000] / 1e6, 27.9, "UNAIDS/WHO (user anchor)")
    add("Global PLHIV 2024 (M)", pl[2024] / 1e6, 40.8, "UNAIDS/WHO (user anchor)")
    ct, ad, tp = R["country_total"], R["pop"]["adult18"], R["pop"]["total"]
    add("US immunocompromised % of adults 2013", 100 * ct.loc["USA", 2013] / ad.loc["USA", 2013], 2.7,
        "Harpaz JAMA 2016 (NHIS 2013, adults)", "model numerator includes children")
    add("US immunocompromised % of adults 2021", 100 * ct.loc["USA", 2021] / ad.loc["USA", 2021], 6.6,
        "Martinson & Lapham JAMA 2024 (NHIS 2021)", "self-report, new questions")
    add("US % of all ages 2022 (claims)", 100 * ct.loc["USA", 2022] / tp.loc["USA", 2022], 2.9,
        "EPOCH-US claims 2022")
    p12 = lambda iso, y: ad.loc[iso, y] * 1.08  # noqa: E731  (age 12+ ~ adults x 1.08, approximation)
    add("England/UK % age 12+ 2022 (UK as proxy)", 100 * ct.loc["GBR", 2022] / p12("GBR", 2022), 3.9,
        "INFORM broad (Evans 2023)", "INFORM broad includes any solid tumour <=5y")
    add("Germany % age 12+ 2021", 100 * ct.loc["DEU", 2021] / p12("DEU", 2021), 2.81, "German SHI claims")
    add("France % adults 2018", 100 * ct.loc["FRA", 2018] / ad.loc["FRA", 2018], 1.4, "Wyplosz 2021 (SNDS)")
    add("Israel % adults 2019", 100 * ct.loc["ISR", 2019] / ad.loc["ISR", 2019], 2.0, "Maccabi (Shapiro Ben David 2022)")
    g = pd.read_excel(RAW / "transplant" / "GODT_downloads_organTx_allcountries_2000-2025.xlsx")
    rep = g[g.REPORTYEAR == 2023][list(ORGANS.values())].sum().sum()
    add("Global SOT procedures 2023, GODT-reported sum", rep, 172409, "GODT 2023 global report")
    add("Global SOT procedures 2023, gap-filled (model)", sum(R["tx"].values())[2023].sum(), 172000,
        "GODT (~172,000; user anchor)", "model adds imputed non-reporting countries")
    sot = sot_prevalent(R["tx"], R["countries"], "central")
    add("US kidney functioning grafts 2024", sot["kidney"].loc["USA", 2024], 286061, "USRDS ADR 2026 Table D.1")
    add("UK kidney functioning grafts 2024", sot["kidney"].loc["GBR", 2024], 44900, "NHSBT (31 Mar 2024)")
    add("UK liver recipients 2024", sot["liver"].loc["GBR", 2024], 12200, "NHSBT annual report (31 Mar 2024)",
        "anchor approximate; see research/transplant_prevalence_nhsbt.csv")
    add("Australia kidney functioning grafts 2016", sot["kidney"].loc["AUS", 2016], 11036, "ANZDATA Table 7.1")
    add("Canada kidney functioning grafts 2024 (excl. Quebec anchor)", sot["kidney"].loc["CAN", 2024], 19940,
        "CIHI CORR Table 15A (excl. Quebec)", "model includes Quebec (~22% of population)")
    inc = R["can"]["inc"].sum()
    for y, v in ((2002, 10.9e6), (2008, 12.7e6), (2012, 14.1e6), (2018, 17.0e6), (2020, 18.1e6), (2022, 18.74e6)):
        add(f"Global cancer incidence {y} (excl. NMSC from 2018)", inc[y], v, "GLOBOCAN edition papers",
            "2002-2012 editions: NMSC treatment unclear; method changes between editions")
    h = df[df.group == "HIC"].set_index("year")
    for y in (2013, 2018, 2021, 2024):
        add(f"HIC bottom-up / top-down {y}", h.loc[y, "central"], h.loc[y, "topdown_central"],
            "top-down core anchor fit", "difference > 30% triggers investigation (see METHODS.md)")
    return pd.DataFrame(rows)


PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
FOOTNOTE = ("Immunocompromised = untreated HIV or HIV on ART with CD4<200; solid organ transplant recipients with a "
            "functioning graft; HSCT recipients within ~2 years (or on long-term immunosuppression); cancer patients on "
            "systemic therapy; people with haematological malignancy (5-year prevalence); long-term oral corticosteroids "
            "(>=3 months) or other systemic immunosuppressants; primary immunodeficiency; asplenia. Excludes diabetes, "
            "malnutrition and dialysis (sensitivity variants). World Bank latest (FY2027) income groups for all years. "
            "Bands: 95% Monte Carlo intervals over parameter uncertainty only. Cancer before 2024 is back-cast; drug use "
            "is anchored on Nordic prescription registries; LMIC drug use rests on weak evidence. See METHODS.md.")


def make_charts(df, R):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import textwrap
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    series = [("HIC", "High-income countries", PALETTE[0]),
              ("LMIC", "Low- and middle-income countries", PALETTE[1])]
    fig, ax = plt.subplots(figsize=(10, 6.4))
    for key, name, col in series:
        d = df[df.group == key].sort_values("year")
        ax.fill_between(d.year, d.low / 1e6, d.high / 1e6, color=col, alpha=0.15, linewidth=0)
        ax.plot(d.year, d.central / 1e6, color=col, lw=2)
        ax.annotate(f"{name}\n{d.central.iloc[-1] / 1e6:.0f}M ({d.low.iloc[-1] / 1e6:.0f}-{d.high.iloc[-1] / 1e6:.0f})",
                    (d.year.iloc[-1], d.central.iloc[-1] / 1e6), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=9, color="#191919")
    ax.set_xlim(2000, 2031)
    ax.set_xticks(range(2000, 2025, 4))
    ax.set_ylim(0, None)
    ax.set_ylabel("People immunocompromised (millions)", color="#666666")
    ax.grid(axis="y", color="#e5e5e5", lw=0.8)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(colors="#666666")
    fig.text(0.08, 0.955, "Estimated number of immunocompromised people, 2000-2024", fontsize=13, color="#191919")
    fig.text(0.08, 0.925, "Central estimate with 95% uncertainty interval, by World Bank income group (latest classification)",
             color="#666666", fontsize=9.5)
    fig.text(0.07, 0.01, "\n".join(textwrap.wrap(FOOTNOTE, 175)), fontsize=6.6, color="#666666", va="bottom")
    fig.subplots_adjust(bottom=0.2, top=0.89, left=0.08, right=0.97)
    fig.savefig(OUT / "chart.png", dpi=200)
    plt.close(fig)

    # components (stacked, central)
    comps = [("hiv", "HIV (untreated / CD4<200)"), ("sot", "Solid organ transplant"),
             ("hsct", "Stem cell transplant (extra)"), ("cancer_sact", "Cancer on systemic therapy"),
             ("heme", "Haematological malignancy"), ("drugs", "Immunosuppressive drugs"),
             ("pid_asplenia", "PID + asplenia")]
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.8), sharey=False)
    for ax, (key, name, _) in zip(axes, series):
        d = df[df.group == key].sort_values("year").copy()
        d["comp_pid_asplenia"] = d.comp_pid + d.comp_asplenia
        ys = [d[f"comp_{c}"] / 1e6 for c, _ in comps]
        ax.stackplot(d.year, ys, colors=PALETTE[:len(comps)], edgecolor="white", linewidth=0.8,
                     labels=[lab for _, lab in comps])
        ax.plot(d.year, d.central / 1e6, color="#191919", lw=1.2, ls="--", label="Total (central)")
        ax.set_title(name, loc="left", fontsize=11.5)
        ax.set_xlim(2000, 2024)
        ax.grid(axis="y", color="#e5e5e5", lw=0.8)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.set_ylabel("Millions (central estimate)", color="#666666")
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h[::-1], lab[::-1], loc="center right", frameon=False, fontsize=9)
    fig.suptitle("What drives each line: components of the main estimate (deduplicated)", x=0.06, ha="left", fontsize=13)
    fig.subplots_adjust(right=0.8, wspace=0.18)
    fig.savefig(OUT / "components.png", dpi=200)
    plt.close(fig)

    # interactive HTML
    import plotly.graph_objects as go
    figp = go.Figure()
    for key, name, col in series:
        d = df[df.group == key].sort_values("year")
        rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
        figp.add_trace(go.Scatter(x=list(d.year) + list(d.year[::-1]),
                                  y=list(d.high / 1e6) + list(d.low[::-1] / 1e6), fill="toself",
                                  fillcolor=f"rgba{rgb + (0.15,)}", line=dict(width=0), hoverinfo="skip",
                                  showlegend=False))
        figp.add_trace(go.Scatter(x=d.year, y=d.central / 1e6, name=name, line=dict(color=col, width=2),
                                  customdata=np.c_[d.low / 1e6, d.high / 1e6],
                                  hovertemplate="%{y:.1f}M (95% UI %{customdata[0]:.1f}-%{customdata[1]:.1f})"))
    figp.update_layout(template="simple_white", hovermode="x unified", height=560,
                       title=dict(text="Estimated number of immunocompromised people, 2000-2024", x=0.01),
                       yaxis=dict(title="Millions", rangemode="tozero", gridcolor="#e5e5e5", showgrid=True),
                       legend=dict(orientation="h", y=1.06, x=0), margin=dict(b=40))
    tbl = df[df.group.isin(["HIC", "LMIC"])].pivot(index="year", columns="group", values=["central", "low", "high"])
    rows = "".join(f"<tr><td>{y}</td>" + "".join(
        f"<td>{tbl.loc[y, ('central', g)] / 1e6:.1f} ({tbl.loc[y, ('low', g)] / 1e6:.1f}-{tbl.loc[y, ('high', g)] / 1e6:.1f})</td>"
        for g in ("HIC", "LMIC")) + "</tr>" for y in tbl.index)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Immunocompromised people by income group</title>
<style>body{{font-family:system-ui,sans-serif;max-width:1000px;margin:24px auto;color:#191919}}
.foot{{color:#666;font-size:12px;line-height:1.5}} table{{border-collapse:collapse;font-size:13px;margin-top:16px}}
td,th{{padding:3px 10px;border-bottom:1px solid #eee;text-align:right}} details{{margin-top:12px}}</style></head><body>
{figp.to_html(full_html=False, include_plotlyjs="cdn")}
<p class="foot">{FOOTNOTE}</p>
<details><summary>Table view (millions, central and 95% interval)</summary><table>
<tr><th>Year</th><th>High income</th><th>Low &amp; middle income</th></tr>{rows}</table></details>
</body></html>"""
    (OUT / "chart.html").write_text(html)


def write_sources():
    frames = []
    for f in sorted((ROOT / "research").glob("sources_*.csv")):
        try:
            d = pd.read_csv(f, comment=None)
        except Exception:  # noqa: BLE001
            d = pd.read_csv(f, engine="python", on_bad_lines="skip")
        d.columns = [c.strip().lower() for c in d.columns]
        d["topic"] = f.stem.replace("sources_", "")
        frames.append(d)
    s = pd.concat(frames, ignore_index=True)
    keep = ["topic", "url", "title", "access_date", "what_taken", "status"]
    s = s[[c for c in keep if c in s.columns]]
    s.to_csv(ROOT / "sources.csv", index=False)


# --------------------------------------------------------------------------- static site (docs/)


def make_site(df, td, checks, sens):
    """Write docs/index.html (self-contained data, Plotly from CDN) plus downloadable files; GitHub Pages-ready."""
    import datetime
    import json
    import shutil
    import markdown
    docs = ROOT / "docs"
    (docs / "data").mkdir(parents=True, exist_ok=True)

    def col(d, c):
        return [None if pd.isna(v) else float(v) for v in d[c]] if c in d else None

    groups = {}
    for g in GROUP_SETS:
        d = df[df.group == g].sort_values("year")
        groups[g] = {
            "central": col(d, "central"), "low": col(d, "low"), "high": col(d, "high"),
            "ys": col(d, "var_year_specific_classification"), "pop": col(d, "population"),
            "var": {"all_plhiv": {"c": col(d, "var_all_plhiv"), "l": col(d, "var_all_plhiv_low"),
                                  "h": col(d, "var_all_plhiv_high")},
                    "diabetes": col(d, "var_plus_diabetes"), "wasting": col(d, "var_plus_severe_wasting"),
                    "dialysis": col(d, "var_plus_dialysis"), "sickle": col(d, "var_plus_sickle_cell")},
            "comp": {c: {"c": col(d, f"comp_{c}"), "l": col(d, f"comp_{c}_low"), "h": col(d, f"comp_{c}_high")}
                     for c in MAIN_COMPONENTS},
        }
    h = df[df.group == "HIC"].sort_values("year")
    ad = h["adults18"].values
    A = td["anchors"].copy()
    data = {
        "years": [int(y) for y in YEARS],
        "built": datetime.date.today().isoformat(),
        "footnote": FOOTNOTE,
        "components": [[c, COMPONENT_LABELS[c]] for c in MAIN_COMPONENTS],
        "groups": groups,
        "topdown": {"bu": list(h.central.values / ad), "bu_low": list(h.low.values / ad),
                    "bu_high": list(h.high.values / ad), "td": list(h.topdown_central.values / ad),
                    "td_low": list(h.topdown_low.values / ad), "td_high": list(h.topdown_high.values / ad)},
        "anchors": json.loads(A[["study", "year", "prevalence", "core", "geo", "age", "note"]].to_json(orient="records")),
        "checks": json.loads(checks.to_json(orient="records")),
        "sens": {g: json.loads(sens[sens.group == g].head(8)[["parameter", "spearman_r", "r2"]]
                               .to_json(orient="records")) for g in ("HIC", "LMIC")},
    }
    methods = markdown.markdown((ROOT / "METHODS.md").read_text(), extensions=["tables", "fenced_code"])
    methods = methods.replace("<h1>", "<h3>").replace("</h1>", "</h3>")
    html = (ROOT / "site" / "template.html").read_text()
    html = html.replace("__DATA__", json.dumps(data, allow_nan=False).replace("</", "<\\/"))
    html = html.replace("__METHODS__", methods)
    (docs / "index.html").write_text(html)
    (docs / ".nojekyll").write_text("")
    for f in ("immunocompromised_by_income.csv", "sanity_checks.csv", "sensitivity_ranking.csv",
              "flags_country_year.csv", "chart.png", "components.png"):
        shutil.copy2(OUT / f, docs / "data" / f)
    shutil.copy2(ROOT / "sources.csv", docs / "data" / "sources.csv")
    shutil.copy2(ROOT / "params.yaml", docs / "data" / "params.yaml")


if __name__ == "__main__":
    main()
