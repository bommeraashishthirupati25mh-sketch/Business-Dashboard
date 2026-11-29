import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt

NAVY, ORANGE, INK, MUTED, LIGHT, LINE = "0B2545", "F26A1B", "1F2937", "5B6472", "F3F5F8", "D9DEE5"
prs = new_deck(); s = blank(prs)

# Header band
box(s, 0, 0, W, I(1.05), fill=NAVY)
text(s, I(0.4), I(0.12), I(10.6), I(0.5), [[("EUROGRIP PIT CREW", {"bold": True, "size": 24, "color": "FFFFFF"}),
     ("   Tools-first, status-led advocacy for India's 2W mechanics", {"size": 15, "color": "C9D6E8"})]])
text(s, I(0.4), I(0.6), I(10.8), I(0.4), "Case 4 · Mechanic & puncture-shop advocacy ecosystem · Domestic two-wheeler market",
     size=11, color="9FB3CC")
box(s, I(11.35), I(0.25), I(1.6), I(0.55), fill=ORANGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
text(s, I(11.35), I(0.25), I(1.6), I(0.55), "Executive Summary", size=11, bold=True, color="FFFFFF",
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

top = I(1.25); colh = I(4.55)
def col(x, w, title, num):
    box(s, x, top, w, colh, fill=LIGHT)
    box(s, x, top, w, I(0.06), fill=ORANGE)
    text(s, x + I(0.15), top + I(0.12), w - I(0.3), I(0.35),
         [[(num + "  ", {"bold": True, "color": ORANGE, "size": 13}), (title, {"bold": True, "color": NAVY, "size": 13})]])

# Column 1: insight -> design principles
x1, w1 = I(0.4), I(3.75)
col(x1, w1, "What the brand-track tells us", "01")
text(s, x1 + I(0.15), top + I(0.55), w1 - I(0.3), I(2.3), bullets([
    [("Awareness is fine, stocking lags. ", {"bold": True}), ("The gap is conversion, not reach.", {})],
    [("Tools > cash. ", {"bold": True}), ("Functional support now tops mechanics' wish-list, ahead of cash and price incentives.", {})],
    [("Status matters more. ", {"bold": True}), ("Boards, uniforms and merchandise are rising fast in preference.", {})],
    [("Advocacy ≠ inventory. ", {"bold": True}), ("Some non-stockists already recommend Eurogrip.", {})],
], size=10.5), para_space=5)
box(s, x1 + I(0.15), top + I(2.72), w1 - I(0.3), I(1.68), fill="FFFFFF", line=LINE)
text(s, x1 + I(0.25), top + I(2.78), w1 - I(0.5), I(1.6), [
    [("Design principles", {"bold": True, "color": ORANGE, "size": 10.5})],
    [("1. Reward in assets that raise a mechanic's earnings, not one-off cash.", {"size": 10})],
    [("2. Pay for every recommendation, whether or not the shop stocks.", {"size": 10})],
    [("3. Make status visible to the mechanic's own customers.", {"size": 10})],
], para_space=2)

# Column 2: the programme
x2, w2 = I(4.3), I(4.85)
col(x2, w2, "The programme: Join → Earn → Rise", "02")
rows = [
    ("JOIN", "Free in 2 minutes on WhatsApp, or via the nearest Eurogrip dealer. Starter kit: tyre-lever set, valve tool, tubeless plug kit, Pit Crew apron and shop board."),
    ("EARN", "A QR code on every Eurogrip tyre's warranty label. Scanning at fitment earns tool credits. Non-stockists earn a referral credit when a rider registers the warranty with their Crew code."),
    ("REDEEM", "Credits buy only tools: bead breaker, nitrogen inflator, compressor. No cash, so the reward compounds into the mechanic's business."),
    ("RISE", "Bronze, Silver, Gold Master tiers on a rolling 6 months. Gold gets an illuminated sign, a uniform, Eurogrip tubeless and EV-tyre certification, and a 'Find a Pit Crew' listing on Google Maps and eurogriptyres.com that sends riders to the shop."),
]
yy = top + I(0.55)
for tag, body in rows:
    box(s, x2 + I(0.15), yy, I(0.95), I(0.82), fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    text(s, x2 + I(0.15), yy, I(0.95), I(0.82), tag, size=11, bold=True, color="FFFFFF",
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x2 + I(1.18), yy - I(0.02), w2 - I(1.35), I(0.88), body, size=9.5, anchor=MSO_ANCHOR.MIDDLE, spacing=1.02)
    yy += I(0.97)

# Column 3: scale, budget, measurement
x3, w3 = I(9.3), I(3.63)
col(x3, w3, "Scale, cost & proof", "03")
budget = [("Starter kits · 40k × ₹1,200", "₹4.8 cr"), ("Tool-credit pool (paid per tyre)", "₹2.5 cr"),
          ("WhatsApp bot, QR & data", "₹1.0 cr"), ("Dealer-led fitter meets", "₹1.2 cr"),
          ("Certification & Gold events", "₹0.5 cr")]
yy = top + I(0.55)
text(s, x3 + I(0.15), yy, w3 - I(0.3), I(0.45), "Year-1 cost: ₹10 cr, inside the 1.5–2% BU budget*", size=10, bold=True, color=NAVY)
yy += I(0.5)
for k, v in budget:
    text(s, x3 + I(0.15), yy, I(2.55), I(0.25), k, size=9.5)
    text(s, x3 + I(2.6), yy, I(0.9), I(0.25), v, size=9.5, bold=True, align=PP_ALIGN.RIGHT)
    yy += I(0.25)
box(s, x3 + I(0.15), yy + I(0.05), w3 - I(0.3), Emu(9000), fill=LINE)
text(s, x3 + I(0.15), yy + I(0.12), w3 - I(0.3), I(0.3), "Measured every quarter", size=10, bold=True, color=NAVY)
text(s, x3 + I(0.15), yy + I(0.42), w3 - I(0.3), I(1.5), bullets([
    "Scans per mechanic per month, and 90-day active rate",
    "Non-stockist to stockist conversion",
    "Cost per incremental tyre vs. the credit paid",
    "Share of mechanics recommending, from the brand-track",
], size=9.5), para_space=2)

# Bottom rollout strip
by = I(5.95)
box(s, I(0.4), by, I(12.53), I(0.85), fill="FFFFFF", line=LINE)
text(s, I(0.55), by + I(0.06), I(1.4), I(0.75), "Rollout", size=12, bold=True, color=ORANGE, anchor=MSO_ANCHOR.MIDDLE)
phases = [("Q1–Q2 · Pilot", "3 states, 50 dealer clusters, 5k mechanics. Tune credit rates using A/B test vs. control."),
          ("Q3–Q4 · Scale", "40k mechanics in the top 200 towns, recruited through dealer catchments."),
          ("Year 3 · National", "1.5 lakh mechanics. Castrol reached a similar scale (1.5 lakh mechanics and retailers) digitally.")]
px = I(1.75)
for t, b in phases:
    text(s, px, by + I(0.08), I(3.7), I(0.75), [[(t, {"bold": True, "color": NAVY, "size": 10.5})], [(b, {"size": 9.5})]], spacing=1.02)
    px += I(3.75)

text(s, I(0.4), I(6.88), I(12.5), I(0.5),
     "*Budget basis: TVS Srichakra FY26 operating revenue ≈ ₹3,390 cr (sum of quarterly results). Domestic 2W replacement assumed at ~40% (≈₹1,350 cr), "
     "so 1.5–2% gives ₹20–27 cr, of which this programme takes ₹10 cr. Universe: ~1.15 lakh motorcycle repair shops in location datasets (Ken Research) up to ~5 lakh "
     "independent mechanics (industry estimates). Benchmark: Castrol India Fast Scan, 1.5 lakh mechanics and retailers enrolled (Castrol, 2019). "
     "Insights: Eurogrip mechanic brand-track (case brief).", size=7.5, color=MUTED, spacing=1.0)

out = os.path.join(os.path.dirname(__file__), "Eurogrip_PitCrew_ExecSummary.pptx")
prs.save(out); print(out)
