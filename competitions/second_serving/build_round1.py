import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt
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
stats = [("$450 M+", "raised, including Reliance's\n25.8% stake (Jan 2022)", DEEP),
         ("₹1,802 cr", "loss in FY23 on just\n₹227 cr of revenue", CORAL),
         ("₹8", "lost for every ₹1\nearned in FY23", CORAL),
         ("Jan 2025", "app goes offline. Reliance\nwrites off its stake", DEEP)]
sw = I(2.92); gx = I(0.22)
for i, (n, l, c) in enumerate(stats):
    x = I(0.55) + i * (sw + gx)
    card(s, x, I(1.6), sw, I(1.55), fill=TINT, line=None)
    text(s, x + I(0.25), I(1.7), sw - I(0.4), I(0.7), n, size=34, bold=True, color=c, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(0.25), I(2.42), sw - I(0.4), I(0.65), l, size=12.5, color=INK, spacing=1.05, margin=0)
blocks = [("FaMagnifyingGlass", DEEP, "Diagnosis",
           "Dunzo's edge was a trusted, asset-light network that fetched anything. In 2021 it entered dark-store grocery, a race won by balance sheets, against cross-subsidised rivals."),
          ("FaCalendarXmark", CORAL, "Intervention point: Jan 2022",
           "With $200 M and a retail giant on board, Dunzo chose to build its own stores. That fixed its costs and locked in dependence on future funding."),
          ("FaLightbulb", GREEN, "Our answer: stay the network, sell the network",
           "Fulfil from partner stores, not dark stores. Sell rider capacity to businesses. Price the 'anything' promise. Release cash only against margin milestones.")]
bw = I(3.96); bg = I(0.225)
for i, (n, c, t, b) in enumerate(blocks):
    x = I(0.55) + i * (bw + bg)
    card(s, x, I(3.4), bw, I(3.45))
    icon_circle(s, x + I(0.28), I(3.65), I(0.68), n, circle=c)
    text(s, x + I(0.28), I(4.5), bw - I(0.5), I(0.7), t, size=16, bold=True, color=DEEP, spacing=1.0, margin=0)
    text(s, x + I(0.28), I(5.2), bw - I(0.5), I(1.6), b, size=13, color=INK, spacing=1.1, margin=0)
footer(s, 1)

# =============== 2. WHY DID IT FAIL ===============
s = blank(prs)
title(s, "2 · Why Did It Fail?", "One strategic choice set off a chain that money could not break")
# chart card
card(s, I(0.55), I(1.6), I(4.3), I(5.25), fill=TINT, line=None)
text(s, I(0.8), I(1.78), I(3.9), I(0.35), "THE SYMPTOM · FY23 (₹ CRORE)", size=11, bold=True, color=CORAL, margin=0)
cd = CategoryChartData(); cd.categories = ["Revenue", "Net loss"]; cd.add_series("FY23", (226.6, 1801.8))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(0.7), I(2.15), I(4.0), I(3.35), cd); ch = gf.chart
ch.has_legend = False; ch.has_title = False
pl = ch.plots[0]; pl.gap_width = 60; pl.has_data_labels = True
dl = pl.data_labels; dl.number_format = '₹#,##0.0'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(14); dl.font.bold = True; dl.font.name = FONT; dl.font.color.rgb = rgb(INK)
for idx, col in enumerate([GREEN, CORAL]):
    pt = pl.series[0].points[idx]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 2100; va.minimum_scale = 0
ca = ch.category_axis; ca.tick_labels.font.size = Pt(13); ca.tick_labels.font.name = FONT; ca.tick_labels.font.color.rgb = rgb(INK)
ca.format.line.color.rgb = rgb(LINE); ca.has_major_gridlines = False
text(s, I(0.8), I(5.6), I(3.85), I(1.15),
     "Loss was 8× revenue. Each Dunzo Daily order reportedly lost ~₹230. Salaries were delayed ~18 months before shutdown.",
     size=12.5, color=INK, spacing=1.1, margin=0)
# causal chain
chain = [("FaChessKnight", "Strategy · the root", "Abandoned its moat",
          "Swapped a flexible 'fetch anything' network for a catalogue-speed race against Blinkit (food cash flow), Zepto ($1 B+) and Instamart (Swiggy's fleet)."),
         ("FaWarehouse", "Unit economics", "Fixed costs ran ahead of density",
          "Dark stores and inventory are paid for before orders arrive. Too few orders per store meant every order lost money."),
         ("FaSackDollar", "Capital & governance", "One backer, overlapping interests",
          "Reliance (25.8%) ran its own grocery play. Follow-on money never came, leaving stores stranded and dues piling up."),
         ("FaUserSlash", "Leadership", "Bandwidth drained when it mattered",
          "3 of 4 co-founders left by 2023–24. The team shrank to ~50 people by 2024.")]
cx = I(5.1); cwid = W - cx - I(0.55); ry = I(1.6); rh = I(1.18); rg = I(0.17)
for i, (n, k, t, b) in enumerate(chain):
    y = ry + i * (rh + rg)
    card(s, cx, y, cwid, rh, fill="FFFFFF", line=CORAL if i == 0 else LINE)
    icon_circle(s, cx + I(0.22), y + (rh - I(0.66)) / 2, I(0.66), n, circle=CORAL if i == 0 else DEEP)
    text(s, cx + I(1.1), y + I(0.12), I(2.35), rh - I(0.2), [[(k.upper(), {"size": 10, "bold": True, "color": CORAL if i == 0 else GREEN})],
         [(t, {"size": 14, "bold": True, "color": DEEP})]], anchor=MSO_ANCHOR.MIDDLE, spacing=1.02, margin=0)
    text(s, cx + I(3.55), y + I(0.1), cwid - I(3.75), rh - I(0.2), b, size=12, color=INK, anchor=MSO_ANCHOR.MIDDLE, spacing=1.08, margin=0)
    if i < 3:
        s.shapes.add_picture(ic("FaArrowDown", "00A676"), int(cx + I(0.45)), int(y + rh + I(0.005)), int(I(0.16)), int(I(0.16)))
footer(s, 2)

# =============== 3. WHAT COULD HAVE BEEN DONE DIFFERENTLY ===============
s = blank(prs)
title(s, "3 · What Could Have Been Done Differently?", "Stay the network, sell the network: four moves from Jan 2022")
moves = [("FaStore", "Orchestrate stock, don't own it",
          "Route grocery orders to partner kiranas and Reliance stores, with Dunzo as the pick-and-drop layer. Promise a reliable 30–40 minutes, not 10.",
          "Dark-store capex → near zero"),
         ("FaBriefcase", "Sell the network to businesses",
          "'Dunzo for Business': same-day hyperlocal delivery for D2C brands, pharmacies and restaurants, filling idle off-peak rider time.",
          "Higher rider utilisation, steadier revenue"),
         ("FaTags", "Price the 'anything' promise",
          "Per-task pricing for custom errands, plus a membership for standard drops. Win density in Bengaluru + 2 metros before expanding.",
          "Contribution-positive orders in core zones"),
         ("FaShieldHalved", "Govern the cash",
          "Release the $200 M in tranches tied to margin milestones, with an agreed plan with Reliance, founder vesting refreshes and 24 months of runway.",
          "Burn bounded, founders retained")]
mw = I(6.0); mh = I(2.18); mg = I(0.23)
for i, (n, t, b, o) in enumerate(moves):
    r, c = divmod(i, 2); x = I(0.55) + c * (mw + mg); y = I(1.6) + r * (mh + I(0.22))
    card(s, x, y, mw, mh)
    icon_circle(s, x + I(0.25), y + I(0.25), I(0.7), n, circle=GREEN if i == 0 else DEEP)
    text(s, x + I(1.15), y + I(0.25), mw - I(1.35), I(0.7), t, size=17, bold=True, color=DEEP, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(1.15), y + I(0.95), mw - I(1.4), I(0.85), b, size=12.5, color=INK, spacing=1.08, margin=0)
    box(s, x + I(1.15), y + mh - I(0.48), mw - I(1.4), I(0.32), fill=TINT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
    text(s, x + I(1.3), y + mh - I(0.48), mw - I(1.6), I(0.32), "→  " + o, size=11.5, bold=True, color=GREEN, anchor=MSO_ANCHOR.MIDDLE, margin=0)
yb = I(6.38)
for j, (h, b, c) in enumerate([("What stays", "Hyperlocal 'get anything done' promise · asset-light platform · rider network · Bengaluru trust", DEEP),
                               ("What we confront", "Rivals stay richer. We stop outspending them and compete where they are weak: flexibility and trust", CORAL)]):
    x = I(0.55) + j * (mw + mg)
    card(s, x, yb, mw, I(0.6), fill=TINT, line=None)
    text(s, x + I(0.25), yb, mw - I(0.4), I(0.6), [[(h + "   ", {"bold": True, "color": c, "size": 12.5}), (b, {"size": 11.5, "color": INK})]],
         anchor=MSO_ANCHOR.MIDDLE, spacing=1.02, margin=0)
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

out = os.path.join(HERE, f"{TEAM}_Round1_SecondServing.pptx"); prs.save(out); print(out)
