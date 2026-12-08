"""Step 2. External (inter-firm) hypothesis test on 187 synthetic-media detection peers.

Course form  Y = b0 + b1 X + b2 M + b3 (X x M) + controls
  X  scope, number of Tracxn business segments (breadth, a proxy for building more of the stack)
  M  genai, founded 2022 or later (Loti's cohort)
  controls  age, US, India
Robust (HC1) standard errors on every OLS model.

Outputs  outputs/tables/*.csv and outputs/metrics.json (regression block)
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
T = ROOT / "outputs/tables"
T.mkdir(parents=True, exist_ok=True)

a = pd.read_csv(P / "sample_A_employees.csv")
b = pd.read_csv(P / "sample_B_funding.csv")
c = pd.read_csv(P / "sample_C_survival.csv")
full = pd.read_csv(P / "peers_clean.csv")

models = {
    "A1_log_employees_main":        ("ols",   "lemp ~ scope + age + us + india", a),
    "A2_log_employees_interaction": ("ols",   "lemp ~ scope * genai + age + us + india", a),
    "A3_log_employees_robust":      ("ols",   "lemp ~ scope * genai + age + us + india + deepfake", a),
    "B1_log_funding_main":          ("ols",   "lfund ~ scope + age + us + india", b),
    "B2_log_funding_interaction":   ("ols",   "lfund ~ scope * genai + age + us + india", b),
    "B3_log_funding_robust":        ("ols",   "lfund ~ scope * genai + age + us + india + deepfake", b),
    "B4_funded_logit":              ("logit", "funded ~ scope * genai + age + us", b),
    "C1_survival_logit":            ("logit", "alive ~ scope + age + us", c),
}

rows, fits = [], {}
for name, (kind, formula, d) in models.items():
    if kind == "ols":
        m = smf.ols(formula, d).fit(cov_type="HC1")
        fit = {"n": int(m.nobs), "r2": round(m.rsquared, 3), "adj_r2": round(m.rsquared_adj, 3),
               "f_p": round(float(m.f_pvalue), 4)}
    else:
        m = smf.logit(formula, d).fit(disp=0)
        fit = {"n": int(m.nobs), "pseudo_r2": round(m.prsquared, 3), "llr_p": round(float(m.llr_pvalue), 4)}
    ci = m.conf_int()
    for term in m.params.index:
        rows.append({"model": name, "type": kind, "formula": formula, "term": term,
                     "coef": round(m.params[term], 4), "se": round(m.bse[term], 4),
                     "z": round(m.tvalues[term], 3), "p": round(m.pvalues[term], 4),
                     "ci_low": round(ci.loc[term, 0], 4), "ci_high": round(ci.loc[term, 1], 4)})
    fits[name] = {"formula": formula, "type": kind, **fit}
    print(f"== {name}  {fit}")
    print(m.summary2().tables[1].round(3).to_string(), "\n")

coef = pd.DataFrame(rows)
coef.to_csv(T / "regression_coefficients.csv", index=False)
pd.DataFrame(fits).T.to_csv(T / "regression_fit.csv")


def simple_slope(model_name, d, formula):
    """Effect of scope for older firms (b1) and for GenAI-era firms (b1 + b3), with 95% CI."""
    m = smf.ols(formula, d).fit(cov_type="HC1")
    b1, b3 = m.params["scope"], m.params["scope:genai"]
    V = m.cov_params()
    var = V.loc["scope", "scope"] + V.loc["scope:genai", "scope:genai"] + 2 * V.loc["scope", "scope:genai"]
    se = np.sqrt(var)
    return {"model": model_name,
            "older_slope": round(b1, 3), "older_p": round(m.pvalues["scope"], 4),
            "genai_slope": round(b1 + b3, 3), "genai_se": round(se, 3),
            "genai_ci_low": round(b1 + b3 - 1.96 * se, 3), "genai_ci_high": round(b1 + b3 + 1.96 * se, 3),
            "interaction": round(b3, 3), "interaction_p": round(m.pvalues["scope:genai"], 4)}


slopes = pd.DataFrame([
    simple_slope("log_funding", b, models["B2_log_funding_interaction"][1]),
    simple_slope("log_employees", a, models["A2_log_employees_interaction"][1]),
])
slopes.to_csv(T / "simple_slopes.csv", index=False)
print(slopes.to_string(), "\n")

# Descriptives
desc = []
for nm, d, cols in [("A", a, ["employees_n", "scope", "age"]), ("B", b, ["fund0", "scope", "age"]),
                    ("C", c, ["scope", "age", "alive"])]:
    s = d[cols].describe().T.round(2)
    s.insert(0, "sample", nm)
    desc.append(s)
desc = pd.concat(desc)
desc.to_csv(T / "descriptives.csv")

# Funded share by scope bucket and era (Figure 15)
b["bucket"] = pd.cut(b.scope, [0, 1, 3, 99], labels=["1 segment", "2 to 3 segments", "4 or more segments"])
b["era"] = np.where(b.genai == 1, "Founded 2022 or later", "Founded before 2022")
share = (b.groupby(["era", "bucket"], observed=True)
          .agg(n=("funded", "size"), funded_share=("funded", "mean"), mean_scope=("scope", "mean"))
          .round(3).reset_index())
share.to_csv(T / "funded_share_by_scope.csv", index=False)
print(share.to_string(), "\n")

# Scope distribution, era means and the 2x2 view
scope_hist = full.groupby("scope").size().rename("firms").reset_index()
scope_hist.to_csv(T / "scope_distribution.csv", index=False)
era = (a.assign(era=np.where(a.genai == 1, "GenAI era", "Older"))
         .groupby("era").agg(n=("scope", "size"), mean_scope=("scope", "mean"),
                              median_employees=("employees_n", "median")).round(2).reset_index())
era.to_csv(T / "era_comparison.csv", index=False)

# Points for the scatter plots on the page
a[["firm_id", "scope", "lemp", "genai", "employees_n"]].to_csv(T / "scatter_employees.csv", index=False)
b[["firm_id", "scope", "lfund", "genai", "funded"]].to_csv(T / "scatter_funding.csv", index=False)

country = full.country.replace("", "Not stated").value_counts().rename_axis("country").reset_index(name="firms")
stage = full.stage.value_counts().rename_axis("stage").reset_index(name="firms")
country.to_csv(T / "peer_countries.csv", index=False)
stage.to_csv(T / "peer_stages.csv", index=False)

metrics_path = ROOT / "outputs/metrics.json"
metrics = json.loads(metrics_path.read_text()) if metrics_path.exists() else {}
metrics["regression"] = {
    "samples": {"raw": len(full), "A_employees": len(a), "B_funding": len(b), "C_survival": len(c),
                "funding_disclosed": int(b.funding_usd.notna().sum())},
    "fit": fits,
    "coefficients": coef.to_dict(orient="records"),
    "simple_slopes": slopes.to_dict(orient="records"),
    "funded_share": share.astype({"bucket": str}).to_dict(orient="records"),
    "scope_distribution": scope_hist.to_dict(orient="records"),
    "era": era.to_dict(orient="records"),
    "countries": country.to_dict(orient="records"),
    "stages": stage.to_dict(orient="records"),
    "scatter_employees": a[["scope", "lemp", "genai"]].round(3).values.tolist(),
    "scatter_funding": b[["scope", "lfund", "genai"]].round(3).values.tolist(),
}
metrics_path.write_text(json.dumps(metrics, indent=1, default=float))
print("metrics written")
