import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
ICON = os.path.join(HERE, "..", "tools", "icons")
def ic(n, c): return os.path.join(ICON, f"{n}_{c}.png")

TEAM = os.environ.get("TEAM", "TeamName"); INST = os.environ.get("INST", "InstituteName")
DEEP, GREEN, CORAL, INK, MUTED, TINT, LINE = "0E3B2E", "00A676", "E4572E", "17211D", "5D6B66", "EEF5F2", "D5E2DC"
prs = new_deck()

def icon_circle(s, x, y, d, name, circle=DEEP, pad=0.25):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL)
    p = d * pad; s.shapes.add_picture(ic(name, "FFFFFF"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE):
    return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, kicker, t):
    text(s, I(0.55), I(0.38), I(12), I(0.3), kicker.upper(), size=11, bold=True, color=GREEN, margin=0)
    text(s, I(0.55), I(0.68), I(12.3), I(0.65), t, size=28, bold=True, color=DEEP, spacing=0.95, margin=0)
def footer(s, n):
    text(s, I(0.55), I(7.08), I(10), I(0.25), f"{TEAM} · Second Serving, IIM Guwahati · Round 1: Diagnose & Reimagine", size=9, color=MUTED, margin=0)
    text(s, I(12.2), I(7.08), I(0.6), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)

# =============== COVER ===============
s = blank(prs); box(s, 0, 0, W, H, fill=DEEP)
s.shapes.add_picture(ic("FaMotorcycle", "1D5947"), int(I(8.75)), int(I(1.6)), int(I(4.1)), int(I(4.1)))
text(s, I(0.7), I(1.75), I(8), I(0.35), "SECOND SERVING · BUSINESS REVIVAL CASE · ROUND 1", size=13, bold=True, color=GREEN, margin=0)
text(s, I(0.7), I(2.25), I(7.9), I(2.0), "Dunzo: the errand network that fought someone else's war", size=40, bold=True,
     color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.7), I(4.45), I(7.2), I(0.8), "Why India's first hyperlocal brand failed, and the decision that should have gone differently",
     size=17, color="B9D3C8", spacing=1.1, margin=0)
text(s, I(0.7), I(6.3), I(8), I(0.4), f"Team {TEAM}  ·  {INST}", size=15, bold=True, color="FFFFFF", margin=0)

# =============== 1. EXECUTIVE SUMMARY ===============
s = blank(prs)
title(s, "1 · Executive Summary", "Dunzo didn't lose to its rivals. It lost by fighting on their terms")
# left: the business
card(s, I(0.55), I(1.55), I(5.6), I(5.35), fill=TINT, line=None)
text(s, I(0.8), I(1.7), I(5.2), I(0.3), "THE BUSINESS", size=11, bold=True, color=GREEN, margin=0)
facts = [("Value proposition", "'Get anything done': pick up, buy or drop almost anything across the city, on demand"),
         ("Business model", "Asset-light rider network earning delivery and task fees, plus merchant commissions"),
         ("Target customers", "Time-poor urban households and professionals, starting in Bengaluru"),
         ("Market position", "Category creator ('Dunzo it' became a verb). Backed by Google, later Reliance (25.8%). $450 M+ raised"),
         ("Competition", "Swiggy Genie in errands. From 2021, Blinkit, Zepto and Instamart in 10–20 min grocery")]
yy = I(2.08)
for k, v in facts:
    text(s, I(0.8), yy, I(1.6), I(0.9), k, size=12, bold=True, color=DEEP, margin=0, spacing=1.0)
    text(s, I(2.45), yy, I(3.55), I(0.9), v, size=12, color=INK, margin=0, spacing=1.05)
    yy += I(0.95)
# right top: turning points
x0 = I(6.4); wR = W - x0 - I(0.55)
card(s, x0, I(1.55), wR, I(2.55))
text(s, x0 + I(0.25), I(1.7), wR - I(0.4), I(0.3), "KEY TURNING POINTS", size=11, bold=True, color=GREEN, margin=0)
tl = [("2014", "WhatsApp errand group", DEEP), ("Aug 2021", "Dunzo Daily: 19-min dark-store grocery", CORAL),
      ("Jan 2022", "Reliance invests ~$200 M", CORAL), ("FY23", "₹1,802 cr loss on ₹227 cr revenue", CORAL),
      ("Jan 2025", "App offline, stake written off", DEEP)]
lx = x0 + I(0.45); lw = wR - I(0.9); ly = I(2.55)
box(s, lx, ly, lw, Emu(19050), fill=LINE)
step = lw / (len(tl) - 1)
for i, (d, t, c) in enumerate(tl):
    cx = lx + int(step * i)
    box(s, cx - I(0.1), ly - I(0.09), I(0.2), I(0.2), fill=c, shape=MSO_SHAPE.OVAL)
    text(s, cx - I(0.62), ly + I(0.2), I(1.24), I(0.3), d, size=12, bold=True, color=c, align=PP_ALIGN.CENTER, margin=0)
    text(s, cx - I(0.62), ly + I(0.5), I(1.24), I(0.95), t, size=10.5, color=INK, align=PP_ALIGN.CENTER, margin=0, spacing=1.02)
# right bottom: revival thesis
card(s, x0, I(4.3), wR, I(2.6), fill=DEEP, line=None)
icon_circle(s, x0 + I(0.3), I(4.55), I(0.62), "FaLightbulb", circle=GREEN)
text(s, x0 + I(1.1), I(4.5), wR - I(1.3), I(0.7), "Our revival thesis: stay the network, sell the network", size=16, bold=True, color="FFFFFF", anchor=MSO_ANCHOR.MIDDLE, margin=0)
text(s, x0 + I(0.3), I(5.35), wR - I(0.55), I(1.45),
     "Dunzo's moat was a trusted, asset-light network, not catalogue speed. At the Jan 2022 funding moment it should have fulfilled grocery "
     "from partner stores instead of building dark stores, sold rider capacity to businesses, and priced its 'anything' promise. "
     "That means competing where better-funded rivals were weakest.", size=12.5, color="DCEBE5", spacing=1.1, margin=0)
footer(s, 1)

# =============== 2. WHY DID IT FAIL ===============
s = blank(prs)
title(s, "2 · Why Did It Fail?", "The symptoms were financial. The root cause was strategic")
card(s, I(0.55), I(1.55), I(4.1), I(3.75), fill=TINT, line=None)
text(s, I(0.8), I(1.68), I(3.7), I(0.3), "SYMPTOMS · FY23 (₹ CRORE)", size=11, bold=True, color=CORAL, margin=0)
cd = CategoryChartData(); cd.categories = ["Revenue", "Net loss"]; cd.add_series("FY23", (226.6, 1801.8))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(0.7), I(1.95), I(3.8), I(2.45), cd); ch = gf.chart
ch.has_legend = False; ch.has_title = False
pl = ch.plots[0]; pl.gap_width = 60; pl.has_data_labels = True
dl = pl.data_labels; dl.number_format = '₹#,##0'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(13); dl.font.bold = True; dl.font.name = FONT; dl.font.color.rgb = rgb(INK)
for idx, col in enumerate([GREEN, CORAL]):
    pt = pl.series[0].points[idx]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 2200; va.minimum_scale = 0
ca = ch.category_axis; ca.tick_labels.font.size = Pt(12); ca.tick_labels.font.name = FONT; ca.tick_labels.font.color.rgb = rgb(INK)
ca.format.line.color.rgb = rgb(LINE)
text(s, I(0.8), I(4.45), I(3.65), I(0.8), "~₹230 lost per Dunzo Daily order · salaries delayed ~18 months · vendor dues",
     size=11.5, color=INK, spacing=1.08, margin=0)
chain = [("FaChessKnight", "Strategy · the root", "Abandoned its moat", "Swapped 'fetch anything' for a catalogue-speed race against cross-subsidised Blinkit, $1 B+ Zepto and Instamart"),
         ("FaWarehouse", "Unit economics", "Fixed costs ahead of density", "Dark stores and inventory paid for before orders came. Too few orders per store meant every order lost money"),
         ("FaSackDollar", "Capital & governance", "One backer, overlapping goals", "Reliance (25.8%) ran its own grocery play. Follow-on money never came"),
         ("FaUserSlash", "Leadership", "Bandwidth drained", "3 of 4 co-founders left by 2023–24, and the team shrank to ~50 people")]
cx = I(4.85); cwid = W - cx - I(0.55); ry = I(1.55); rh = I(0.84); rg = I(0.1)
text(s, cx, ry - I(0.02), cwid, I(0.3), "", size=1)
for i, (n, k, t, b) in enumerate(chain):
    y = ry + i * (rh + rg)
    card(s, cx, y, cwid, rh, fill="FFFFFF", line=CORAL if i == 0 else LINE)
    icon_circle(s, cx + I(0.18), y + (rh - I(0.56)) / 2, I(0.56), n, circle=CORAL if i == 0 else DEEP)
    text(s, cx + I(0.95), y, I(2.45), rh, [[(k.upper(), {"size": 9.5, "bold": True, "color": CORAL if i == 0 else GREEN})],
         [(t, {"size": 13, "bold": True, "color": DEEP})]], anchor=MSO_ANCHOR.MIDDLE, spacing=1.0, margin=0)
    text(s, cx + I(3.45), y, cwid - I(3.6), rh, b, size=11.5, color=INK, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05, margin=0)
# bottom insights
bt = [("Incorrect assumption", "That speed would win grocery loyalty. In practice price, assortment and density won, and those reward the deepest pocket", DEEP),
      ("Missed opportunity", "Its trusted rider network could have served merchants and partner stores instead of competing with them", DEEP),
      ("Critical point: Jan 2022", "With $200 M and a retail partner in hand, Dunzo committed to its own dark stores. This is where we intervene", CORAL)]
bw = (W - I(1.1) - I(0.3)) / 3
for i, (h, b, c) in enumerate(bt):
    x = I(0.55) + i * (bw + I(0.15))
    card(s, x, I(5.5), bw, I(1.42), fill="FFF3EF" if c == CORAL else TINT, line=None)
    text(s, x + I(0.22), I(5.6), bw - I(0.4), I(1.3), [[(h, {"bold": True, "color": c, "size": 13})], [(b, {"size": 11.5, "color": INK})]],
         spacing=1.06, margin=0, para_space=3)
footer(s, 2)

# =============== 3. WHAT COULD HAVE BEEN DONE DIFFERENTLY ===============
s = blank(prs)
title(s, "3 · What Could Have Been Done Differently?", "Three priorities from Jan 2022: stay the network, sell it")
moves = [("FaStore", "1  Orchestrate stock, don't own it",
          "Fulfil grocery from partner kiranas and Reliance stores, with Dunzo as the pick-and-drop layer. Promise a reliable 30–40 min, not 10.",
          "Dark-store capex → near zero"),
         ("FaBriefcase", "2  Sell the network to businesses",
          "'Dunzo for Business': same-day hyperlocal delivery for D2C brands, pharmacies and restaurants, filling idle off-peak rider time.",
          "Higher utilisation, steadier revenue"),
         ("FaTags", "3  Price the 'anything' promise",
          "Per-task pricing for custom errands plus a membership. Win density in Bengaluru + 2 metros before expanding, with cash released in margin-linked tranches.",
          "Contribution-positive core zones")]
mw = (W - I(1.1) - I(0.3)) / 3; my = I(1.55); mh = I(2.75)
for i, (n, t, b, o) in enumerate(moves):
    x = I(0.55) + i * (mw + I(0.15))
    card(s, x, my, mw, mh)
    icon_circle(s, x + I(0.22), my + I(0.22), I(0.62), n, circle=GREEN if i == 0 else DEEP)
    text(s, x + I(0.22), my + I(0.95), mw - I(0.4), I(0.4), t, size=14.5, bold=True, color=DEEP, margin=0)
    text(s, x + I(0.22), my + I(1.35), mw - I(0.4), I(0.95), b, size=11.5, color=INK, spacing=1.06, margin=0)
    box(s, x + I(0.22), my + mh - I(0.45), mw - I(0.44), I(0.3), fill=TINT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
    text(s, x + I(0.35), my + mh - I(0.45), mw - I(0.6), I(0.3), "→  " + o, size=11, bold=True, color=GREEN, anchor=MSO_ANCHOR.MIDDLE, margin=0)
# roadmap + risks + metrics
ry = I(4.5); rhh = I(2.42)
rw1 = I(5.6); rw2 = I(3.25); rw3 = W - I(1.1) - rw1 - rw2 - I(0.3)
card(s, I(0.55), ry, rw1, rhh, fill=TINT, line=None)
text(s, I(0.78), ry + I(0.12), rw1, I(0.3), "IMPLEMENTATION ROADMAP", size=11, bold=True, color=GREEN, margin=0)
rm = [("0–6 months", "Freeze new dark stores. Sign 500 partner stores in Bengaluru. Launch per-task pricing"),
      ("6–12 months", "Dunzo for Business with 50 anchor merchants. Membership live. Exit loss-making zones"),
      ("12–18 months", "Core zones contribution-positive. Replicate in 2 metros, with capital released by tranche")]
yy = ry + I(0.5)
for t, b in rm:
    box(s, I(0.8), yy + I(0.07), I(0.14), I(0.14), fill=GREEN, shape=MSO_SHAPE.OVAL)
    text(s, I(1.05), yy, I(1.35), I(0.6), t, size=11.5, bold=True, color=DEEP, margin=0)
    text(s, I(2.4), yy, rw1 - I(2.05), I(0.6), b, size=11, color=INK, margin=0, spacing=1.04)
    yy += I(0.62)
x2 = I(0.55) + rw1 + I(0.15)
card(s, x2, ry, rw2, rhh, fill="FFF3EF", line=None)
text(s, x2 + I(0.22), ry + I(0.12), rw2, I(0.3), "KEY RISKS → MITIGATION", size=11, bold=True, color=CORAL, margin=0)
text(s, x2 + I(0.22), ry + I(0.5), rw2 - I(0.4), rhh - I(0.6),
     [[("Partner stock-outs ", {"bold": True}), ("→ multi-store routing", {})],
      [("Rivals' price war ", {"bold": True}), ("→ don't match it; win on flexibility", {})],
      [("Reliance misalignment ", {"bold": True}), ("→ agreed operating plan", {})]], size=11, color=INK, spacing=1.06, para_space=6, margin=0)
x3 = x2 + rw2 + I(0.15)
card(s, x3, ry, rw3, rhh, fill=DEEP, line=None)
text(s, x3 + I(0.22), ry + I(0.12), rw3, I(0.3), "SUCCESS METRICS", size=11, bold=True, color=GREEN, margin=0)
text(s, x3 + I(0.22), ry + I(0.5), rw3 - I(0.4), rhh - I(0.6),
     [[("Contribution margin per order > 0", {})], [("Orders per rider-hour ↑", {})], [("B2B share of revenue ≥ 30%", {})], [("Monthly burn ↓ 60%+", {})]],
     size=11, color="FFFFFF", spacing=1.06, para_space=6, margin=0)
footer(s, 3)

# =============== APPENDIX ===============
s = blank(prs)
title(s, "Appendix", "Sources and derivations")
src = [("Financials & shutdown", "FY23 loss ₹1,801.8 cr on revenue ₹226.6 cr; app offline Jan 2025; Reliance write-off. PageTwentyOne, 'Why Did Dunzo Fail?', citing company filings."),
       ("Per-order loss", "~₹230 loss per Dunzo Daily order. Business Today (Apr 2023), via MarkHub24, 'Dunzo's Hyperlocal Delivery and Task Model (2015–2025)'."),
       ("Timeline & capital", "Dunzo Daily (Aug 2021, 19-min); Reliance ~$200 M for 25.8% (Jan 2022); $450 M+ raised; co-founder exits; ~18 months unpaid salaries; ~50 staff by 2024. The Founder Nation, citing Inc42, Storyboard18, ET."),
       ("Competitor capital", "Blinkit cross-subsidy (Eternal), Zepto $1 B+ raised, Instamart on Swiggy logistics. The Founder Nation, citing Eternal IR and Inc42."),
       ("Academic framing", "'Understanding the Decline of Dunzo: A Case Study of Internal Strategic and Operational Failures', ResearchGate (2025)."),
       ("Derived", "'₹8 lost per ₹1 earned' = 1,801.8 ÷ 226.6 ≈ 7.95. Stat callouts are rounded.")]
yy = I(1.6)
for h, b in src:
    text(s, I(0.55), yy, I(2.6), I(0.75), h, size=13, bold=True, color=DEEP, margin=0)
    text(s, I(3.2), yy, I(9.55), I(0.75), b, size=12.5, color=INK, spacing=1.08, margin=0)
    yy += I(0.88)
footer(s, "A")

out = os.path.join(HERE, f"{TEAM.replace(' ', '')}_Round1_SecondServing.pptx"); prs.save(out); print(out)
