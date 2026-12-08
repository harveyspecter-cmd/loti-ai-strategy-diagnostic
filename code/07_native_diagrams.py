"""Step 7. Draw report diagrams as native Word shapes (rounded tiles, chevrons, connectors).

Each diagram is one inline Word drawing group, so every tile, arrow and word stays editable in Word.
Replaces the figure that sits just above each 'Figure N ·' caption.
"""
from pathlib import Path
from xml.sax.saxutils import escape
from lxml import etree
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "report/Loti_AI_MSME_Strategy_Diagnostic.docx"
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" '
      'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"')
INK, NAVY, ACC, SOFT = "1A1A2E", "002060", "2B5797", "5B6478"
TILE, EDGE = "F5F8FC", "C5D3E8"
SAGE, SAGE_T = "EEF6F1", "2E6B4F"
ROSE, ROSE_T = "FBF0EF", "9A3B3B"
SAND, SAND_T = "FBF6EA", "8A6A1F"
MIST, MIST_T = "F1F3F6", "4B5563"
SKY = "E6EEF9"
E = lambda cm: int(cm * 360000)
_id = [3000]


def nid():
    _id[0] += 1
    return _id[0]


def para(runs, align="center"):
    out = f'<w:p><w:pPr><w:jc w:val="{align}"/><w:spacing w:before="0" w:after="20" w:line="210" w:lineRule="auto"/></w:pPr>'
    for text, size, color, bold, italic in runs:
        out += ('<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                + ("<w:b/>" if bold else "") + ("<w:i/>" if italic else "")
                + f'<w:color w:val="{color}"/><w:sz w:val="{int(size*2)}"/></w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>')
    return out + "</w:p>"


def L(text, size=10, color=INK, bold=False, italic=False, align="center"):
    """one paragraph line"""
    return para([(text, size, color, bold, italic)], align)


def shape(x, y, w, h, geom="roundRect", fill=TILE, line=EDGE, lw=0.75, lines=(), adj=None, anchor="ctr", ins=0.18, flip=""):
    av = f'<a:gd name="adj" fmla="val {adj}"/>' if adj is not None else ""
    fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    line_xml = f'<a:ln w="{int(lw*12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line else "<a:ln><a:noFill/></a:ln>"
    tx = f'<wps:txbx><w:txbxContent>{"".join(lines)}</w:txbxContent></wps:txbx>' if lines else ""
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="s{_id[0]}"/><wps:cNvSpPr/><wps:spPr><a:xfrm{flip}><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{geom}"><a:avLst>{av}</a:avLst></a:prstGeom>{fill_xml}{line_xml}</wps:spPr>{tx}'
            f'<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="{E(ins)}" tIns="{E(ins*.6)}" rIns="{E(ins)}" bIns="{E(ins*.6)}" anchor="{anchor}"><a:noAutofit/></wps:bodyPr></wps:wsp>')


def arrow(x1, y1, x2, y2, color=ACC, lw=1.25, head=True):
    x, y = min(x1, x2), min(y1, y2)
    w, h = max(abs(x2 - x1), .001), max(abs(y2 - y1), .001)
    flip = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
    tail = '<a:tailEnd type="triangle" w="med" len="med"/>' if head else ""
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="c{_id[0]}"/><wps:cNvSpPr/><wps:spPr><a:xfrm{flip}><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="{int(lw*12700)}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>{tail}</a:ln></wps:spPr><wps:bodyPr/></wps:wsp>')


def group(W, H, parts):
    did = nid()
    xml = (f'<w:p {NS}><w:pPr><w:keepNext/><w:jc w:val="center"/><w:spacing w:before="60" w:after="40"/></w:pPr><w:r><w:drawing>'
           f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{E(W)}" cy="{E(H)}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
           f'<wp:docPr id="{did}" name="Diagram {did}"/><wp:cNvGraphicFramePr/>'
           f'<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"><wpg:wgp><wpg:cNvGrpSpPr/>'
           f'<wpg:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{E(W)}" cy="{E(H)}"/><a:chOff x="0" y="0"/><a:chExt cx="{E(W)}" cy="{E(H)}"/></a:xfrm></wpg:grpSpPr>'
           + "".join(parts) + "</wpg:wgp></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>")
    return etree.fromstring(xml)


# ---------------- diagrams ----------------
def fig_engine():
    W, H = 16, 4.3
    S = [("SCAN", "100M+", "items a day, face recognition and 27 other models"), ("FLAG", "290M", "misuses a year, 7M deepfakes, 400K impersonators"),
         ("REMOVE", "95%", "of takedowns succeed within 17 hours"), ("LICENSE", "2026", "Interchange licenses consented likeness to GenAI")]
    p, w, g = [], 3.45, .73
    for i, (k, n, t) in enumerate(S):
        x = i * (w + g)
        last = i == 3
        p.append(shape(x, .1, w, 4.1, fill=SKY if last else TILE, line=ACC if last else EDGE, lw=1 if last else .75, adj=14000,
                       lines=[L(f"{i+1}  {k}", 8.5, ACC, True), L(n, 22, NAVY, True), L(t, 9, SOFT)]))
        if i < 3:
            p.append(shape(x + w + .12, 1.75, g - .24, .7, geom="chevron", fill=ACC, line=None))
    return group(W, H, p)


def fig_tree():
    W, H = 16, 10.4
    p = [shape(4.6, 0, 6.8, 1.15, fill=NAVY, line=None, adj=30000, lines=[L("Where should Loti's licensing business live?", 11, "FFFFFF", True)])]
    p += [arrow(8, 1.15, 3.9, 2.05), arrow(8, 1.15, 12.1, 2.05)]
    for x, title, sub, col, edge in [(.4, "Option A · partner", "embed as the approval layer inside GenAI platforms", SKY, ACC),
                                     (8.6, "Option B · build", "own licensed GenAI ecosystem on Interchange", MIST, "9AA4B5")]:
        p.append(shape(x, 2.05, 7, 1.25, fill=col, line=edge, lw=1, adj=22000, lines=[L(title, 11, NAVY, True), L(sub, 9, SOFT, italic=True)]))
    pros = {.4: (["Reach through Kling, Seedance and others", "Low build cost for a team of about 41 to 51"], ["Largest platforms resist an outside approver", "Partners may build their own licensing"]),
            8.6: (["Full control of pricing and experience", "Sole legal source of consented likeness"], ["Must build tools and win advertisers", "Competes with Kling, Veo and other giants"])}
    for x, (pl, mi) in pros.items():
        p.append(arrow(x + 1.7, 3.3, x + 1.7, 3.75)); p.append(arrow(x + 5.3, 3.3, x + 5.3, 3.75))
        p.append(shape(x, 3.75, 3.4, 2.75, fill=SAGE, line="B9D8C6", adj=12000, anchor="t", lines=[L("Gains", 9, SAGE_T, True)] + [L("+ " + t, 8.5, SAGE_T, align="left") for t in pl]))
        p.append(shape(x + 3.6, 3.75, 3.4, 2.75, fill=ROSE, line="E8C4C2", adj=12000, anchor="t", lines=[L("Risks", 9, ROSE_T, True)] + [L("− " + t, 8.5, ROSE_T, align="left") for t in mi]))
        p.append(arrow(x + 3.5, 6.5, x + 3.5, 6.9))
    p.append(shape(.4, 6.9, 7, 1.0, fill=TILE, line=EDGE, adj=30000, lines=[L("Evidence · two partners integrating after one POC", 9, NAVY, True)]))
    p.append(shape(8.6, 6.9, 7, 1.0, fill=TILE, line=EDGE, adj=30000, lines=[L("Evidence · no paid generations yet", 9, NAVY, True)]))
    p += [arrow(3.9, 7.9, 3.9, 8.3), arrow(12.1, 7.9, 12.1, 8.3)]
    p.append(shape(.4, 8.3, 7, 1.35, fill=ACC, line=None, adj=30000, lines=[L("Partner now", 11, "FFFFFF", True), L("recommended path", 8.5, "E6EEF9", italic=True)]))
    p.append(shape(8.6, 8.3, 7, 1.35, fill="FFFFFF", line=ACC, lw=1, adj=30000, lines=[L("Build as a gated pilot", 11, ACC, True), L("scale only when paid generations pass the threshold", 8.5, SOFT, italic=True)]))
    p.append(shape(2.5, 9.8, 11, .5, fill=None, line=None, lines=[L("Either way Loti keeps the consent and rights layer in-house", 9, NAVY, italic=True)]))
    return group(W, H, p)


def fig_hyp():
    W, H = 16, 4.9
    V = [("H1", "Partners lift licensing volume", "Partly supported", SAGE, SAGE_T), ("H2", "Tier predicts opt-in", "Plausible, untested", SAND, SAND_T),
         ("H3", "Tenure lifts opt-in", "Plausible, untested", SAND, SAND_T), ("H4", "Own tool earns paid generations", "Weak, risky", ROSE, ROSE_T),
         ("H5", "Parallel bets keep quality", "Mixed", MIST, MIST_T)]
    p, w, g = [], 3.0, .25
    for i, (h, t, v, f, c) in enumerate(V):
        x = i * (w + g)
        p.append(shape(x, .45, w, 4.4, fill=TILE, line=EDGE, adj=13000, anchor="t", lines=[L(" ", 12), L(t, 10.5, NAVY, True)]))
        p.append(shape(x + w / 2 - .55, 0, 1.1, 1.1, geom="ellipse", fill=NAVY, line="FFFFFF", lw=2, ins=0, lines=[L(h, 11, "FFFFFF", True)]))
        p.append(shape(x + .2, 3.65, w - .4, .95, fill=f, line=None, adj=50000, ins=.05, lines=[L(v, 8.5, c, True)]))
    return group(W, H, p)


def fig_flow():
    W, H = 16, 7.0
    R = [("Partner pipeline", "Freshworks CRM · H1"), ("Opt-in fields", "Client portal · H2, H3"), ("Licensing API metering", "Calls, paid generations · H1, H4"),
         ("POC register", "Shared sheet · H4, H5"), ("Takedown log", "Existing · H5, moderators"), ("Finance sheet", "Rippling · H5")]
    p, y0, h, g = [], .05, 1.02, .14
    for i, (a, b) in enumerate(R):
        y = y0 + i * (h + g)
        p.append(shape(0, y, 5.2, h, fill=TILE, line=EDGE, adj=35000, lines=[L(a, 9, NAVY, True, align="left"), L(b, 8, SOFT, align="left")], ins=.2))
        p.append(arrow(5.2, y + h / 2, 7.1, 3.45, color="9DB2D6", lw=1))
    p.append(shape(7.1, 2.35, 3.9, 2.2, fill=SKY, line=ACC, lw=1, adj=20000, lines=[L("Cloud data warehouse", 11, NAVY, True), L("joins every record on client and partner IDs", 9, SOFT)]))
    p.append(arrow(11.0, 3.45, 12.0, 3.45, lw=1.5))
    p.append(shape(12.0, 2.15, 4.0, 2.6, fill=NAVY, line=None, adj=20000, lines=[L("Founders' dashboard", 11, "FFFFFF", True), L("each hypothesis shown as supported, unclear or weakening", 9, "DCE4F2")]))
    return group(W, H, p)


def fig_cycle():
    W, H = 16, 3.3
    S = [("Record", "daily and weekly"), ("Combine", "warehouse roll-up"), ("Score", "H1 to H5 on the dashboard"), ("Decide", "partner or build note")]
    p, w, g = [], 3.4, .8
    for i, (a, b) in enumerate(S):
        x = i * (w + g)
        p.append(shape(x, .1, w, 1.65, fill=NAVY if i == 3 else TILE, line=None if i == 3 else EDGE, adj=25000,
                       lines=[L(f"{i+1}. {a}", 11, "FFFFFF" if i == 3 else NAVY, True), L(b, 9, "DCE4F2" if i == 3 else SOFT)]))
        if i < 3:
            p.append(arrow(x + w + .08, .92, x + w + g - .08, .92, lw=1.5))
    # return loop
    p += [arrow(W - w / 2, 1.75, W - w / 2, 2.55, head=False), arrow(W - w / 2, 2.55, w / 2, 2.55, head=False), arrow(w / 2, 2.55, w / 2, 1.78)]
    p.append(shape(4.5, 2.62, 7, .6, fill=None, line=None, lines=[L("new POCs and thresholds feed the next month", 9, SOFT, italic=True)]))
    return group(W, H, p)


def fig_road():
    W, H = 16, 5.9
    P = [("Set up and go live", "Months 0 to 3", ["Pipeline, opt-in fields, POC register", "Take Kling and Seedance live", "Paid pilot with small advertisers"], "Gate 1 · are partner calls rising?"),
         ("Test", "Months 3 to 6", ["Randomised pilot for H4", "Monthly hypothesis reviews", "Partner API calls by size"], "Gate 2 · did paid generations pass the threshold?"),
         ("Scale what passes", "Months 6 to 12", ["Scale partners or the own tool", "India as a licensing test market", "Quarterly framework review"], "Gates, not dates, set the pace")]
    p, w = [], 5.45
    for i, (t, m, acts, gate) in enumerate(P):
        x = i * (w - .2)
        col = ["5D7FB5", ACC, NAVY][i]
        p.append(shape(x, 0, w, 1.25, geom="homePlate" if i == 0 else "chevron", fill=col, line=None, adj=28000, ins=.45,
                       lines=[L(t, 10.5, "FFFFFF", True), L(m, 8.5, "E6EEF9", italic=True)]))
        p.append(shape(x + .1, 1.5, w - .6, 2.75, fill=TILE, line=EDGE, adj=10000, anchor="t", lines=[L("• " + a, 9, INK, align="left") for a in acts], ins=.22))
        p.append(shape(x + .1, 4.45, w - .6, 1.3, fill=SKY, line=None, adj=25000, lines=[L("◆ " + gate, 9, NAVY, True)]))
    return group(W, H, p)


def fig_balance():
    W, H = 16, 6.1
    P = [("H1, Kling and Seedance integrating after one POC", 3), ("Make-or-buy, buy generation from many suppliers", 2), ("No funding premium for young broad peers", 2), ("Mid-sized partners growing fast, Kling 5x", 1)]
    B = [("Only Loti can generate celebrity content with consent", 2), ("Largest platforms resist an outside approver", 2), ("Partners may build their own licensing", 1), ("H4 own-tool demand, no paid generations yet", .5)]
    p = []
    for x, title, items, tot, col, fill in [(0, "For partnering", P, "8", ACC, SKY), (8.2, "For building", B, "5.5", "7F8BA0", MIST)]:
        p.append(shape(x, 0, 7.8, .85, fill=col, line=None, adj=40000, lines=[L(title, 11, "FFFFFF", True)]))
        for i, (t, w) in enumerate(items):
            y = 1.0 + i * .9
            p.append(shape(x, y, 6.6, .8, fill=TILE, line=EDGE, adj=35000, ins=.22, lines=[L(t, 9, INK, align="left")]))
            p.append(shape(x + 6.75, y, 1.05, .78, geom="ellipse", fill=fill, line=None, ins=0, lines=[L(f"+{w:g}", 9.5, NAVY, True)]))
        p.append(shape(x, 4.75, 7.8, 1.0, fill=fill, line=col, lw=1, adj=30000, lines=[L(f"Total  {tot}", 13, NAVY, True)]))
    p.append(shape(4, 5.75, 8, .35, fill=None, line=None, ins=0, lines=[L("Judgement weights taken from the C1 verdicts", 8.5, SOFT, italic=True)]))
    return group(W, H, p)


def fig_reg():
    W, H = 16, 5.5
    p = [shape(0, 0, 16, .85, fill=NAVY, line=None, adj=40000, lines=[L("187 synthetic-media detection peers, Tracxn (2026b), OLS with HC1 errors", 10, "FFFFFF", True)])]
    tiles = [("+1.45", "log funding per extra segment, firms founded before 2022", "p = 0.004, n = 128", SKY, NAVY),
             ("+0.63", "same effect for firms founded 2022 or later, like Loti", "95% CI −0.52 to +1.77, not significant", MIST, MIST_T),
             ("+0.22", "log employees per extra segment, young firms", "95% CI 0.04 to 0.41", SKY, NAVY),
             ("−0.83", "interaction, scope × GenAI era, log funding", "p = 0.28", MIST, MIST_T)]
    w, g = 3.8, .267
    for i, (n, a, b, f, c) in enumerate(tiles):
        p.append(shape(i * (w + g), 1.05, w, 2.85, fill=f, line=None, adj=14000, lines=[L(n, 20, c, True), L(a, 9, INK), L(b, 8.5, SOFT, italic=True)]))
    p.append(shape(0, 4.1, 16, 1.3, fill=SAGE, line=None, adj=40000, lines=[L("Verdict · investors do not yet reward a young firm for building more of the stack, which supports partnering first", 9.5, SAGE_T, True)]))
    return group(W, H, p)


def fig_timeline():
    W, H = 16, 8.6
    ev = {"Funding": [("2022-06", "Founded, $1M self-funded"), ("2024-09", "Seed $6.65M"), ("2025-04", "Series A $16.2M")],
          "Partners": [("2024-04", "WME"), ("2024-10", "Dolphin"), ("2025-10", "CMG Worldwide"), ("2026-01", "Underscore Talent")],
          "Products": [("2023-06", "Consumer image removal"), ("2024-06", "Celebrity pivot, Watchtower"), ("2025-03", "Free consumer tier"), ("2026-04", "Interchange licensing"), ("2026-11", "Consumer app, Paris Hilton")]}
    x0, x1 = 2.9, 15.6
    X = lambda d: x0 + (int(d[:4]) - 2022 + (int(d[5:7]) - 1) / 12) / 5 * (x1 - x0)
    p = []
    for yr in range(2022, 2028):
        x = x0 + (yr - 2022) / 5 * (x1 - x0)
        p.append(arrow(x, .2, x, 7.45, color="E1E7F1", lw=.75, head=False))
        p.append(shape(x - .6, 7.55, 1.2, .5, fill=None, line=None, ins=0, lines=[L(str(yr), 9, SOFT, True)]))
    for li, (lane, items) in enumerate(ev.items()):
        yc = 1.4 + li * 2.55
        p.append(shape(0, yc - .38, 2.45, .76, fill=[SKY, MIST, SAGE][li], line=None, adj=50000, ins=.05, lines=[L(lane, 10, NAVY, True)]))
        p.append(arrow(x0 - .1, yc, x1 + .2, yc, color="9DB2D6", lw=2, head=False))
        for i, (d, t) in enumerate(items):
            x = X(d); up = i % 2 == 0; key = "Interchange" in t
            p.append(shape(x - .17, yc - .17, .34, .34, geom="ellipse", fill=NAVY if key else ACC, line="FFFFFF", lw=1.5))
            p.append(arrow(x, yc - (.17 if up else -.17), x, yc - (.42 if up else -.42), color="9DB2D6", lw=.75, head=False))
            bx = min(max(x - 1.25, x0 - .2), W - 2.5)
            p.append(shape(bx, yc - 1.3 if up else yc + .42, 2.5, .88, fill=NAVY if key else TILE, line=None if key else EDGE, adj=40000, ins=.06,
                           lines=[L(t, 7.5, "FFFFFF" if key else NAVY, True), L(d.replace("-", "."), 6.5, "DCE4F2" if key else SOFT)]))
    return group(W, H, p)


def main():
    d = Document(DOCX)
    plan = {1: fig_engine, 2: fig_timeline, 3: fig_tree, 4: fig_hyp, 5: fig_flow, 6: fig_cycle, 7: fig_road, 10: fig_balance, 14: fig_reg}
    caps = {int(p.text.split("·")[0].replace("Figure", "").strip()): p for p in d.paragraphs if p.text.startswith("Figure ") and "·" in p.text[:12]}
    for n, fn in plan.items():
        cap = caps[n]._p
        prev = cap.getprevious()
        prev.addprevious(fn())
        prev.getparent().remove(prev)
    for n, txt in {3: "Figure 3 · decision tree for partner versus build. Interview and Appendix C", 5: "Figure 5 · continuous data system, inputs to decisions, built on tools named in the interview"}.items():
        r = caps[n].runs; r[0].text = txt; [setattr(x, "text", "") for x in r[1:]]
    d.save(DOCX)
    print("native diagrams:", sorted(plan))


if __name__ == "__main__":
    main()
