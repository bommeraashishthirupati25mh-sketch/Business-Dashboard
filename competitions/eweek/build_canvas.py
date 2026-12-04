import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt
LEA, SAF, INK, MUTED, TINT, LINE = "6E3518", "D9962B", "231A14", "6E625A", "F7F1EC", "E6D9CF"
prs = new_deck()
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.55), I(0.36), I(12), I(0.3), k.upper(), size=11, bold=True, color=SAF, margin=0)
    text(s, I(0.55), I(0.66), I(12.3), I(0.65), t, size=26, bold=True, color=LEA, margin=0)
def foot(s, n):
    text(s, I(0.55), I(7.08), I(11), I(0.25), "Team Ashish Bommera · ICFAI Business School · E-Week 2026 (Jaipuria Institute of Management, Jaipur) · Round 1: Problem Canvas", size=8.5, color=MUTED, margin=0)
    text(s, I(12.3), I(7.08), I(0.5), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)

# COVER
s = blank(prs); box(s, 0, 0, W, H, fill=LEA)
text(s, I(0.75), I(1.7), I(11), I(0.35), "E-WEEK 2026 · LOCAL TO GLOBAL · ROUND 1: PROBLEM CANVAS", size=13, bold=True, color=SAF, margin=0)
text(s, I(0.75), I(2.2), I(10.5), I(1.9), "Kolhapuri, Verified: taking a GI craft to the world without leaving its makers behind", size=38, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.75), I(4.4), I(10), I(0.8), "The world now knows the Kolhapuri chappal. Our opportunity is to make sure the artisans who make it capture the value.", size=16, color="F0DCCB", spacing=1.1, margin=0)
text(s, I(0.75), I(6.2), I(10), I(0.6), [[("Team: Ashish Bommera  ·  ICFAI Business School", {"bold": True, "color": "FFFFFF", "size": 14})]], margin=0)

# CANVAS
s = blank(prs); title(s, "1 · The Problem Canvas", "A globally famous design, a locally trapped value chain")
blocks = [
 ("PROBLEM", "Kolhapuri chappals have GI protection (2019) and global fame, after a luxury show in 2025 featured a near-identical sandal. Yet most artisans still sell through local traders at commodity prices, while 'Kolhapuri-style' machine-made copies sell worldwide."),
 ("WHO IS AFFECTED", "Leather artisan households in the Kolhapur, Sangli, Satara and Solapur (Maharashtra) and Belagavi, Dharwad, Bagalkot and Bijapur (Karnataka) GI districts, especially younger artisans leaving the craft; also global buyers who can't tell genuine from fake."),
 ("ROOT CAUSES", "• No direct route to global buyers\n• No size grading or comfort standards for foreign feet\n• Tanning and compliance gaps for EU/US import rules\n• No proof of authenticity at the point of sale"),
 ("EXISTING ALTERNATIVES", "Local traders and fairs; state bodies LIDCOM and LIDKAR; one luxury collaboration (Prada × LIDCOM/LIDKAR, Apr 2026) training just 30 artisans. Valuable, but not scalable to a whole craft cluster."),
 ("UNTAPPED OPPORTUNITY", "Global demand for authentic, handmade and sustainable footwear, which the 2025 controversy proved, has no trusted, artisan-owned channel. The story exists, but the supply chain to sell it doesn't."),
 ("PROPOSED SOLUTION", "'Kolhapuri Verified': an artisan-collective brand with (1) QR traceability to the GI maker, (2) a graded global size and comfort last, (3) a compliance-ready tanning standard, (4) a D2C store on global marketplaces, and (5) a licensing desk for designer collaborations."),
 ("WHY NOW", "Peak global awareness after 2025–26, a strengthened GI, India's trade agreements with the UK and EU improving market access, and marketplace export programmes for small sellers."),
 ("VALUE CREATED", "Artisans: 2–3× realisation per pair through direct sales (target). Buyers: guaranteed authentic, ethically made product. Brand partners: a compliant, ready supply of the real thing."),
 ("HOW WE'LL MEASURE IT", "Share of retail price reaching the artisan · repeat-order rate abroad · artisans onboarded · authenticity scans per pair · youth retention in the craft"),
]
cols, rows_ = 3, 3; cw = (W - I(1.1) - I(0.3)) / 3; ch = I(1.75)
for i, (h, b) in enumerate(blocks):
    r, c = divmod(i, 3); x = I(0.55) + c * (cw + I(0.15)); y = I(1.5) + r * (ch + I(0.1))
    hl = i in (0, 5)
    card(s, x, y, cw, ch, fill=LEA if hl else TINT, line=None)
    text(s, x + I(0.18), y + I(0.1), cw - I(0.3), I(0.3), h, size=10.5, bold=True, color=SAF, margin=0)
    text(s, x + I(0.18), y + I(0.38), cw - I(0.3), ch - I(0.45), b, size=10.6, color="FFFFFF" if hl else INK, margin=0, spacing=1.05)
foot(s, 1)

# LOCAL TO GLOBAL PATH
s = blank(prs); title(s, "2 · From Local to Global: the Path", "Three stages, each paying for the next")
st = [("0–12 MONTHS", "Prove it locally", "• Onboard 100 GI artisans in 2 clusters into a producer company\n• Graded size last (EU 36–46) and a comfort insole\n• QR authenticity tag per pair, linked to the maker's profile\n• Sell across India D2C and to GI or craft retailers"),
      ("12–24 MONTHS", "Export-ready", "• Compliant tanning standard for EU/UK buyers, with third-party tests\n• Marketplace export programmes plus the brand's own store\n• Use the UK and EU trade agreements for market entry\n• 500 artisans, with a shared design studio"),
      ("24–36 MONTHS", "Global brand & licensing", "• Licensing desk: designer collaborations pay a royalty to the collective\n• Wholesale to sustainable-fashion boutiques abroad\n• Repairs and resoles as a lifetime-value service\n• 1,500 artisans; youth apprenticeship stipends")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (when, h, b) in enumerate(st):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(4.3), fill=TINT, line=None)
    box(s, x + I(0.2), I(1.8), I(0.55), I(0.55), fill=LEA if i < 2 else SAF, shape=MSO_SHAPE.OVAL)
    text(s, x + I(0.2), I(1.8), I(0.55), I(0.55), str(i + 1), size=16, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(0.9), I(1.78), cw - I(1.0), I(0.3), when, size=10.5, bold=True, color=SAF, margin=0)
    text(s, x + I(0.9), I(2.05), cw - I(1.0), I(0.4), h, size=16, bold=True, color=LEA, margin=0)
    text(s, x + I(0.2), I(2.65), cw - I(0.35), I(3.2), b, size=11.5, color=INK, margin=0, spacing=1.15)
card(s, I(0.55), I(6.05), W - I(1.1), I(0.85), fill=LEA, line=None)
text(s, I(0.8), I(6.05), W - I(1.6), I(0.85), [[("Like Jaipur Rugs did for Rajasthan's weavers: ", {"bold": True, "color": SAF, "size": 13}),
     ("we keep the identity local (the GI, the maker, the method) and make the standards global (sizing, compliance, traceability, distribution).", {"color": "FFFFFF", "size": 13})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
foot(s, 2)

# MODEL, RISKS
s = blank(prs); title(s, "3 · Business Model, Risks & What We'll Test", "A collective that earns from product, authenticity and licensing")
left = [("Revenue streams", "D2C and marketplace sales (main) · wholesale to boutiques · licensing royalties from designer collaborations · repair services"),
        ("Who captures value", "The artisan producer company owns the brand. Profits are shared by pairs made, plus a royalty pool for collaborations"),
        ("Key partners", "LIDCOM and LIDKAR (artisan networks), design and leather institutes (NIFT, KILT), marketplace export programmes, logistics aggregators"),
        ("Unfair advantage", "The GI and verified makers can't be copied by fast fashion. Every pair carries proof of origin")]
yy = I(1.6)
for h, b in left:
    card(s, I(0.55), yy, I(6.6), I(1.2), fill=TINT, line=None)
    text(s, I(0.8), yy + I(0.08), I(6.2), I(1.05), [[(h, {"bold": True, "color": LEA, "size": 13})], [(b, {"size": 11.3, "color": INK})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
    yy += I(1.32)
x0 = I(7.4); w0 = W - x0 - I(0.55)
card(s, x0, I(1.6), w0, I(2.55), fill="FFFFFF")
text(s, x0 + I(0.25), I(1.7), w0 - I(0.4), I(2.4), [[("Key risks → mitigation", {"bold": True, "color": SAF, "size": 13})],
     [("Quality consistency → ", {"bold": True}), ("standard lasts and QC at the collective's hub", {})],
     [("Import compliance costs → ", {"bold": True}), ("shared testing across artisans", {})],
     [("Copycats → ", {"bold": True}), ("GI enforcement plus QR proof as the brand promise", {})]], size=11.3, color=INK, margin=0, spacing=1.1, para_space=5)
card(s, x0, I(4.3), w0, I(2.6), fill=LEA, line=None)
text(s, x0 + I(0.25), I(4.4), w0 - I(0.4), I(2.4), [[("First experiments", {"bold": True, "color": SAF, "size": 13})],
     [("1. 50 graded-last pairs sold to buyers abroad. Target: under 10% return rate for fit", {"color": "FFFFFF"})],
     [("2. QR authenticity page A/B test. Target: +20% conversion versus no tag", {"color": "FFFFFF"})],
     [("3. Price test: an artisan-story bundle at 2× local price. Target: 30% repeat in 90 days", {"color": "FFFFFF"})]], size=11.3, margin=0, spacing=1.1, para_space=5)
foot(s, 3)

# SOURCES
s = blank(prs); title(s, "Sources", "References")
src = ["Prada Group (27 Apr 2026). Prada Made in India × Inspired by Kolhapuri Chappals: limited edition and artisan training programme with LIDCOM, LIDKAR, NIFT and KILT (initial 30 seats). pradagroup.com",
       "BW Marketing World; The Spin-Off (2026). Coverage of the Prada × LIDCOM/LIDKAR programme; Kolhapuri chappals granted a GI tag in 2019.",
       "E-Week 2026 brief, Jaipuria Institute of Management (Jaipur Rugs, Paper Boat and Zoho as 'local to global' examples).",
       "Targets such as '2–3× realisation' and the experiment thresholds are the team's hypotheses, to be validated in pilots. They are not reported figures."]
text(s, I(0.55), I(1.6), I(12.2), I(5), bullets(src, size=12.5), spacing=1.15, para_space=10, margin=0)
foot(s, 4)
out = os.path.join(HERE, "AshishBommera_EWeek_ProblemCanvas.pptx"); prs.save(out); print(out)
