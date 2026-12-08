"""Step 1. Clean the anonymised Tracxn peer export into model-ready samples.

Input   data/raw/tracxn_synthetic_media_detection_anonymised.csv  (187 firms, Tracxn 2026b)
Output  data/processed/peers_clean.csv, sample_A_employees.csv,
        sample_B_funding.csv, sample_C_survival.csv
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/tracxn_synthetic_media_detection_anonymised.csv"
OUT = ROOT / "data/processed"
OUT.mkdir(parents=True, exist_ok=True)


def to_number(s):
    """Tracxn strings such as 1.55M, 376 or the band '1 - 10' become numbers."""
    if pd.isna(s):
        return np.nan
    s = str(s).strip()
    if s in ("-", ""):
        return np.nan
    if " - " in s:
        a, b = s.split(" - ")
        return (float(a) + float(b)) / 2
    mult = {"K": 1e3, "M": 1e6, "B": 1e9}
    if s[-1] in mult:
        return float(s[:-1]) * mult[s[-1]]
    return float(s)


df = pd.read_csv(RAW, dtype=str, keep_default_na=False)
df["funding_usd"] = df.total_funding.map(to_number)
df["employees_n"] = df.employees.map(to_number)
df["founded"] = pd.to_numeric(df.founded, errors="coerce")
df["scope"] = df.scope_segments.astype(int)          # X, number of Tracxn business segments
df["age"] = 2026 - df.founded                         # control
df["genai"] = (df.founded >= 2022).astype(int)        # moderator, founded in the GenAI era like Loti
df["us"] = (df.country == "US").astype(int)           # control
df["india"] = (df.country == "India").astype(int)     # control
df["deepfake"] = df.primary_segment.str.contains("Deepfake|Audio Deep").astype(int)
df["funded"] = (df.stage != "UF").astype(int)
df["alive"] = (df.stage != "Deadpooled").astype(int)
df.to_csv(OUT / "peers_clean.csv", index=False)

# Sample A, firm size. Active firms with employee count and founding year
a = df[(df.stage != "Deadpooled") & df.employees_n.notna() & df.founded.notna()].copy()
a["lemp"] = np.log(a.employees_n)
a.to_csv(OUT / "sample_A_employees.csv", index=False)

# Sample B, funding. Unfunded firms count as 0, firms with undisclosed amounts are dropped
b = df[(df.stage != "Deadpooled") & df.founded.notna()].copy()
b = b[(b.stage == "UF") | b.funding_usd.notna()]
b["fund0"] = b.funding_usd.fillna(0)
b["lfund"] = np.log1p(b.fund0)
b.to_csv(OUT / "sample_B_funding.csv", index=False)

# Sample C, survival. Every firm with a founding year
c = df[df.founded.notna()].copy()
c.to_csv(OUT / "sample_C_survival.csv", index=False)

print(f"raw {len(df)} | A {len(a)} | B {len(b)} | C {len(c)}")
