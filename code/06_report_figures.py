"""Step 6. Rebuild every report figure in the document's own theme.

Diagrams become native Word tables (editable text, cover navy palette).
Data charts are redrawn with matplotlib in the report font and palette.
Input and output  report/Loti_AI_MSME_Strategy_Diagnostic.docx
"""
from pathlib import Path
import copy, io, json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "report/Loti_AI_MSME_Strategy_Diagnostic.docx"
M = json.loads((ROOT / "outputs/metrics.json").read_text())
T = ROOT / "outputs/tables"
NAVY, MID, LIGHT, PALE, GREY, INK = "002060", "1F4E9A", "DCE4F2", "F2F5FA", "7F8BA0", "1A1A2E"
SITE = "https://harveyspecter-cmd.github.io/loti-ai-strategy-diagnostic/"

# ---------------- matplotlib theme ----------------
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#7F8BA0", "axes.labelcolor": "#1A1A2E",
                     "xtick.color": "#333A4D", "ytick.color": "#333A4D", "axes.titleweight": "bold",
                     "axes.titlesize": 12.5, "axes.titlecolor": "#002060", "axes.grid": True,
                     "grid.color": "#E3E8F2", "grid.linewidth": .8, "axes.axisbelow": True})
C_N, C_M, C_L, C_G = "#002060", "#1F4E9A", "#8EA9DB", "#A6AEBF"


def png(fig):
    b = io.BytesIO(); fig.tight_layout(); fig.savefig(b, dpi=220, format="png"); plt.close(fig); b.seek(0); return b


def ch_timeline():
    ev = pd.DataFrame(M["open_data"]["timeline"])
    pos = lambda d: int(d[:4]) + (int(d[5:7]) - 1) / 12 + .04 if len(d) > 4 else int(d) + .5
    fig, ax = plt.subplots(figsize=(10, 3.4))
    lanes = {"Funding": 2, "Partners": 1, "Products": 0}
    for ln, y in lanes.items():
        ax.hlines(y, 2022, 2027, color=C_L, lw=2)
        e = ev[ev.lane == ln].reset_index(drop=True)
        for i, r in e.iterrows():
            x = pos(str(r.date)); up = i % 2 == 0
            ax.plot(x, y, "D", ms=8, color=C_N if "Interchange" in r.event else C_M)
            ax.text(x, y + (.22 if up else -.3), r.event, ha="center", fontsize=8.6, color="#1A1A2E")
    ax.set_yticks(list(lanes.values()), list(lanes.keys()), fontweight="bold", color=C_N)
    ax.set_xlim(2021.9, 2027.1); ax.set_ylim(-.6, 2.6); ax.grid(axis="y", visible=False)
    ax.set_xticks(range(2022, 2028)); ax.spines["left"].set_visible(False)
    ax.set_title("From a consumer tool to celebrities, then to licensing", loc="left")
    return png(fig)


def ch_platforms():
    p = pd.DataFrame(M["open_data"]["platforms"])
    fig, ax = plt.subplots(figsize=(8, 2.8))
    cols = [C_N, C_L, C_L, C_M]
    ax.barh(p.platform[::-1], p.takedown_success_pct[::-1], color=cols[::-1], height=.6)
    for i, v in enumerate(p.takedown_success_pct[::-1]):
        ax.text(v + 1, i, f"{v}%", va="center", fontsize=10, color=INK and "#1A1A2E")
    ax.set_xlim(0, 110); ax.set_xlabel("share of takedown requests removed, %")
    ax.set_title("Instagram removes about half of Loti's requests, Pinterest almost all", loc="left")
    return png(fig)


def ch_kling():
    k = pd.DataFrame(M["open_data"]["kling"])
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.bar(["Mar 2025", "Dec 2025", "Mar 2026"], k.arr_usd_m, color=[C_L, C_M, C_N], width=.55)
    for i, v in enumerate(k.arr_usd_m): ax.text(i, v + 12, f"${v}M", ha="center", fontweight="bold", color=C_N)
    ax.set_ylabel("annual run rate, $M"); ax.set_ylim(0, 580)
    ax.set_title("Kling's revenue run rate grew five times in a year", loc="left")
    return png(fig)


def ch_breakeven():
    be = pd.read_csv(T / "breakeven_grid.csv")
    fig, ax = plt.subplots(figsize=(8, 3.4))
    for (k, d), c in zip(be.groupby("fixed_cost", sort=False), [C_L, C_M, C_N]):
        ax.plot(d.price_usd / 1000, d.clients_needed, "-o", color=c, lw=2, ms=4, label=f"${d.fixed_cost_usd.iloc[0]/1e6:.0f}M fixed cost")
        v = d[d.price_usd == 48000].clients_needed.iloc[0]
        ax.annotate(f"{v:.0f} clients", (48, v), xytext=(-62, {168: -14, 210: 2, 252: 12}[round(v)]), textcoords="offset points", fontweight="bold", color=c, fontsize=9,
                    bbox=dict(boxstyle="round,pad=.2", fc="white", ec="none"))
    ax.axvline(48, ls="--", color="#7F8BA0", lw=1); ax.text(49, 470, "Vermillio price, $48K", fontsize=9, color="#333A4D")
    ax.set_xlabel("annual price per client, $K"); ax.set_ylabel("paying clients to break even")
    ax.legend(frameon=False, fontsize=9, loc="upper right"); ax.set_ylim(0, 560); ax.set_title("At a $48K price Loti needs about 170 to 250 clients", loc="left")
    return png(fig)


def ch_headcount():
    h = pd.DataFrame(M["internal"]["headcount"]); h["date"] = pd.to_datetime(h.date)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.fill_between(h.date, h.employees, color=C_L, alpha=.35); ax.plot(h.date, h.employees, "-o", color=C_N, ms=4)
    for d, l, dy in [("2026-04-30", "Interchange launch", 18), ("2026-11-20", "Consumer app", 8)]:
        ax.axvline(pd.Timestamp(d), ls="--", color="#7F8BA0", lw=1); ax.text(pd.Timestamp(d) - pd.Timedelta(days=12), dy, l, ha="right", fontsize=9, color="#333A4D",
                                                                            bbox=dict(boxstyle="round,pad=.25", fc="white", ec="#C5D3E8"))
    for (_, r), dx in zip(h.iloc[[0, 1, 2, -1]].iterrows(), [0, 0, -40, 25]): ax.text(r.date + pd.Timedelta(days=dx), r.employees + 2.5, str(r.employees), ha="center", fontweight="bold", color=C_N)
    ax.set_ylim(0, 68); ax.set_xlim(pd.Timestamp("2024-02-01"), pd.Timestamp("2027-01-15")); ax.set_ylabel("employees")
    ax.set_title("The team doubled by 2026, then shrank as two products launched", loc="left")
    return png(fig)


def ch_interaction():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    f = lambda x, m: 20 + 40 * x + 10 * m + 50 * x * m
    ax.plot([0, 1], [f(0, 0), f(1, 0)], "-o", color=C_G, lw=2.5, label="No approval rule (M = 0)")
    ax.plot([0, 1], [f(0, 1), f(1, 1)], "-o", color=C_N, lw=2.5, label="Approval rule in force (M = 1)")
    ax.set_xticks([0, 1], ["No integration (X = 0)", "Integration (X = 1)"]); ax.set_ylabel("licensing volume index")
    ax.legend(frameon=False, fontsize=9); ax.set_title("Predicted pattern for H1, illustrative", loc="left")
    return png(fig)


def ch_funded():
    sh = pd.read_csv(T / "funded_share_by_scope.csv")
    b = ["1 segment", "2 to 3 segments", "4 or more segments"]
    fig, ax = plt.subplots(figsize=(8, 3.3)); x = np.arange(3)
    for j, (era, c) in enumerate([("Founded before 2022", C_G), ("Founded 2022 or later", C_N)]):
        d = sh[sh.era == era].set_index("bucket").loc[b]; xs = x + (j - .5) * .36
        ax.bar(xs, d.funded_share * 100, width=.34, color=c, label=era)
        for xi, v, n in zip(xs, d.funded_share, d.n): ax.text(xi, v * 100 + 1.5, f"{v*100:.0f}%\n({n} firms)", ha="center", fontsize=8.5)
    ax.set_xticks(x, ["1 Tracxn segment", "2 to 3 segments", "4 or more segments"]); ax.set_ylim(0, 75)
    ax.set_ylabel("% with institutional funding"); ax.legend(frameon=False, fontsize=9)
    ax.set_title("Broader firms are funded more often, young firms less often at every breadth", loc="left")
    return png(fig)


def ch_forest():
    co = pd.read_csv(T / "regression_coefficients.csv")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
    for ax, (m, t) in zip(axes, [("B2_log_funding_interaction", "Log funding, n = 128"), ("A2_log_employees_interaction", "Log employees, n = 105")]):
        d = co[(co.model == m) & (co.term != "Intercept")].iloc[::-1]; y = np.arange(len(d))
        c = [C_N if p < .05 else C_G for p in d.p]
        ax.hlines(y, d.ci_low, d.ci_high, color=c, lw=3); ax.scatter(d.coef, y, color=c, zorder=3, s=36)
        ax.axvline(0, color="#1A1A2E", lw=1); ax.set_yticks(y, d.term.str.replace("scope:genai", "scope × genai")); ax.set_title(t, loc="left")
        ax.set_xlabel("coefficient, 95% CI, HC1")
    return png(fig)


def ch_scatter():
    sc = pd.read_csv(T / "scatter_funding.csv"); rng = np.random.default_rng(1)
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for g, c, l in [(0, C_G, "Founded before 2022"), (1, C_N, "Founded 2022 or later")]:
        d = sc[sc.genai == g]; ax.scatter(d.scope + rng.uniform(-.15, .15, len(d)), d.lfund, color=c, alpha=.6, s=16, label=l)
        z = np.polyfit(d.scope, d.lfund, 1); xs = np.linspace(1, 8, 10); ax.plot(xs, np.polyval(z, xs), color=c, lw=2.2)
    ax.set_xlabel("scope, number of Tracxn business segments"); ax.set_ylabel("log(1 + funding $)")
    ax.legend(frameon=True, fontsize=9, loc="upper left", facecolor="white", edgecolor="#C5D3E8"); ax.set_ylim(-1, 23); ax.set_title("Funding rises with breadth for older firms, much less for young ones", loc="left")
    return png(fig)


# ---------------- native table helpers ----------------
def shade(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd"); s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexc); tcPr.append(s)


def borders(tbl, color="B8C4DA"):
    tblPr = tbl._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:color"), color); b.append(x)
    tblPr.append(b)


def put(cell, lines, size=10, color=INK, bold=False, align="left", fill=None):
    """lines: list of (text, bold, size, color) or str."""
    cell.text = ""; first = True
    for ln in lines:
        if isinstance(ln, str): ln = (ln, bold, size, color)
        p = cell.paragraphs[0] if first else cell.add_paragraph(); first = False
        p.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT, "center": WD_ALIGN_PARAGRAPH.CENTER}[align]
        p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
        r = p.add_run(ln[0]); r.bold = ln[1]; r.font.size = Pt(ln[2]); r.font.color.rgb = RGBColor.from_string(ln[3]); r.font.name = "Times New Roman"
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if fill: shade(cell, fill)


def keep(tbl):
    for i, row in enumerate(tbl.rows):
        tr = row._tr.get_or_add_trPr(); tr.append(OxmlElement("w:cantSplit"))
        for c in row.cells:
            for p in c.paragraphs: p.paragraph_format.keep_with_next = True


def new_table(doc, rows, cols, widths=None):
    t = doc.add_table(rows=rows, cols=cols); t.alignment = WD_TABLE_ALIGNMENT.CENTER; borders(t)
    if widths:
        for row in t.rows:
            for c, w in zip(row.cells, widths): c.width = Cm(w)
    return t


def T_engine(d):
    t = new_table(d, 2, 4)
    data = [("100M+", "items scanned a day with face recognition and 27 other models"), ("290M", "misuses flagged in a year, 7M deepfakes and 400K impersonators"),
            ("95%", "of takedowns succeed within 17 hours"), ("2026", "Interchange licenses consented likeness to GenAI")]
    stages = ["Scan", "Flag", "Remove", "License"]
    for i, (n, l) in enumerate(data):
        put(t.cell(0, i), [(f"{i+1}  {stages[i]}  →" if i < 3 else f"{i+1}  {stages[i]}", True, 10, "FFFFFF")], align="center", fill=NAVY if i == 3 else MID)
        put(t.cell(1, i), [(n, True, 20, NAVY), (l, False, 9.5, "333A4D")], align="center", fill=PALE)
    return t


def T_vs(d):
    t = new_table(d, 7, 2)
    put(t.cell(0, 0), [("Option A · partner with GenAI platforms", True, 11, "FFFFFF")], fill=NAVY)
    put(t.cell(0, 1), [("Option B · build Loti's own GenAI ecosystem", True, 11, "FFFFFF")], fill=MID)
    A = [("+ Reach through Kling, Seedance and others", "2E7D5B"), ("+ Low build cost for a team of about 41 to 51", "2E7D5B"), ("− Largest platforms resist an outside approver", "8A2323"), ("− Partners may build their own licensing", "8A2323")]
    B = [("+ Full control of pricing and experience", "2E7D5B"), ("+ Sole legal source of consented likeness", "2E7D5B"), ("− Must build tools and win advertisers", "8A2323"), ("− Competes with Kling, Veo and other giants", "8A2323")]
    for i in range(4):
        put(t.cell(i + 1, 0), [(A[i][0], False, 10, A[i][1])]); put(t.cell(i + 1, 1), [(B[i][0], False, 10, B[i][1])])
    put(t.cell(5, 0), [("Evidence · two partners integrating after one POC", True, 10, NAVY)], fill=LIGHT)
    put(t.cell(5, 1), [("Evidence · no paid generations yet", True, 10, NAVY)], fill=LIGHT)
    m = t.cell(6, 0).merge(t.cell(6, 1)); put(m, [("Either way Loti keeps its unique asset, the consent and rights layer, in-house", True, 10, "FFFFFF")], align="center", fill=NAVY)
    return t


def T_hyp(d):
    t = new_table(d, 3, 5)
    H = [("H1", "Partners lift licensing volume", "Partly supported"), ("H2", "Tier predicts opt-in", "Plausible, untested"), ("H3", "Tenure lifts opt-in", "Plausible, untested"),
         ("H4", "Own tool earns paid generations", "Weak, risky"), ("H5", "Parallel bets keep quality", "Mixed")]
    for i, (h, n, v) in enumerate(H):
        put(t.cell(0, i), [(h, True, 12, "FFFFFF")], align="center", fill=NAVY)
        put(t.cell(1, i), [(n, False, 10, INK)], align="center", fill=PALE)
        put(t.cell(2, i), [(v, True, 9.5, NAVY)], align="center", fill=LIGHT if i == 0 else "FFFFFF")
    return t


def T_flow(d):
    t = new_table(d, 6, 3)
    recs = [("Partner pipeline", "Freshworks CRM · H1"), ("Opt-in fields", "Client portal · H2, H3"), ("Licensing API metering", "Calls and paid generations · H1, H4"),
            ("POC register", "Shared sheet · H4, H5"), ("Takedown log", "Existing · H5, moderators"), ("Finance sheet", "Rippling · H5")]
    for i, (a, b) in enumerate(recs): put(t.cell(i, 0), [(a, True, 10, NAVY), (b, False, 9, "5B6478")], fill=PALE)
    m1 = t.cell(0, 1).merge(t.cell(5, 1)); put(m1, [("→  Cloud data warehouse  →", True, 11, "FFFFFF"), ("joins every record on client and partner IDs", False, 9.5, "FFFFFF")], align="center", fill=MID)
    m2 = t.cell(0, 2).merge(t.cell(5, 2)); put(m2, [("Founders' dashboard", True, 11, "FFFFFF"), ("each hypothesis shown as supported, unclear or weakening", False, 9.5, "FFFFFF")], align="center", fill=NAVY)
    return t


def T_cycle(d):
    t = new_table(d, 1, 4)
    for i, (a, b) in enumerate([("Record", "daily and weekly"), ("Combine", "warehouse roll-up"), ("Score", "H1 to H5 on the dashboard"), ("Decide", "partner or build note")]):
        put(t.cell(0, i), [(f"{i+1}. {a}" + ("  →" if i < 3 else "  ↺"), True, 10.5, "FFFFFF" if i == 3 else NAVY), (b, False, 9, "FFFFFF" if i == 3 else "5B6478")], align="center", fill=NAVY if i == 3 else PALE)
    return t


def T_road(d):
    t = new_table(d, 3, 3)
    P = [("Set up and go live", "Months 0 to 3", "Pipeline, opt-in fields and POC register. Take Kling and Seedance live. Paid pilot of Loti's tool with a few small advertisers", "Gate 1, month 3 · are partner calls rising?"),
         ("Test", "Months 3 to 6", "Randomised pilot for H4. Monthly hypothesis reviews. Track partner API calls by size", "Gate 2, month 6 · did paid generations pass the threshold?"),
         ("Scale what passes", "Months 6 to 12", "Scale partners or the own tool. India as a licensing test market. Quarterly framework review", "Gates, not dates, set the pace")]
    for i, (h, m, a, g) in enumerate(P):
        put(t.cell(0, i), [(h, True, 11, "FFFFFF"), (m, False, 9, "DCE4F2")], align="center", fill=[MID, "16407F", NAVY][i])
        put(t.cell(1, i), [(a, False, 9.5, INK)], fill=PALE)
        put(t.cell(2, i), [(g, True, 9.5, NAVY)], fill=LIGHT)
    return t


def T_balance(d):
    t = new_table(d, 6, 4)
    put(t.cell(0, 0), [("Evidence for partnering", True, 10, "FFFFFF")], fill=NAVY); put(t.cell(0, 1), [("Weight", True, 10, "FFFFFF")], align="center", fill=NAVY)
    put(t.cell(0, 2), [("Evidence for building", True, 10, "FFFFFF")], fill=MID); put(t.cell(0, 3), [("Weight", True, 10, "FFFFFF")], align="center", fill=MID)
    P = [("H1, Kling and Seedance integrating after one POC", 3), ("Make-or-buy, buy generation from many suppliers", 2), ("Peers show no funding premium for young broad firms", 2), ("Mid-sized partners growing fast, Kling 5x", 1)]
    B = [("Only Loti can generate celebrity content with consent", 2), ("Largest platforms resist an outside approver", 2), ("Partners may build their own licensing", 1), ("H4 own-tool demand, no paid generations yet", .5)]
    for i in range(4):
        put(t.cell(i + 1, 0), [P[i][0]], size=9.5); put(t.cell(i + 1, 1), [(f"+{P[i][1]}", True, 10, NAVY)], align="center")
        put(t.cell(i + 1, 2), [B[i][0]], size=9.5); put(t.cell(i + 1, 3), [(f"+{B[i][1]:g}", True, 10, MID)], align="center")
    put(t.cell(5, 0), [("Total for partnering", True, 10, NAVY)], fill=LIGHT); put(t.cell(5, 1), [("8", True, 12, NAVY)], align="center", fill=LIGHT)
    put(t.cell(5, 2), [("Total for building", True, 10, NAVY)], fill=PALE); put(t.cell(5, 3), [("5.5", True, 12, MID)], align="center", fill=PALE)
    return t


def T_reg(d):
    t = new_table(d, 4, 4)
    hdr = ["187 Tracxn peer firms", "Scope effect, firms founded before 2022", "Scope effect, firms founded 2022 or later", "Verdict"]
    for i, h in enumerate(hdr): put(t.cell(0, i), [(h, True, 9.5, "FFFFFF")], align="center", fill=NAVY)
    rows = [("Log funding, n = 128", "+1.45 (p = 0.004)", "+0.63 (95% CI −0.52 to +1.77)", "No premium for young broad firms"),
            ("Log employees, n = 105", "+0.23 (p = 0.02)", "+0.22 (95% CI 0.04 to 0.41)", "Breadth tracks size in both eras"),
            ("Funded, logit, n = 128", "+0.39 (p = 0.02)", "interaction +0.11 (p = 0.70)", "Older broad firms funded more often")]
    for r, row in enumerate(rows, 1):
        for c, v in enumerate(row): put(t.cell(r, c), [(v, c in (0, 3), 9.5, NAVY if c == 3 else INK)], align="center" if c else "left", fill=PALE if c == 3 else None)
    return t


def replace_with(doc, shape, block):
    """Put a table or a new picture where an inline image stands."""
    p = shape._inline
    while p.tag != qn("w:p"): p = p.getparent()
    if isinstance(block, io.BytesIO):
        r = OxmlElement("w:p"); p.addprevious(r)
        from docx.text.paragraph import Paragraph
        para = Paragraph(r, doc._body); para.alignment = WD_ALIGN_PARAGRAPH.CENTER; para.add_run().add_picture(block, width=Cm(15.5))
        para.paragraph_format.keep_with_next = True
    else:
        keep(block); p.addprevious(block._tbl)
    p.getparent().remove(p)


def main():
    d = Document(DOCX)
    shapes = list(d.inline_shapes)
    plan = {1: T_engine, 2: ch_timeline, 3: T_vs, 4: T_hyp, 5: T_flow, 6: T_cycle, 7: T_road, 8: ch_platforms, 9: ch_kling,
            10: T_balance, 11: ch_breakeven, 12: ch_headcount, 13: ch_interaction, 14: T_reg, 15: ch_funded, 16: ch_forest, 17: ch_scatter}
    for n, fn in plan.items():
        blk = fn(d) if fn.__name__.startswith("T_") else fn()
        replace_with(d, shapes[n - 1], blk)
    # captions, definitions, references page, clickable footer
    for p in d.paragraphs:
        t = p.text
        if t.startswith("Figure 10 ·"):
            p.runs[0].text = "Figure 10 · evidence balance, judgement weights from the C1 verdicts"; [setattr(r, "text", "") for r in p.runs[1:]]
        if t.startswith("Figure 15 ·"):
            p.runs[0].text = "Figure 15 · funded share by number of Tracxn business segments, 128 active firms, Tracxn (2026b)"; [setattr(r, "text", "") for r in p.runs[1:]]
        if t.startswith("Limits. Scope is measured"):
            r = p.add_run(" A segment is a business category Tracxn tags a firm with, such as deepfake detection, face liveness or photo verification, so a firm with four segment tags sells across four product areas.")
            r.font.size = Pt(12); r.font.name = "Times New Roman"
        if t.strip() == "References" and p.style.name.startswith("Heading"):
            p.paragraph_format.page_break_before = True
    for s in d.sections[1:]:
        fp = s.footer.paragraphs[0]
        fp.add_run("  |  ").font.size = Pt(9)
        h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), s.footer.part.relate_to(SITE, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True))
        r = OxmlElement("w:r"); rp = OxmlElement("w:rPr")
        for tag, val in (("w:color", "1F4E9A"), ("w:u", "single"), ("w:sz", "18")):
            e = OxmlElement(tag); e.set(qn("w:val"), val); rp.append(e)
        r.append(rp); tx = OxmlElement("w:t"); tx.text = "Research page"; r.append(tx); h.append(r); fp._p.append(h)
    d.save(DOCX)
    print("rebuilt", len(plan), "figures")


if __name__ == "__main__":
    main()
