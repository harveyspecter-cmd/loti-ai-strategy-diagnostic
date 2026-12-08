"""Step 4. Static figures (PNG) for the README and report. The web page draws live charts from metrics.json."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
F = ROOT / "outputs/figures"
F.mkdir(parents=True, exist_ok=True)
m = json.loads((ROOT / "outputs/metrics.json").read_text())
T = ROOT / "outputs/tables"

NAVY, BLUE, TEAL, ORANGE, GREY, RED = "#0b1220", "#2a78d6", "#1baf7a", "#eb6834", "#94a3b8", "#e34948"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 12})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(F / name, dpi=180)
    plt.close(fig)


# F01 coefficient forest, interaction models
coef = pd.read_csv(T / "regression_coefficients.csv")
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
for ax, (mod, title) in zip(axes, [("B2_log_funding_interaction", "Log funding, n = 128"),
                                   ("A2_log_employees_interaction", "Log employees, n = 105")]):
    d = coef[(coef.model == mod) & (coef.term != "Intercept")].iloc[::-1]
    y = np.arange(len(d))
    col = [ORANGE if p < 0.05 else GREY for p in d.p]
    ax.hlines(y, d.ci_low, d.ci_high, color=col, lw=3, alpha=.6)
    ax.scatter(d.coef, y, color=col, zorder=3, s=40)
    ax.axvline(0, color=NAVY, lw=1)
    ax.set_yticks(y, d.term)
    ax.set_title(title)
    ax.set_xlabel("coefficient with 95% CI (HC1)")
save(fig, "F01_coefficients.png")

# F02 simple slopes
s = pd.read_csv(T / "simple_slopes.csv")
fig, ax = plt.subplots(figsize=(7, 3.6))
for i, r in s.iterrows():
    ax.bar(i * 3, r.older_slope, color=GREY, width=.9, label="Older firms" if i == 0 else None)
    ax.bar(i * 3 + 1, r.genai_slope, color=BLUE, width=.9, label="GenAI-era firms" if i == 0 else None)
    ax.errorbar(i * 3 + 1, r.genai_slope, yerr=1.96 * r.genai_se, color=NAVY, capsize=4)
ax.set_xticks([0.5, 3.5], ["Log funding", "Log employees"])
ax.axhline(0, color=NAVY, lw=1)
ax.set_title("Return to one more segment, by founding era")
ax.legend(frameon=False)
save(fig, "F02_simple_slopes.png")

# F03 funded share
sh = pd.read_csv(T / "funded_share_by_scope.csv")
fig, ax = plt.subplots(figsize=(7, 3.6))
buckets = ["1 segment", "2 to 3 segments", "4 or more segments"]
for j, (era, c) in enumerate([("Founded before 2022", GREY), ("Founded 2022 or later", BLUE)]):
    d = sh[sh.era == era].set_index("bucket").loc[buckets]
    x = np.arange(3) + (j - .5) * .38
    ax.bar(x, d.funded_share * 100, width=.36, color=c, label=era)
    for xi, v, n in zip(x, d.funded_share, d.n):
        ax.text(xi, v * 100 + 1.5, f"{v*100:.0f}%\nn {n}", ha="center", fontsize=8)
ax.set_xticks(range(3), buckets)
ax.set_ylabel("% with institutional funding")
ax.set_ylim(0, 75)
ax.set_title("Broader firms are funded more often")
ax.legend(frameon=False)
save(fig, "F03_funded_share.png")

# F04 breakeven
be = pd.read_csv(T / "breakeven_grid.csv")
fig, ax = plt.subplots(figsize=(7, 3.6))
for (k, d), a in zip(be.groupby("fixed_cost", sort=False), [.45, .7, 1]):
    ax.plot(d.price_usd / 1000, d.clients_needed, marker="o", color=BLUE, alpha=a, label=f"${d.fixed_cost_usd.iloc[0]/1e6:.0f}M fixed")
ax.axvline(48, ls="--", color=ORANGE)
ax.set_xlabel("annual price per client, $K")
ax.set_ylabel("clients to break even")
ax.set_title("At $48K Loti needs about 170 to 250 clients")
ax.legend(frameon=False)
save(fig, "F04_breakeven.png")

# F05 headcount
hc = pd.DataFrame(m["internal"]["headcount"])
hc["date"] = pd.to_datetime(hc.date)
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.plot(hc.date, hc.employees, marker="o", color=BLUE)
for l in ["2026-04-30", "2026-11-20"]:
    ax.axvline(pd.Timestamp(l), ls="--", color=GREY)
ax.set_title("Headcount doubled, then fell as two products launched")
save(fig, "F05_headcount.png")

# F06 platforms and Kling
fig, axes = plt.subplots(1, 2, figsize=(11, 3.4))
p = pd.DataFrame(m["open_data"]["platforms"]).iloc[:3]
axes[0].barh(p.platform, p.takedown_success_pct, color=[ORANGE, GREY, GREY])
axes[0].axvline(95, ls="--", color=NAVY)
axes[0].set_title("Takedown success by platform, %")
k = pd.DataFrame(m["open_data"]["kling"])
axes[1].bar(k.date.str[:7], k.arr_usd_m, color=[GREY, GREY, BLUE])
axes[1].set_title("Kling ARR, $M")
save(fig, "F06_platforms_kling.png")

# F07 scatter
sc = pd.read_csv(T / "scatter_funding.csv")
fig, ax = plt.subplots(figsize=(7, 3.6))
rng = np.random.default_rng(1)
for g, c, lbl in [(0, GREY, "Older"), (1, BLUE, "GenAI era")]:
    d = sc[sc.genai == g]
    ax.scatter(d.scope + rng.uniform(-.15, .15, len(d)), d.lfund, color=c, alpha=.6, s=18, label=lbl)
    z = np.polyfit(d.scope, d.lfund, 1)
    xs = np.linspace(1, 8, 20)
    ax.plot(xs, np.polyval(z, xs), color=c, lw=2)
ax.set_xlabel("scope, Tracxn segments")
ax.set_ylabel("log(1 + funding)")
ax.set_title("Funding rises with scope for older firms, much less for young ones")
ax.legend(frameon=False)
save(fig, "F07_scatter_funding.png")
print("figures:", sorted(x.name for x in F.glob("*.png")))
