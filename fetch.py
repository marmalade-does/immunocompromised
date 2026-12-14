"""Download raw data used by build.py into data/raw/ (unmodified API responses).

Run: uv run python -I fetch.py   (re-downloads only files that are missing)
Literature-derived files (PDFs, registry tables) are saved by hand/agents under
data/raw/<topic>/ and documented in sources.csv.
"""
import json
import pathlib
import sys
import time

import requests

ROOT = pathlib.Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
UA = {"User-Agent": "research-pipeline/1.0"}

WB_INDICATORS = ["SP.POP.TOTL", "SP.POP.65UP.TO", "SP.POP.0014.TO", "SP.POP.1564.TO",
                 "SH.STA.DIAB.ZS", "SH.SVR.WAST.ZS", "SH.STA.WAST.ZS", "SH.DYN.AIDS.ZS",
                 "SH.HIV.ARTC.ZS", "SP.POP.0014.TO"]
AGES = ["0004", "0509", "1014", "1519", "2024", "2529", "3034", "3539", "4044", "4549",
        "5054", "5559", "6064", "6569", "7074", "7579", "80UP"]
WB_INDICATORS += [f"SP.POP.{a}.{s}" for a in AGES for s in ("MA", "FE")]

GHO_INDICATORS = ["HIV_0000000001", "HIV_ARTCOVERAGE", "HIV_VIRALLOADSUPPRESSED",
                  "HIV_VIRALLOADSUPPRESSEDART", "HIV_0000000006"]

FILES = {
    "worldbank/OGHIST.xlsx": "https://databankfiles.worldbank.org/public/ddpext_download/site-content/OGHIST.xlsx",
    "worldbank/CLASS.xlsx": "https://databankfiles.worldbank.org/public/ddpext_download/site-content/CLASS.xlsx",
    "worldbank/countries.json": "https://api.worldbank.org/v2/country?format=json&per_page=400",
}


def get(url, dest, binary=False):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return
    for attempt in range(4):
        try:
            r = requests.get(url, headers=UA, timeout=120)
            r.raise_for_status()
            dest.write_bytes(r.content)
            print("ok", dest.relative_to(ROOT))
            return
        except Exception as e:  # noqa: BLE001
            print("retry", url, e, file=sys.stderr)
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"failed {url}")


def main():
    for rel, url in FILES.items():
        get(url, RAW / rel)
    for ind in dict.fromkeys(WB_INDICATORS):
        url = (f"https://api.worldbank.org/v2/country/all/indicator/{ind}"
               "?format=json&date=1995:2024&per_page=20000")
        get(url, RAW / "worldbank" / f"wdi_{ind}.json")
    for ind in GHO_INDICATORS:
        get(f"https://ghoapi.azureedge.net/api/{ind}", RAW / "who_gho" / f"{ind}.json")
    get("https://ghoapi.azureedge.net/api/DIMENSION/COUNTRY/DimensionValues",
        RAW / "who_gho" / "countries.json")


if __name__ == "__main__":
    main()
