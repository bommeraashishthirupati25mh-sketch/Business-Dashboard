import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
ICON = os.path.join(HERE, "..", "tools", "icons")
M = json.load(open(os.path.join(HERE, "r2_model.json")))
TEAM, INST = "Ashish Bommera", "ICFAI Business School"
DEEP, GREEN, CORAL, INK, MUTED, TINT, LINE = "0E3B2E", "00A676", "E4572E", "17211D", "5D6B66", "EEF5F2", "D5E2DC"
prs = new_deck()
def ic(s, x, y, d, n, circle=DEEP):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.55), I(0.36), I(12), I(0.3), k.upper(), size=11, bold=True, color=GREEN, margin=0)
    text(s, I(0.55), I(0.66), I(12.3), I(0.65), t, size=26, bold=True, color=DEEP, margin=0)
def foot(s, n, src="Team analysis. Figures marked * are stated assumptions for a Jan-2022 decision point; see appendix."):
    text(s, I(0.55), I(7.08), I(11), I(0.25), f"{TEAM} · Second Serving, IIM Guwahati · Round 2: Revival Strategy  |  {src}", size=8.5, color=MUTED, margin=0)
    text(s, I(12.3), I(7.08), I(0.5), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def tbl(s, x, y, w, rows, widths, size=11, hl=()):
    tb = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, I(0.38) * len(rows)).table
    for j, wv in enumerate(widths): tb.columns[j].width = wv
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = str(v)
            ru.font.name = FONT; ru.font.size = Pt(size); ru.font.bold = i == 0 or i in hl or j == 0; ru.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(DEEP if i == 0 else ("FFF1EC" if i in hl else ("EEF5F2" if i % 2 else "FFFFFF")))
            c.margin_left = c.margin_right = Emu(70000); c.margin_top = c.margin_bottom = Emu(35000)

# COVER
s = blank(prs); box(s, 0, 0, W, H, fill=DEEP)
s.shapes.add_picture(os.path.join(ICON, "FaMotorcycle_1D5947.png"), int(I(8.75)), int(I(1.6)), int(I(4.1)), int(I(4.1)))
text(s, I(0.7), I(1.75), I(8), I(0.35), "SECOND SERVING · ROUND 2: BUILD THE REVIVAL STRATEGY", size=13, bold=True, color=GREEN, margin=0)
text(s, I(0.7), I(2.25), I(7.9), I(2.0), "Dunzo, revived: the anything-network that sells its network", size=40, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.7), I(4.45), I(7.4), I(0.8), "Same business, same problem (richer quick-commerce rivals), different response: asset-light, B2B-anchored and contribution-positive by month 15*",
     size=16, color="B9D3C8", spacing=1.1, margin=0)
text(s, I(0.7), I(6.3), I(8), I(0.4), f"Team {TEAM}  ·  {INST}", size=15, bold=True, color="FFFFFF", margin=0)

# 1 STRATEGIC DIRECTION + POSITIONING
s = blank(prs); title(s, "1 · Strategic Direction & Positioning", "Own 'anything, reliably, within the hour', not 10-minute grocery")
card(s, I(0.55), I(1.55), W - I(1.1), I(1.15), fill=DEEP, line=None)
text(s, I(0.8), I(1.55), W - I(1.6), I(1.15), [[("POSITIONING  ", {"bold": True, "color": GREEN, "size": 13}),
     ("For busy urban households and the local businesses that serve them, Dunzo is the city's trusted 'get anything done' network: anything, from anywhere, reliably within the hour, without the dark-store bill.", {"color": "FFFFFF", "size": 14})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.08)
rows = [["", "Jan 2022 (actual path)", "Revival path (from Jan 2022)"],
        ["Core promise", "19-minute grocery from own dark stores", "Anything picked up and dropped, reliably in 30–60 min"],
        ["Assets", "Own dark stores + inventory", "Asset-light: partner kiranas and Reliance stores as supply"],
        ["Revenue engine", "Grocery basket margin, heavy discounts", "Task fees, membership, B2B delivery contracts, store commission"],
        ["Geography", "Many cities at once", "Bengaluru first, then 2 metros only when contribution-positive"],
        ["Capital use", "Upfront burn to buy density", "Tranches released against margin milestones"]]
tbl(s, I(0.55), I(2.9), I(8.3), rows, [I(1.9), I(3.0), I(3.4)], size=11.5)
x0 = I(9.05); w0 = W - x0 - I(0.55)
card(s, x0, I(2.9), w0, I(4.0), fill=TINT, line=None)
text(s, x0 + I(0.25), I(3.0), w0 - I(0.4), I(3.8), [[("What stays", {"bold": True, "color": DEEP, "size": 13})],
     [("The 'Dunzo it' brand, the hyperlocal pick-and-drop model, the rider network, Bengaluru trust", {"size": 11.5})],
     [("", {"size": 5})],
     [("What we confront, not avoid", {"bold": True, "color": CORAL, "size": 13})],
     [("Blinkit, Zepto and Instamart stay richer. We don't outspend them on speed. We win where a catalogue can't: custom errands, local stores and B2B.", {"size": 11.5})]],
     margin=0, spacing=1.1, para_space=3)
foot(s, 1)

# 2 MARKET & CUSTOMER + COMPETITION
s = blank(prs); title(s, "2 · Market, Customer & Competitive Differentiation", "Three customers, one network, fuller rider hours")
segs = [("FaUsers", "Urban households (B2C)", "Bengaluru professionals and families: forgotten keys, documents, medicines, home-cooked tiffins, repairs. Need: trust and 'anything'.", "Peaks evenings and weekends"),
        ("FaStore", "Neighbourhood stores (supply)", "Kiranas, pharmacies and Reliance Fresh / Smart stores gain delivery without building fleets. Dunzo earns a commission per order.", "Peaks mornings"),
        ("FaBriefcase", "Local businesses (B2B)", "D2C brands, cloud kitchens, labs and pharmacies need same-day, in-city delivery on contract.", "Peaks weekday daytime")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (icn, h, b, pk) in enumerate(segs):
    x = I(0.55) + i * (cw + I(0.15)); card(s, x, I(1.55), cw, I(2.6), fill=TINT, line=None)
    ic(s, x + I(0.2), I(1.72), I(0.58), icn, circle=GREEN if i == 2 else DEEP)
    text(s, x + I(0.95), I(1.72), cw - I(1.05), I(0.58), h, size=14, bold=True, color=DEEP, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(0.2), I(2.42), cw - I(0.35), I(1.2), b, size=11.3, color=INK, margin=0, spacing=1.08)
    text(s, x + I(0.2), I(3.7), cw - I(0.35), I(0.35), "→ " + pk, size=11, bold=True, color=GREEN, margin=0)
rows = [["", "Blinkit / Zepto / Instamart", "Revived Dunzo"],
        ["What they sell", "A fixed catalogue, in 10–20 min", "Anything in the city, in 30–60 min"],
        ["Cost structure", "Dark stores + inventory (capex-heavy)", "Partner stores + riders (asset-light)"],
        ["Who they serve", "Grocery shoppers", "Households + local stores + local businesses"],
        ["Moat", "Density and deep capital", "Trust, flexibility, B2B contracts, merchant network"]]
tbl(s, I(0.55), I(4.3), I(8.6), rows, [I(1.7), I(3.4), I(3.5)], size=11, hl=(4,))
card(s, I(9.35), I(4.3), W - I(9.9), I(2.6), fill=DEEP, line=None)
text(s, I(9.55), I(4.4), W - I(10.3), I(2.4), [[("Why it's defensible", {"bold": True, "color": GREEN, "size": 13})],
     [("Rivals optimise catalogue speed. Matching 'anything' would force them to unbundle their dark-store model. The combined demand curve (B2C evenings, stores mornings, B2B daytime) raises rider utilisation, which is the one cost lever that matters.", {"color": "FFFFFF", "size": 11.3})]],
     margin=0, spacing=1.08, para_space=4)
foot(s, 2)

# 3 BUSINESS MODEL + FINANCIAL VIABILITY
s = blank(prs); title(s, "3 · Business Model & Financial Viability", f"Every order line earns money; break-even by month {M['be_month']}*")
rows = [["Order line*", "Mix", "Revenue / order", "Rider cost", "Other var.", "Contribution"]]
for k in M["mix"]:
    rows.append([k, f"{M['mix'][k]*100:.0f}%", f"₹{M['rev'][k]}", f"₹{M['rider'][k]}", "₹10", f"₹{M['contrib'][k]}"])
rows.append(["Weighted average", "100%", "", "", "", f"₹{M['wavg']}"])
tbl(s, I(0.55), I(1.55), I(7.6), rows, [I(2.6), I(0.75), I(1.3), I(1.05), I(0.95), I(0.95)], size=11, hl=(4,))
text(s, I(0.55), I(3.6), I(7.6), I(1.3), [[("Pricing*: ", {"bold": True, "color": DEEP}), ("errand fee ₹79 (distance-tiered) · grocery: 10% store commission + ₹25 delivery on a ₹600 basket · B2B ₹55 per batched drop · ", {}),
     ("Dunzo Pass ", {"bold": True}), ("₹149/month for free standard drops (retention, not margin).", {})],
     [("Cost drivers: ", {"bold": True, "color": DEEP}), ("rider pay ₹120/hr; 2.5 orders/hr B2C, 4/hr B2B through batching; ₹10/order for payments, support and promos.", {})]],
     size=11, color=INK, margin=0, spacing=1.1, para_space=4)
cd = CategoryChartData(); cd.categories = [f"M{r['m']}" for r in M["rows"]]; cd.add_series("Monthly EBITDA (₹ cr)", [r["ebitda_cr"] for r in M["rows"]])
card(s, I(8.35), I(1.55), W - I(8.9), I(3.4), fill="FFFFFF")
text(s, I(8.55), I(1.65), I(4.2), I(0.3), "MONTHLY EBITDA, ₹ CR (MODEL*)", size=10.5, bold=True, color=CORAL, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(8.45), I(1.95), W - I(9.1), I(2.95), cd); ch = gf.chart
ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(9)
pl = ch.plots[0]; pl.gap_width = 40; sr = pl.series[0]; sr.invert_if_negative = False
for i, r in enumerate(M["rows"]):
    pt = sr.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(GREEN if r["ebitda_cr"] >= 0 else CORAL)
ch.value_axis.major_gridlines.format.line.color.rgb = rgb("E3ECE8"); ch.value_axis.tick_labels.font.size = Pt(9); ch.category_axis.tick_labels.font.size = Pt(8)
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
stats = [(f"₹{M['wavg']}", "contribution per order"), (f"~{M['be_orders_day']/1000:.0f}k/day", "break-even orders, 3 cities"),
         (f"₹{M['cum_burn_cr']} cr", "cumulative burn to break-even"), ("₹1,802 cr", "actual FY23 loss, for scale")]
sw = (W - I(1.1) - I(0.45)) / 4
for i, (v, l) in enumerate(stats):
    x = I(0.55) + i * (sw + I(0.15)); card(s, x, I(5.15), sw, I(1.75), fill=TINT if i < 3 else "FFF1EC", line=None)
    text(s, x + I(0.2), I(5.25), sw - I(0.3), I(0.7), v, size=28, bold=True, color=DEEP if i < 3 else CORAL, margin=0)
    text(s, x + I(0.2), I(5.95), sw - I(0.3), I(0.8), l, size=11.5, color=INK, margin=0)
foot(s, 3)

# 4 MARKETING & GROWTH + OPERATIONS & CAPABILITIES
s = blank(prs); title(s, "4 · Marketing & Growth · Operations & Capabilities", "Grow through merchants and businesses, not discounts")
mk = [("Bring 'Dunzo it' back", "Trust campaign in Bengaluru: 'Anything. Reliably.' Real errands told as stories (tiffins, documents, medicines), plus a reliability guarantee: on time, or the fee is refunded"),
      ("Merchant-led acquisition", "Every partner store shows 'Order on Dunzo' at the counter and in WhatsApp catalogues. Stores bring their own customers to the app"),
      ("B2B sales motion", "A 6-person sales team signs D2C brands, labs, pharmacies and cloud kitchens on monthly delivery contracts. Revenue is predictable"),
      ("Retention", "Dunzo Pass, saved 'regular errands' (weekly tiffin, monthly prescriptions) and referral credit. Growth metrics: repeat rate, orders per user, CAC payback ≤ 3 months")]
for i, (h, b) in enumerate(mk):
    y = I(1.55) + i * I(1.33)
    card(s, I(0.55), y, I(6.15), I(1.22), fill=TINT, line=None)
    text(s, I(0.78), y + I(0.08), I(5.8), I(1.1), [[(h, {"bold": True, "color": DEEP, "size": 13})], [(b, {"size": 11, "color": INK})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
x0 = I(6.9); w0 = W - x0 - I(0.55)
card(s, x0, I(1.55), w0, I(5.35), fill=DEEP, line=None)
text(s, x0 + I(0.25), I(1.7), w0 - I(0.45), I(5.1), [[("Operations & capabilities needed", {"bold": True, "color": GREEN, "size": 14})],
     [("• Close dark stores. Sublet or exit leases and liquidate stock (one-time cash released)", {"color": "FFFFFF", "size": 11.5})],
     [("• Partner-store integration: stock-sync API or tablet for kiranas, plus a Reliance retail integration", {"color": "FFFFFF", "size": 11.5})],
     [("• Rider network: zone-based shifts, B2B batching algorithm, demand-smoothing across three customer types", {"color": "FFFFFF", "size": 11.5})],
     [("• Talent: retain co-founders on milestone-linked vesting. Hire a CFO with a unit-economics mandate and a B2B sales lead", {"color": "FFFFFF", "size": 11.5})],
     [("• Governance: board-approved operating plan with Reliance; capital in tranches linked to contribution margin", {"color": "FFFFFF", "size": 11.5})]],
     margin=0, spacing=1.1, para_space=6)
foot(s, 4)

# 5 IMPLEMENTATION ROADMAP
s = blank(prs); title(s, "5 · Implementation Roadmap", "Money unlocks only when each milestone is met")
ph = [("0–6 months · Reset", ["Freeze new dark stores; exit 70% of leases", "Sign 1,500 partner stores in Bengaluru", "Launch per-task pricing + Dunzo Pass", "Sign 100 B2B accounts"], "Milestone: contribution ≥ ₹0 per order"),
      ("6–12 months · Prove", ["Rider batching live; B2B 25% of orders", "Reliability guarantee at ≥95% on-time", "Exit remaining dark stores", "Monthly burn down 70%+"], "Milestone: ₹15+/order contribution"),
      (f"12–24 months · Scale", ["Replicate in Mumbai + Delhi NCR", "50k → 90k orders/day*", f"Break-even month {M['be_month']}*", "Plan an IPO or strategic round from strength"], "Milestone: EBITDA positive")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (h, bl, ms) in enumerate(ph):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.55), cw, I(3.55), fill=TINT, line=None)
    text(s, x + I(0.25), I(1.7), cw - I(0.4), I(0.4), h, size=15, bold=True, color=DEEP, margin=0)
    text(s, x + I(0.25), I(2.2), cw - I(0.4), I(2.1), bullets(bl, size=11.5), margin=0, spacing=1.1, para_space=4)
    card(s, x + I(0.2), I(4.3), cw - I(0.4), I(0.65), fill="FFFFFF")
    text(s, x + I(0.35), I(4.3), cw - I(0.7), I(0.65), ms, size=11.5, bold=True, color=GREEN, anchor=MSO_ANCHOR.MIDDLE, margin=0)
rk = [("Merchants resist sharing stock data", "Tablet app, a commission below aggregators, and a 90-day free trial"),
      ("Rivals price-cut B2C errands", "Don't match. Lean on B2B contracts and the reliability guarantee"),
      ("Reliance strategic conflict", "Make Reliance stores an anchor supply partner, written into the operating plan")]
card(s, I(0.55), I(5.25), W - I(1.1), I(1.65), fill="FFFFFF")
text(s, I(0.8), I(5.32), I(3), I(0.3), "KEY RISKS → MITIGATION", size=11, bold=True, color=CORAL, margin=0)
for i, (r, m) in enumerate(rk):
    x = I(0.8) + i * I(4.05)
    text(s, x, I(5.65), I(3.85), I(1.2), [[(r, {"bold": True, "size": 11.5, "color": DEEP})], [("→ " + m, {"size": 11, "color": INK})]], margin=0, spacing=1.08)
foot(s, 5)

# APPENDIX
s = blank(prs); title(s, "Appendix", "Assumptions and sources")
src = ["Assumptions (*): order mix 35/40/25; ₹600 grocery basket at 10% commission + ₹25 fee; errand fee ₹79; B2B ₹55/drop; rider ₹120/hr at 2.5 (B2C) or 4 (B2B) orders/hr; ₹10/order other variable; fixed costs ₹4 cr/month after restructuring; orders ramp from 20k to 90k/day over 24 months; contribution ramps from ₹8 to steady state by month 12. Illustrative, set as at the Jan-2022 decision point.",
       "Round 1 sources: FY23 loss ₹1,801.8 cr on revenue ₹226.6 cr (PageTwentyOne, citing filings); Dunzo Daily, the Reliance stake and co-founder exits (The Founder Nation, citing Inc42 and ET); ~₹230 loss per Dunzo Daily order (Business Today via MarkHub24).",
       "Competitor positions (Blinkit backed by Eternal, Zepto's dedicated dark-store rounds, Instamart on Swiggy's fleet): The Founder Nation (2026).",
       "Break-even = fixed costs ÷ weighted contribution ÷ 30 days = ₹4 cr ÷ ₹21.9 ÷ 30 ≈ 61k orders/day."]
text(s, I(0.55), I(1.55), I(12.2), I(5.3), bullets(src, size=12), spacing=1.12, para_space=10, margin=0)
foot(s, "A", "Team analysis.")
out = os.path.join(HERE, "AshishBommera_Round2_SecondServing.pptx"); prs.save(out); print(out)
