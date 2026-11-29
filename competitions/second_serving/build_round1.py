import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt

TEAM = os.environ.get("TEAM", "TeamName"); INST = os.environ.get("INST", "InstituteName")
TEAL, CORAL, INK, MUTED, LIGHT, LINE = "0E3B43", "E4572E", "1F2937", "5B6472", "F4F6F7", "D9DEE2"
prs = new_deck()

def header(s, kicker, title):
    box(s, 0, 0, W, I(0.08), fill=CORAL)
    text(s, I(0.5), I(0.3), I(12), I(0.3), kicker.upper(), size=10, bold=True, color=CORAL)
    text(s, I(0.5), I(0.55), I(12.3), I(0.8), title, size=22, bold=True, color=TEAL, spacing=1.0)
def footer(s, n):
    text(s, I(0.5), I(7.1), I(10), I(0.3), f"{TEAM} · Second Serving, IIM Guwahati · Round 1: Diagnose & Reimagine", size=8, color=MUTED)
    text(s, I(12.2), I(7.1), I(0.7), I(0.3), str(n), size=8, color=MUTED, align=PP_ALIGN.RIGHT)

# ---------- Cover ----------
s = blank(prs)
box(s, 0, 0, W, H, fill=TEAL)
box(s, I(0.6), I(2.2), I(0.12), I(2.3), fill=CORAL)
text(s, I(0.95), I(2.05), I(11), I(0.4), "SECOND SERVING · BUSINESS REVIVAL CASE COMPETITION · ROUND 1", size=12, bold=True, color="F7B79F")
text(s, I(0.95), I(2.5), I(11.5), I(1.3), "Dunzo: the errand network that\nentered someone else's war", size=36, bold=True, color="FFFFFF", spacing=0.95)
text(s, I(0.95), I(3.95), I(11), I(0.5), "Diagnose & Reimagine: why India's first hyperlocal brand failed, and the decision that should have gone differently",
     size=14, color="C5D6D8")
text(s, I(0.95), I(6.3), I(11), I(0.5), f"Team {TEAM}  ·  {INST}", size=13, bold=True, color="FFFFFF")

# ---------- Slide 1: Executive summary ----------
s = blank(prs)
header(s, "1 · Executive Summary", "Dunzo didn't lose to competitors. It lost by fighting them on their terms.")
# left: story strip
box(s, I(0.5), I(1.5), I(6.1), I(5.4), fill=LIGHT)
text(s, I(0.7), I(1.62), I(5.8), I(0.3), "The business, in five moments", size=12, bold=True, color=TEAL)
tl = [("2014", "WhatsApp errand group in Bengaluru becomes an app. 'Dunzo it' turns into a verb for getting anything picked up and dropped."),
      ("Aug 2021", "Launches Dunzo Daily: 19-minute grocery delivery from its own dark stores, against Blinkit, Zepto and Instamart."),
      ("Jan 2022", "Reliance Retail invests ~$200 M for a 25.8% stake. Total funding passes $450 M."),
      ("FY23", "Loss of ₹1,801.8 cr on revenue of ₹226.6 cr, about ₹8 lost per ₹1 earned. 3 of 4 co-founders exit."),
      ("Jan 2025", "App goes offline after ~18 months of delayed salaries. Reliance writes off its entire stake.")]
yy = I(2.05)
for d, t in tl:
    box(s, I(0.75), yy + I(0.05), I(0.14), I(0.14), fill=CORAL, shape=MSO_SHAPE.OVAL)
    text(s, I(1.0), yy - I(0.03), I(1.1), I(0.3), d, size=11, bold=True, color=CORAL)
    text(s, I(2.05), yy - I(0.03), I(4.4), I(0.9), t, size=10.5, spacing=1.03)
    yy += I(0.95)
# right: diagnosis + intervention + response
x = I(6.85); w = I(6.0)
blocks = [("Diagnosis",
           "Dunzo's moat was a trusted, asset-light network that would fetch anything. In 2021 it moved into catalogue grocery, "
           "a game won by balance sheets, and fought rivals who were cross-subsidised (Blinkit), raised capital specifically for dark stores (Zepto), "
           "or already had a fleet (Instamart)."),
          ("Critical intervention point: January 2022",
           "With $200 M and a retail giant as partner, Dunzo still had a choice. It used the money to build more of its own stores. "
           "That decision fixed its cost base and locked in dependence on future funding."),
          ("What should have happened: 'Stay the network, sell the network'",
           "Fulfil orders from partner stores instead of building dark stores. Sell last-mile capacity to businesses. "
           "Price the 'anything' promise at a premium. Release capital in tranches tied to contribution margin.")]
yy = I(1.5)
for i, (t, b) in enumerate(blocks):
    hh = I(1.7) if i < 2 else I(1.85)
    box(s, x, yy, w, hh, fill="FFFFFF", line=LINE)
    box(s, x, yy, I(0.08), hh, fill=CORAL if i == 1 else TEAL)
    text(s, x + I(0.25), yy + I(0.1), w - I(0.4), hh - I(0.15),
         [[(t, {"bold": True, "color": TEAL, "size": 12})], [(b, {"size": 10.5})]], spacing=1.05, para_space=3)
    yy += hh + I(0.12)
footer(s, 1)

# ---------- Slide 2: Why did it fail ----------
s = blank(prs)
header(s, "2 · Why Did It Fail?", "One strategic choice set off a chain that capital alone could not break")
# symptom bar
box(s, I(0.5), I(1.5), I(12.33), I(0.75), fill=TEAL)
text(s, I(0.7), I(1.5), I(12), I(0.75),
     [[("Symptom  ", {"bold": True, "color": "F7B79F", "size": 12}),
       ("FY23: ₹1,801.8 cr loss on ₹226.6 cr revenue. Reported loss of ~₹230 on every Dunzo Daily order. Vendor dues, salary delays, shutdown.", {"color": "FFFFFF", "size": 12})]],
     anchor=MSO_ANCHOR.MIDDLE)
causes = [("1  Strategy", "Abandoned its moat",
           ["The advantage was trust and flexibility ('pick up anything'), not catalogue speed.",
            "Dunzo Daily moved it into a commodity race where the cheapest, densest network wins.",
            "Rivals had structural advantages: Blinkit's food-delivery cash flow, Zepto's $1 B+ dark-store war chest, Instamart's existing Swiggy fleet."]),
          ("2  Unit economics", "Fixed costs ahead of density",
           ["Dark stores, inventory and 19-minute promises are paid for before orders arrive.",
            "Without enough orders per store, every order lost money (~₹230 reported).",
            "Revenue covered only about one-eighth of costs in FY23."]),
          ("3  Capital & governance", "One backer, overlapping interests",
           ["Reliance became the largest shareholder (25.8%) while running its own grocery ambitions.",
            "Follow-on funding did not arrive, so the dark-store footprint was stranded.",
            "Dues piled up: salaries delayed ~18 months, vendor insolvency claims."]),
          ("4  Leadership", "Bandwidth drained when execution mattered most",
           ["3 of 4 co-founders left by 2023–24.",
            "Quick commerce needs relentless daily ops discipline, and the team shrank to ~50 people by 2024."])]
cx = I(0.5); cw = I(2.98)
for i, (k, t, bl) in enumerate(causes):
    x = cx + i * (cw + I(0.135))
    box(s, x, I(2.45), cw, I(3.55), fill=LIGHT)
    text(s, x + I(0.15), I(2.55), cw - I(0.3), I(0.3), k.upper(), size=9.5, bold=True, color=CORAL)
    text(s, x + I(0.15), I(2.82), cw - I(0.3), I(0.55), t, size=13, bold=True, color=TEAL, spacing=1.0)
    text(s, x + I(0.15), I(3.42), cw - I(0.3), I(2.55), bullets(bl, size=10), spacing=1.03, para_space=4)
    if i < 3:
        arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + cw - I(0.02), I(4.05), I(0.17), I(0.3))
        arr.fill.solid(); arr.fill.fore_color.rgb = rgb(CORAL); arr.line.fill.background()
# intervention point
box(s, I(0.5), I(6.15), I(12.33), I(0.8), fill="FFF1EC", line="F4C2B0")
text(s, I(0.7), I(6.15), I(12), I(0.8),
     [[("Critical intervention point: Jan 2022.  ", {"bold": True, "color": CORAL, "size": 11.5}),
       ("Cause 1 is the root. Causes 2–4 follow from it. The Reliance round was the last moment Dunzo had money, brand and a retail partner together, "
        "and the moment it committed to building its own stores.", {"size": 11})]], anchor=MSO_ANCHOR.MIDDLE)
footer(s, 2)

# ---------- Slide 3: What could have been done differently ----------
s = blank(prs)
header(s, "3 · What Could Have Been Done Differently?", "Stay the network, sell the network: four moves from January 2022")
moves = [("A", "Orchestrate inventory instead of owning it",
          "Route grocery orders to partner kiranas and Reliance Fresh and Smart Point stores, with Dunzo as the pick-and-drop layer. Promise reliable 30–40 minute delivery, not 10. "
          "This turns the investor into a supply partner and avoids dark-store capex.",
          "Capex per city: dark stores → ~0"),
         ("B", "Sell the network to businesses",
          "Package the rider fleet as 'Dunzo for Business': same-day hyperlocal logistics for D2C brands, pharmacies and restaurants. "
          "B2B volume fills idle off-peak rider time and makes revenue predictable.",
          "Rider utilisation ↑, revenue mix ↑ B2B"),
         ("C", "Price the 'anything' promise",
          "Charge for flexibility through per-task pricing for custom errands plus a membership with free standard drops. "
          "Concentrate in Bengaluru plus 2 metros until order density makes each zone profitable, then expand.",
          "Target: contribution-positive orders in core zones"),
         ("D", "Govern the cash",
          "Release the $200 M in tranches tied to contribution-margin milestones, with an agreed operating plan with Reliance and founder retention through vesting refreshes. "
          "Keep 24 months of runway as a hard rule.",
          "Burn bounded, founders retained")]
for i, (k, t, b, m) in enumerate(moves):
    r, c = divmod(i, 2)
    x = I(0.5) + c * I(6.24); y = I(1.5) + r * I(2.25)
    box(s, x, y, I(6.09), I(2.1), fill=LIGHT)
    box(s, x + I(0.18), y + I(0.2), I(0.55), I(0.55), fill=CORAL if i == 0 else TEAL, shape=MSO_SHAPE.OVAL)
    text(s, x + I(0.18), y + I(0.2), I(0.55), I(0.55), k, size=16, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + I(0.9), y + I(0.15), I(5.05), I(0.4), t, size=13, bold=True, color=TEAL)
    text(s, x + I(0.9), y + I(0.52), I(5.05), I(1.15), b, size=10.2, spacing=1.04)
    text(s, x + I(0.9), y + I(1.67), I(5.05), I(0.35), [[("→ ", {"bold": True, "color": CORAL}), (m, {"bold": True, "color": CORAL})]], size=10)
# preserved vs changed
box(s, I(0.5), I(6.05), I(12.33), I(0.9), fill="FFFFFF", line=LINE)
text(s, I(0.7), I(6.1), I(5.9), I(0.8),
     [[("What stays (identity & model)", {"bold": True, "color": TEAL, "size": 10.5})],
      [("Hyperlocal 'get anything done' promise · asset-light platform · rider network · Bengaluru brand trust", {"size": 10})]], spacing=1.03)
text(s, I(6.85), I(6.1), I(5.9), I(0.8),
     [[("What we confront, not avoid", {"bold": True, "color": CORAL, "size": 10.5})],
      [("Quick-commerce rivals stay deeper-pocketed. We stop trying to outspend them and compete where they're structurally weak.", {"size": 10})]], spacing=1.03)
footer(s, 3)

# ---------- Appendix: sources ----------
s = blank(prs)
header(s, "Appendix", "Sources")
src = ["FY23 loss ₹1,801.8 cr, revenue ₹226.6 cr; app offline Jan 2025; Reliance write-off: PageTwentyOne, 'Why Did Dunzo Fail?' (pagetwentyone.com/post/why-did-dunzo-fail), citing company filings and press.",
       "~₹230 loss per Dunzo Daily order: Business Today (Apr 2023), as summarised in MarkHub24, 'Dunzo's Hyperlocal Delivery and Task Model: Pioneer, Pivot, and Collapse (2015–2025)'.",
       "Dunzo Daily launch (Aug 2021, 19-minute delivery); Reliance ~$200 M for 25.8% (Jan 2022); $450 M+ raised; co-founder exits; ~18 months unpaid salaries; ~50 employees by 2024: "
       "The Founder Nation, 'Dunzo shutdown: What went wrong and why', citing Inc42, Storyboard18 and Economic Times.",
       "Competitor capital positions (Blinkit / Eternal cross-subsidy, Zepto $1 B+ raised, Instamart on Swiggy logistics): The Founder Nation (as above), citing Eternal investor relations and Inc42.",
       "Academic framing of internal strategic and operational failure: 'Understanding the Decline of Dunzo: A Case Study of Internal Strategic and Operational Failures', ResearchGate (2025).",
       "Derived figure: '~₹8 lost per ₹1 revenue' = ₹1,801.8 cr ÷ ₹226.6 cr ≈ 7.95."]
text(s, I(0.5), I(1.5), I(12.3), I(5.3), bullets(src, size=11), spacing=1.1, para_space=8)
footer(s, "A")

out = os.path.join(os.path.dirname(__file__), f"{TEAM}_Round1_SecondServing.pptx")
prs.save(out); print(out)
