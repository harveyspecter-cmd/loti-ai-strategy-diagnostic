"""Step 3. Internal (intra-firm) tests that are possible without Loti's own dataset.

  C1  evidence scoring of H1 to H5
  C2  transaction cost (make-or-buy) check
  C3  breakeven sizing of the decision rule
  C4  resource check for H5 (headcount)
  C5  predicted interaction for H1 (conceptual simulation)
  C6  regression specifications Loti can run once it records the data
Plus the open-data series used on the page.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "data/secondary"
T = ROOT / "outputs/tables"
T.mkdir(parents=True, exist_ok=True)
mpath = ROOT / "outputs/metrics.json"
metrics = json.loads(mpath.read_text()) if mpath.exists() else {}

# ---------- C3 breakeven, clients needed = fixed cost / (price x (1 - variable share)) ----------
VAR_SHARE = 0.01                                   # about 99 percent of costs are fixed (interview)
prices = [24_000, 36_000, 48_000, 60_000, 72_000]  # Vermillio $4,000 a month = $48,000 a year (Axios 2025)
fixed = {"low": 8e6, "mid": 10e6, "high": 12e6}    # assumed annual fixed cost levels
be = pd.DataFrame([{"price_usd": p, "fixed_cost": k, "fixed_cost_usd": f,
                    "clients_needed": round(f / (p * (1 - VAR_SHARE)), 1)}
                   for k, f in fixed.items() for p in prices])
be.to_csv(T / "breakeven_grid.csv", index=False)
at48 = be[be.price_usd == 48_000].clients_needed
print("Breakeven at $48K:", at48.round().tolist())

# Licensing revenue sizing on Kling volume
KLING_VIDEOS = 600e6
lic = pd.DataFrame([{"attach_rate_pct": r, "fee_usd": fee,
                     "revenue_usd_m": round(KLING_VIDEOS * r / 100 * fee / 1e6, 2)}
                    for r in [0.1, 0.25, 0.5, 1.0] for fee in [0.5, 1.0, 2.0]])
lic.to_csv(T / "licensing_sizing.csv", index=False)

# ---------- C4 headcount ----------
hc = pd.read_csv(S / "loti_headcount.csv")
peak = hc.loc[hc.employees.idxmax()]
last = hc.iloc[-1]
hc_drop = round((peak.employees - last.employees) / peak.employees * 100, 1)
growth = round(peak.employees / hc.employees.iloc[0], 2)

# ---------- open-data series ----------
kl = pd.read_csv(S / "kling_arr.csv")
kling_mult = round(kl.arr_usd_m.iloc[-1] / kl.arr_usd_m.iloc[0], 1)
plat = pd.read_csv(S / "platform_takedown_rates.csv")
fund = pd.read_csv(S / "loti_funding_rounds.csv")
rev = pd.read_csv(S / "revenue_estimates.csv")
claims = pd.read_csv(S / "claim_verification.csv")
events = pd.read_csv(S / "timeline_events.csv")

# ---------- C1 evidence scores ----------
ev = pd.read_csv(S / "hypotheses_evidence.csv")

# ---------- C2 transaction cost logic ----------
tce = pd.DataFrame([
    {"factor": "Asset specificity", "rights_layer": "High, unique consented data and trust", "generation": "Low, many capable models"},
    {"factor": "Frequency", "rights_layer": "High, every prompt", "generation": "High, every prompt"},
    {"factor": "Uncertainty", "rights_layer": "High, law still forming", "generation": "High, models change fast"},
    {"factor": "Implication", "rights_layer": "Make, keep in-house", "generation": "Buy, partner"},
])
tce.to_csv(T / "make_or_buy.csv", index=False)
tce_score = {"rights_layer": {"specificity": 3, "frequency": 3, "uncertainty": 3},
             "generation": {"specificity": 1, "frequency": 3, "uncertainty": 3}}

# ---------- C5 predicted interaction, H1 (illustrative, not data) ----------
# calls = b0 + b1 X + b2 M + b3 X*M, X = live integration, M = approval rule in force
b0, b1, b2, b3 = 20, 40, 10, 50
inter = pd.DataFrame([{"integration": x, "rule": m, "calls_index": b0 + b1 * x + b2 * m + b3 * x * m}
                      for m in (0, 1) for x in (0, 1)])
inter.to_csv(T / "h1_predicted_interaction.csv", index=False)

# ---------- C6 specifications ----------
spec = pd.DataFrame([
    {"h": "H1", "unit": "Partner-month", "y": "Daily verification calls", "x": "Live integration", "m": "Approval rule", "controls": "Partner size, months since launch", "supports_if": "b1 and b3 positive"},
    {"h": "H2", "unit": "Client, logit", "y": "Opt-in", "x": "Tier B", "m": "India", "controls": "Months as client, agency", "supports_if": "b1 positive"},
    {"h": "H3", "unit": "Client-month", "y": "Opt-in", "x": "Months on Watchtower", "m": "Viral incident", "controls": "Tier, country", "supports_if": "b1 positive"},
    {"h": "H4", "unit": "Randomised pilot", "y": "Paid generations", "x": "Pilot access", "m": "Uses partner tool", "controls": "Advertiser size, category", "supports_if": "b1 positive, revenue covers cost"},
    {"h": "H5", "unit": "Month", "y": "Takedown success", "x": "Engineer-weeks on POCs", "m": "Runway", "controls": "Scan volume, platform mix", "supports_if": "b1 not negative"},
])
spec.to_csv(T / "internal_regression_specs.csv", index=False)

moderators = [
    ["Third-party approval rules (US takedown laws, India 3-hour rule)", "Strengthens H1", "New rules, court orders won"],
    ["Partner size", "Weakens H1 for the largest platforms", "Calls per partner by size"],
    ["Pace of model releases", "Weakens H4", "Major launches per quarter"],
    ["Competing licensing tools (Vermillio, ByteDance)", "Weakens H1 if partners build their own", "Partner churn, competitor deals"],
    ["Viral deepfake incidents", "Strengthens H2 and H3", "Inbound leads after incidents"],
    ["Funding runway", "Weakens H5 as runway shortens", "Months of runway"],
    ["Geography", "Strengthens H2 in India", "Opt-in by country"],
]

metrics["internal"] = {
    "breakeven": be.to_dict(orient="records"),
    "breakeven_at_48k": at48.round().astype(int).tolist(),
    "variable_share": VAR_SHARE,
    "licensing_sizing": lic.to_dict(orient="records"),
    "headcount": hc.to_dict(orient="records"),
    "headcount_peak": int(peak.employees), "headcount_last": int(last.employees),
    "headcount_drop_pct": hc_drop, "headcount_growth_x": growth,
    "evidence": ev.to_dict(orient="records"),
    "tce": tce.to_dict(orient="records"), "tce_score": tce_score,
    "h1_interaction": inter.to_dict(orient="records"),
    "specs": spec.to_dict(orient="records"),
    "moderators": moderators,
}
metrics["open_data"] = {
    "kling": kl.to_dict(orient="records"), "kling_multiple": kling_mult,
    "platforms": plat.to_dict(orient="records"),
    "funding": fund.to_dict(orient="records"), "funding_total_usd": float(fund.amount_usd.sum()),
    "revenue": rev.to_dict(orient="records"),
    "claims": claims.to_dict(orient="records"),
    "timeline": events.to_dict(orient="records"),
}
mpath.write_text(json.dumps(metrics, indent=1, default=float))
print("headcount drop", hc_drop, "% | Kling x", kling_mult, "| total funding", fund.amount_usd.sum())
