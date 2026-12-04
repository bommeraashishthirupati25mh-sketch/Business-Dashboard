import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
R = json.load(open(os.path.join(HERE, "results.json")))
ICON = os.path.join(HERE, "..", "tools", "icons")
PLUM, SAFF, INK, MUTED, TINT, LINE, ROSE = "4A1530", "E39B2D", "1E1A1C", "6B5F66", "F6F0F2", "E3D6DB", "B5485F"
prs = new_deck()
F, K, P, U, Z, C = R["forecast"], R["karkhana"], R["fibre"], R["unit"], R["sozni"], R["cts"]
lost_sq = sum(r["lost"] for r in K["status_quo_rows"])

def ic(s, x, y, d, n, circle=PLUM):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.55), I(0.36), I(12), I(0.3), k.upper(), size=11, bold=True, color=ROSE, margin=0)
    text(s, I(0.55), I(0.66), I(12.3), I(0.65), t, size=26, bold=True, color=PLUM, margin=0, spacing=0.95)
def foot(s, n, src="Source: KashmirStorz case exhibits 1–6; team analysis. SE = shawl-equivalent."):
    text(s, I(0.55), I(7.08), I(10.5), I(0.25), "Ashish Bommera · ICFAI Business School · Ops Samasya 2026, IIM Udaipur  |  " + src, size=8.5, color=MUTED, margin=0)
    text(s, I(12.3), I(7.08), I(0.5), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def style_chart(ch, legend=True):
    ch.font.name = FONT; ch.font.size = Pt(11); ch.font.color.rgb = rgb(INK)
    ch.has_legend = legend
    if legend: ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(10.5)
def lakh(v): return f"₹{v:,.1f} L"

# ---------- COVER ----------
s = blank(prs); box(s, 0, 0, W, H, fill=PLUM)
text(s, I(0.75), I(1.7), I(9), I(0.35), "OPS SAMASYA 2026 · IIM UDAIPUR · ROUND 1", size=13, bold=True, color=SAFF, margin=0)
text(s, I(0.75), I(2.2), I(8.6), I(1.9), "KashmirStorz: one fibre bet a year, planned with numbers", size=40, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.75), I(4.35), I(8.8), I(0.8), "Demand forecast, July fibre buy, pricing, cost to serve, and aggregate plans for the karkhana and sozni artisans, FY2026-27",
     size=16, color="E6D3DB", spacing=1.1, margin=0)
text(s, I(0.75), I(6.3), I(9), I(0.4), "Ashish Bommera  ·  ICFAI Business School", size=15, bold=True, color="FFFFFF", margin=0)
for i, (v, l) in enumerate([(f"{F['fy27']:,}", "SE forecast FY27"), (f"{P['buy_kg']} kg", "fibre to buy in July"), ("42", "weavers by Q3"), (str(Z["level_artisans"]), "sozni artisans, level plan")]):
    y = I(1.7) + i * I(1.15)
    text(s, I(10.0), y, I(2.8), I(0.55), v, size=30, bold=True, color=SAFF, margin=0)
    text(s, I(10.0), y + I(0.55), I(2.8), I(0.4), l, size=12, color="E6D3DB", margin=0)

# ---------- 1. EXEC SUMMARY ----------
s = blank(prs)
title(s, "1 · Executive Summary", "Plan the December peak in July, and reprice hand-spun pashmina")
ans = [("FaChartLine", "Forecast & fibre", f"{F['fy27']:,} SE in FY27 (+{(F['fy27']/2585-1)*100:.1f}%), 40% in Oct–Dec. Buy {P['buy_kg']} kg in July (₹{P['spend_lakh']/100:.2f} cr) for a {P['fill_prob']:.0f}% service level, with {P['safety_kg']} kg of safety stock."),
       ("FaTags", "Q1 · Price", f"A hand-spun GI shawl costs ₹{U['cost_gi']:,} but sells at ₹15,000, a {U['margin_gi_at_15k']}% margin. Reprice GI to ≈₹{U['price_gi_30']:,.0f} (30% margin). Machine-spun already earns {U['margin_mc_at_15k']:.0f}%."),
       ("FaScaleBalanced", "Q2 · Cost to serve & disruption", f"Serving FY27 costs ≈₹{C['total_cr']} cr against ≈₹{C['revenue_cr']} cr revenue, or ₹{C['per_se_plain']:,} per plain SE. December's stock-out cost ≈₹{C['dec_lost_lakh']} L in lost margin, and emergency fibre carries a {C['emergency_premium_pct']}% premium."),
       ("FaPeopleGroup", "Q3 · Karkhana plan", f"Hire 13 weavers for Q2 and 1 for Q3, building {K['plan'][1]['I']} SE ahead of the peak. Cost ₹{K['cost_lakh']} L, zero lost sales. Staying at 28 weavers loses ≈{lost_sq} SE (≈₹{lost_sq*C['contrib_per_se']/1e5:.0f} L)."),
       ("FaScissors", "Q4 · Sozni plan", f"Level plan: {Z['level_artisans']} artisans all year ({Z['utilisation']}% of the pool), starting jaal pieces by June. Chasing demand would need {max(Z['chase_artisans'])} artisans in October. Holding cost ₹{Z['level_hold_cost_lakh']} L.")]
cw = (W - I(1.1) - I(0.6)) / 5
for i, (n, h, b) in enumerate(ans):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(4.15), fill=TINT, line=None)
    ic(s, x + I(0.2), I(1.8), I(0.62), n, circle=SAFF if i == 1 else PLUM)
    text(s, x + I(0.2), I(2.55), cw - I(0.35), I(0.6), h, size=14, bold=True, color=PLUM, margin=0, spacing=1.0)
    text(s, x + I(0.2), I(3.15), cw - I(0.35), I(2.5), b, size=11.5, color=INK, margin=0, spacing=1.1)
card(s, I(0.55), I(5.95), W - I(1.1), I(0.95), fill=PLUM, line=None)
text(s, I(0.8), I(5.95), W - I(1.6), I(0.95),
     [[("The board's decision on 20 April:  ", {"bold": True, "color": SAFF, "size": 13}),
       ("approve a ₹1.2 cr fibre buy, 14 new looms and weavers (13 in Q2, 1 in Q3), 76 sozni artisans from April, and a new GI price list. Together these protect the ₹5.9 cr plan.", {"color": "FFFFFF", "size": 13})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
foot(s, 1)

# ---------- 2. FORECAST + FIBRE ----------
s = blank(prs)
title(s, "2 · Demand Forecast & July Fibre Buy", f"Demand grows ~177 SE a year with a 40% Q3 peak: buy {P['buy_kg']} kg")
cd = CategoryChartData()
cats = [f"{y} Q{q}" for y in ("FY23", "FY24", "FY25", "FY26", "FY27F") for q in range(1, 5)]
cd.categories = cats
histv = sum(R["forecast"]["annual_hist"] and [[446,321,827,483],[445,359,902,482],[520,399,955,558],[552,417,1046,570]], [])
cd.add_series("Actual", histv + [None] * 4); cd.add_series("Forecast", [None] * 16 + F["fy27_q"])
card(s, I(0.55), I(1.6), I(7.6), I(5.3), fill="FFFFFF")
text(s, I(0.8), I(1.72), I(7), I(0.3), "PLAIN SALES BY QUARTER (SE)", size=11, bold=True, color=ROSE, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, I(0.7), I(2.0), I(7.35), I(3.6), cd); ch = gf.chart
style_chart(ch); pl = ch.plots[0]; pl.gap_width = 45; pl.overlap = 100
for sr, col in zip(pl.series, [PLUM, SAFF]): sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.has_major_gridlines = True; ch.value_axis.major_gridlines.format.line.color.rgb = rgb("EEE6EA")
ch.value_axis.tick_labels.font.size = Pt(10); ch.category_axis.tick_labels.font.size = Pt(8.5); ch.value_axis.format.line.fill.background()
text(s, I(0.8), I(5.7), I(7.2), I(1.15),
     [[("Method: ", {"bold": True}), (f"linear trend on annual totals (2,077 → 2,585 SE, slope {F['trend_slope']} SE/yr) × average seasonal shares "
       f"{' / '.join(f'{v}%' for v in F['seasonal_share'])}. FY27 = {F['fy27']:,} SE, split Q1–Q4 as {', '.join(f'{v:,}' for v in F['fy27_q'])}. FY28 Q1 = {F['fy28_q1']} SE.", {})]],
     size=11, color=INK, spacing=1.08, margin=0)
# fibre panel
x0 = I(8.35); w0 = W - x0 - I(0.55)
card(s, x0, I(1.6), w0, I(5.3), fill=TINT, line=None)
text(s, x0 + I(0.25), I(1.72), w0, I(0.3), "JULY FIBRE BUY: NEWSVENDOR", size=11, bold=True, color=ROSE, margin=0)
rows = [("Need Jul-26 → Jun-27", f"{P['se_cover']:,} SE × 0.25 kg = {P['mean_kg']:.0f} kg"),
        ("Uncertainty (σ = 12%)", f"{P['sd_kg']:.0f} kg"),
        ("Cost of being short", "₹26,000 − 17,000 = ₹9,000/kg"),
        ("Cost of excess", "₹17,000 × (11% + 4%) = ₹2,550/kg"),
        ("Critical ratio", f"9,000 / 11,550 = {P['critical_ratio']} → z = {P['z']}"),
        ("Target stock", f"{P['mean_kg']:.0f} + {P['z']}×{P['sd_kg']:.0f} = {P['target_kg']} kg"),
        ("Less stock on 1 July", "− 60 kg")]
yy = I(2.15)
for k, v in rows:
    text(s, x0 + I(0.25), yy, I(1.95), I(0.42), k, size=11, bold=True, color=PLUM, margin=0, spacing=1.0)
    text(s, x0 + I(2.2), yy, w0 - I(2.4), I(0.42), v, size=11, color=INK, margin=0, spacing=1.0)
    yy += I(0.47)
card(s, x0 + I(0.25), I(5.55), w0 - I(0.5), I(1.15), fill=PLUM, line=None)
text(s, x0 + I(0.45), I(5.6), w0 - I(0.8), I(1.05),
     [[(f"Buy {P['buy_kg']} kg", {"bold": True, "size": 20, "color": SAFF})],
      [(f"≈₹{P['spend_lakh']/100:.2f} cr cash. {P['fill_prob']:.0f}% chance of no emergency buy. Re-check at the Oct and Jan reviews.", {"size": 10.5, "color": "FFFFFF"})]],
     margin=0, spacing=1.0, anchor=MSO_ANCHOR.MIDDLE)
foot(s, 2)

# ---------- 3. Q1 PRICE ----------
s = blank(prs)
title(s, "3 · Q1 Selling Price", f"At ₹15,000 the hand-spun GI shawl earns only {U['margin_gi_at_15k']}%")
hdr = ["Cost per shawl (₹)", "GI hand-spun", "Machine-spun", "Sozni border", "Sozni jaal"]
body = [["Fibre (0.25 kg × ₹17,000)", "4,250", "4,250", "—", "—"],
        ["Spinning (0.25 kg yarn)", "7,750", "625", "—", "—"],
        ["Weaving (₹21,600 ÷ 18 SE)", "1,200", "1,200", "—", "—"],
        ["Dyeing & finishing (implied by ₹9,000 FG value)", f"{U['finish']:,}", f"{U['finish']:,}", "—", "—"],
        ["Base shawl + embroidery (days × ₹300)", "—", "—", "11,000 + 8,400", "11,000 + 45,000"],
        ["Total cost", f"{U['cost_gi']:,}", f"{U['cost_mc']:,}", f"{U['sozni_border_cost']:,}", f"{U['sozni_jaal_cost']:,}"],
        ["Current wholesale price", "15,000", "15,000", "30,000", "95,000"],
        ["Current margin", f"{U['margin_gi_at_15k']}%", f"{U['margin_mc_at_15k']}%", f"{U['sozni_border_margin']}%", f"{U['sozni_jaal_margin']}%"],
        ["Recommended price (≥30% margin)", f"₹{U['price_gi_30']:,.0f}", "₹15,000 (hold)", "₹30,000 (hold)", "₹95,000 (hold)"]]
tb = s.shapes.add_table(len(body) + 1, 5, I(0.55), I(1.6), I(8.4), I(4.6)).table
cwid = [I(3.3), I(1.3), I(1.3), I(1.25), I(1.25)]
for j, wv in enumerate(cwid): tb.columns[j].width = wv
for i, rowv in enumerate([hdr] + body):
    for j, v in enumerate(rowv):
        cell = tb.cell(i, j); cell.text = ""; p = cell.text_frame.paragraphs[0]; r = p.add_run(); r.text = v
        r.font.name = FONT; r.font.size = Pt(11); r.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
        r.font.bold = i == 0 or i in (6, 9) or j == 0 and i in (6, 9)
        if j: p.alignment = PP_ALIGN.CENTER
        cell.fill.solid(); cell.fill.fore_color.rgb = rgb(PLUM if i == 0 else ("FCEFD9" if i == 9 else ("F6F0F2" if i % 2 else "FFFFFF")))
        if i == 8 and j == 1: r.font.color.rgb = rgb(ROSE); r.font.bold = True
        cell.margin_left = cell.margin_right = Emu(70000); cell.margin_top = cell.margin_bottom = Emu(30000)
x0 = I(9.2); w0 = W - x0 - I(0.55)
card(s, x0, I(1.6), w0, I(4.6), fill=PLUM, line=None)
text(s, x0 + I(0.25), I(1.75), w0 - I(0.45), I(4.4),
     [[("Why it matters", {"bold": True, "color": SAFF, "size": 14})],
      [("30% of plain volume is hand-spun GI, yet it earns about a seventh of the machine-spun margin. Hand-spinning (₹31,000/kg of yarn) is 12× the mill cost.", {"color": "FFFFFF", "size": 11.5})],
      [("", {"size": 6})],
      [("What we recommend", {"bold": True, "color": SAFF, "size": 14})],
      [(f"• GI-certified line at ≈₹{U['price_gi_30']:,.0f}, sold with the GI tag and certification story", {"color": "FFFFFF", "size": 11.5})],
      [("• Hold machine-spun and sozni prices. They already clear 35–54%", {"color": "FFFFFF", "size": 11.5})],
      [("• Stoles at ₹8,000 per 0.5 SE equal ₹16,000/SE, so keep pushing stoles", {"color": "FFFFFF", "size": 11.5})]],
     margin=0, spacing=1.1, para_space=3)
card(s, I(0.55), I(6.35), W - I(1.1), I(0.6), fill=TINT, line=None)
text(s, I(0.8), I(6.35), W - I(1.6), I(0.6), "Assumption: dyeing, finishing and overhead (₹788/SE) come from the ₹9,000/SE finished-goods value less fibre, blended spinning and weaving. A 30% margin on cost is a standard handloom wholesale target.",
     size=10.5, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0)
foot(s, 3)

# ---------- 4. Q2 COST TO SERVE ----------
s = blank(prs)
title(s, "4 · Q2 Cost to Serve & Cost of Disruption", "Each SE missed in December costs ₹7,200 of margin")
fibre_cost = P["buy_kg"] * 17000
items = [("Fibre purchase", fibre_cost / 1e5), ("Spinning (30% hand / 70% mill)", F["fy27"] * (0.3 * 7750 + 0.7 * 625) / 1e5),
         ("Weaving plan (Q3)", K["cost_lakh"]), ("Dyeing & finishing", F["fy27"] * U["finish"] / 1e5),
         ("Sozni (base + embroidery)", (280 * U["sozni_border_cost"] + 80 * U["sozni_jaal_cost"]) / 1e5), ("Sozni holding", Z["level_hold_cost_lakh"])]
cd = CategoryChartData(); cd.categories = [k for k, _ in items]; cd.add_series("₹ lakh", [round(v, 1) for _, v in items])
card(s, I(0.55), I(1.6), I(6.6), I(5.3), fill="FFFFFF")
text(s, I(0.8), I(1.72), I(6.2), I(0.3), f"COST TO SERVE FY27 ≈ ₹{C['total_cr']} CR (₹ LAKH)", size=11, bold=True, color=ROSE, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, I(0.7), I(2.0), I(6.3), I(3.7), cd); ch = gf.chart
style_chart(ch, legend=False); ch.has_title = False; pl = ch.plots[0]; pl.gap_width = 55; pl.has_data_labels = True
pl.data_labels.number_format = '#,##0.0'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.data_labels.font.size = Pt(10.5); pl.data_labels.font.bold = True
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(PLUM)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.category_axis.tick_labels.font.size = Pt(10.5)
ch.category_axis.reverse_order = True
text(s, I(0.8), I(5.8), I(6.2), I(1.0),
     [[(f"≈₹{C['per_se_plain']:,} per plain SE ", {"bold": True, "color": PLUM}),
       (f"to make and serve, against ₹15,000–16,000 wholesale. Total ₹{C['total_cr']} cr vs ≈₹{C['revenue_cr']} cr revenue (assumes a 50:50 shawl/stole mix).", {})]],
     size=11, color=INK, spacing=1.08, margin=0)
x0 = I(7.4); w0 = W - x0 - I(0.55)
dis = [("FaTriangleExclamation", "December stock-out (2025)", f"≈{C['dec_lost_se']} SE lost (2 weeks of a peak month) × ₹{C['contrib_per_se']:,} margin ≈ ₹{C['dec_lost_lakh']} L"),
       ("FaTruckFast", "Emergency fibre (Feb 2025)", f"₹26,000 vs ₹17,000/kg, a +{C['emergency_premium_pct']}% premium (₹9,000 per kg short) with uneven quality"),
       ("FaPeopleGroup", "If the karkhana stays at 28", f"≈{lost_sq} SE of peak demand lost ≈ ₹{lost_sq*C['contrib_per_se']/1e5:.0f} L, far more than the cost of 14 extra weavers"),
       ("FaBoxesStacked", "Spinning bottleneck", f"GI yarn needs ≈{R['spinning']['spinners_traditional']} spinners on yinders, or {R['spinning']['spinners_pedal']} on pedal wheels (₹{R['spinning']['wheel_capex_lakh']} L capex)")]
for i, (n, h, b) in enumerate(dis):
    y = I(1.6) + i * I(1.35)
    card(s, x0, y, w0, I(1.22), fill=TINT, line=None)
    ic(s, x0 + I(0.2), y + I(0.28), I(0.62), n, circle=ROSE if i < 3 else PLUM)
    text(s, x0 + I(1.0), y + I(0.08), w0 - I(1.15), I(1.1), [[(h, {"bold": True, "color": PLUM, "size": 13})], [(b, {"size": 11, "color": INK})]],
         anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
foot(s, 4)

# ---------- 5. Q3 KARKHANA ----------
s = blank(prs)
title(s, "5 · Q3 Aggregate Plan: Karkhana", f"Hire 13 weavers for Q2 (+1 in Q3): ₹{K['cost_lakh']} L, zero lost sales")
cd = CategoryChartData(); cd.categories = ["Q1 Apr–Jun", "Q2 Jul–Sep", "Q3 Oct–Dec", "Q4 Jan–Mar"]
cd.add_series("Regular output", [p["R"] for p in K["plan"]]); cd.add_series("Overtime", [p["O"] for p in K["plan"]])
cd.add_series("Demand", [p["D"] for p in K["plan"]])
card(s, I(0.55), I(1.6), I(6.0), I(5.3), fill="FFFFFF")
text(s, I(0.8), I(1.72), I(5.6), I(0.3), "PRODUCTION VS DEMAND (SE)", size=11, bold=True, color=ROSE, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(0.7), I(2.0), I(5.7), I(4.7), cd); ch = gf.chart
style_chart(ch); pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = -10; pl.has_data_labels = True
pl.data_labels.font.size = Pt(9.5); pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for sr, col in zip(pl.series, [PLUM, SAFF, "C9B8C0"]): sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
x0 = I(6.8); w0 = W - x0 - I(0.55)
hdr = ["Qtr", "Dem.", "Weav.", "Hire", "Reg.", "OT", "Sub", "Inv."]
tb = s.shapes.add_table(6, 8, x0, I(1.6), w0, I(2.4)).table
data = [[q, p["D"], p["W"], p["H"], p["R"], p["O"], p["S"], p["I"]] for q, p in zip(["Q1", "Q2", "Q3", "Q4"], K["plan"])]
tot = ["Total", sum(p["D"] for p in K["plan"]), "", sum(p["H"] for p in K["plan"]), sum(p["R"] for p in K["plan"]), sum(p["O"] for p in K["plan"]), 0, ""]
for i, rowv in enumerate([hdr] + data + [tot]):
    for j, v in enumerate(rowv):
        cell = tb.cell(i, j); cell.text = ""; p = cell.text_frame.paragraphs[0]; r = p.add_run(); r.text = f"{v:,}" if isinstance(v, int) else str(v)
        r.font.name = FONT; r.font.size = Pt(11); r.font.bold = i in (0, 5); r.font.color.rgb = rgb("FFFFFF" if i == 0 else INK); p.alignment = PP_ALIGN.CENTER
        cell.fill.solid(); cell.fill.fore_color.rgb = rgb(PLUM if i == 0 else ("F6F0F2" if i % 2 else "FFFFFF"))
cmp_ = [("Optimal (MILP): hire 13 + 1", f"₹{K['cost_lakh']} L", "0 SE lost", PLUM),
        ("Stay at 28 + max OT + subcontract", f"₹{K['status_quo_28_cost_lakh']} L", f"≈{lost_sq} SE lost", ROSE)]
yy = I(4.2)
for h, c1, c2, col in cmp_:
    card(s, x0, yy, w0, I(0.62), fill=TINT, line=None)
    text(s, x0 + I(0.2), yy, I(3.2), I(0.62), h, size=12, bold=True, color=col, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x0 + I(3.4), yy, I(1.3), I(0.62), c1, size=12, bold=True, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x0 + I(4.7), yy, w0 - I(4.8), I(0.62), c2, size=12, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    yy += I(0.72)
text(s, x0, I(5.75), w0, I(1.2),
     [[("Why hire instead of subcontracting: ", {"bold": True, "color": PLUM}),
       ("a weaver costs ₹1,200/SE on regular time against ₹2,100 subcontracted. The ₹9,000 hiring cost pays back after 10 SE. Weavers hired at the start of Q2 build peak stock, with no releases and no burnout (OT is under 1 SE per weaver).", {})]],
     size=11, color=INK, spacing=1.08, margin=0)
foot(s, 5, "Integer programme minimising total cost; 140 SE opening and closing stock; no backorders.")

# ---------- 6. Q4 SOZNI ----------
s = blank(prs)
title(s, "6 · Q4 Aggregate Plan: Sozni Embroidery", f"Run {Z['level_artisans']} artisans all year, since chasing needs {max(Z['chase_artisans'])} in October")
months = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
sales = [12, 12, 10, 8, 8, 20, 50, 65, 60, 50, 45, 20]
cd = CategoryChartData(); cd.categories = months
cd.add_series("Sales", sales); cd.add_series("Production", [r["made"] for r in Z["level_rows"]]); cd.add_series("Finished stock", [r["inv"] for r in Z["level_rows"]])
card(s, I(0.55), I(1.6), I(7.4), I(5.3), fill="FFFFFF")
text(s, I(0.8), I(1.72), I(7), I(0.3), "SOZNI SHAWLS PER MONTH: LEVEL PLAN", size=11, bold=True, color=ROSE, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, I(0.7), I(2.0), I(7.1), I(4.75), cd); ch = gf.chart
style_chart(ch)
for sr, col in zip(ch.plots[0].series, [ROSE, SAFF, PLUM]):
    sr.format.line.color.rgb = rgb(col); sr.format.line.width = Pt(2.75); sr.smooth = False
    sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb = rgb(col); sr.marker.format.line.color.rgb = rgb(col)
ch.value_axis.major_gridlines.format.line.color.rgb = rgb("EEE6EA"); ch.value_axis.tick_labels.font.size = Pt(10); ch.value_axis.format.line.fill.background()
x0 = I(8.2); w0 = W - x0 - I(0.55)
pts = [("Capacity needed", f"280 border × 28 days + 80 jaal × 150 days = {Z['total_artisan_days']:,} artisan-days ÷ (22 days × 12) → {Z['level_artisans']} artisans ({Z['utilisation']}% of the ~80 pool)"),
       ("Build ahead", f"Stock rises from 40 to a peak of {Z['peak_inv']} in September, then funds the Oct–Feb peak, which is {Z['oct_feb_share']}% of sales"),
       ("Jaal first", "Start all-over (jaal) pieces April–June, with 2–3 artisans per shawl. At 150 days they can't be made in season"),
       ("Cost", f"Holding ≈ ₹{Z['level_hold_cost_lakh']} L (1.5%/month), far cheaper than lost ₹30,000–95,000 sales or hiring and training 80+ extra artisans")]
yy = I(1.6)
for h, b in pts:
    card(s, x0, yy, w0, I(1.22), fill=TINT, line=None)
    text(s, x0 + I(0.22), yy + I(0.06), w0 - I(0.4), I(1.12), [[(h, {"bold": True, "color": PLUM, "size": 12.5})], [(b, {"size": 10.8, "color": INK})]],
         anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
    yy += I(1.33)
foot(s, 6, "Assumes a 78:22 border/jaal mix every month; 40 shawls opening and closing stock.")

out = os.path.join(HERE, "AshishBommera_OpsSamasya.pptx"); prs.save(out); print(out)
