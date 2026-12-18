import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
ICON = os.path.join(HERE, "..", "tools", "icons")
NV, TL, AM, INK, MU, TINT, LINE = "0F2A3F", "0E9F8E", "F2A33A", "18222C", "5E6B76", "EEF3F6", "D5DEE5"
prs = new_deck()
def ic(s, x, y, d, n, c=NV):
    box(s, x, y, d, d, fill=c, shape=MSO_SHAPE.OVAL); p = d * 0.24
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=None): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
def hdr(s, x, y, w, n, t):
    box(s, x, y, I(0.3), I(0.3), fill=TL, shape=MSO_SHAPE.OVAL)
    text(s, x, y, I(0.3), I(0.3), n, size=10, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(0.38), y - I(0.02), w - I(0.4), I(0.34), t, size=12, bold=True, color=NV, anchor=MSO_ANCHOR.MIDDLE, margin=0)

# COVER
s = blank(prs); box(s, 0, 0, W, H, fill=NV); box(s, I(0.6), I(2.0), I(0.1), I(2.2), fill=TL)
text(s, I(0.9), I(1.6), I(11), I(0.4), "PROD-A-THON · PRODEXPO 6.0 · PMTECH CLUB, IIM CALCUTTA", size=12, bold=True, color=AM, margin=0)
text(s, I(0.9), I(2.05), I(11.5), I(1.6), "Trust, not trucks, is the bottleneck", size=40, bold=True, color="FFFFFF", margin=0)
text(s, I(0.9), I(2.95), I(11.5), I(1.0), "Why AI won't fix India's fragmented B2B road freight until small operators can prove they're reliable, and the product opportunity that follows", size=17, color="C5D3DE", margin=0, spacing=1.05)
text(s, I(0.9), I(6.2), I(11), I(0.4), "Team: Ashish Bommera (individual)  ·  ICFAI Business School, Hyderabad  ·  Round 1: micro-case", size=13, color="C5D3DE", margin=0)

# ONE CONTENT SLIDE
s = blank(prs)
text(s, I(0.35), I(0.18), I(12.6), I(0.45), "Small operators can't prove reliability, so shippers pay brokers for trust and AI has no data to learn from", size=16.5, bold=True, color=NV, margin=0)
text(s, I(0.35), I(0.6), I(12.6), I(0.3), "Domestic B2B intercity road freight · problem-space micro-case: market, journey, prioritised opportunities", size=10.5, color=MU, margin=0)
# col widths
X1, X2, X3 = I(0.35), I(4.55), I(8.75); CW = I(4.05); Y0 = I(1.0)
# --- Col 1: market & stakeholders
hdr(s, X1, Y0, CW, "1", "Market & stakeholder dynamics")
stats = [("7.97%", "of GDP: logistics cost, FY24 (DPIIT–NCAER)"), ("~70%", "of freight moves by road (NITI–RMI, 2021)"), ("Majority", "of trucks are run by small fleets (<5 trucks; industry est.)")]
for i, (v, l) in enumerate(stats):
    x = X1 + i * (CW / 3)
    card(s, x + I(0.02), Y0 + I(0.4), CW / 3 - I(0.06), I(0.95), fill=TINT)
    text(s, x + I(0.08), Y0 + I(0.44), CW / 3 - I(0.15), I(0.35), v, size=15, bold=True, color=TL, margin=0)
    text(s, x + I(0.08), Y0 + I(0.78), CW / 3 - I(0.15), I(0.55), l, size=7.8, color=INK, margin=0, spacing=1.0)
rows = [("FaIndustry", "Shipper (MSME / mfr.)", "Wants: predictable cost + ETA. Today: 5–10 calls per load, pays a risk premium"),
        ("FaUserTie", "Broker / agent", "Wants: margin. Earns from information asymmetry; 2–3 layers per load"),
        ("FaTruck", "Small fleet owner", "Wants: utilisation + fast cash. Faces empty return legs and 30–60-day payments*"),
        ("FaWarehouse", "Warehouse / 3PL", "Wants: slot certainty. Trucks arrive off-plan, so docks sit idle or queue"),
        ("FaRobot", "Digital / AI platforms", "Freight exchanges (e.g., BlackBuck) digitise discovery, but trust data is thin")]
y = Y0 + I(1.48)
for icn, h, b in rows:
    ic(s, X1, y + I(0.04), I(0.42), icn, c=NV)
    text(s, X1 + I(0.5), y, CW - I(0.5), I(0.25), h, size=10, bold=True, color=NV, margin=0)
    text(s, X1 + I(0.5), y + I(0.23), CW - I(0.5), I(0.42), b, size=8.6, color=INK, margin=0, spacing=1.0)
    y += I(0.66)
card(s, X1, y + I(0.05), CW, I(0.95), fill=NV)
text(s, X1 + I(0.12), y + I(0.08), CW - I(0.24), I(0.9), [[("Incentive misalignment: ", {"bold": True, "color": AM}), ("brokers profit from opacity, operators fear price exposure, and shippers lack performance history. So nobody shares the data AI needs.", {"color": "FFFFFF"})]],
     size=9.3, margin=0, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)
# --- Col 2: journey + pain points
hdr(s, X2, Y0, CW, "2", "Today's freight journey: where value leaks")
steps = [("Need", "Shipper posts a load by phone / WhatsApp"), ("Discover", "Broker calls operators; quotes vary widely"), ("Assign", "Unknown truck & driver; no track record"),
         ("Move", "Transit is 'dark'; ETA by phone call"), ("Handover", "Dock slot missed → detention, re-booking"), ("Settle", "Paper POD → invoice → late payment"), ("Return", "Truck hunts a backhaul or runs empty")]
y = Y0 + I(0.42)
for i, (h, b) in enumerate(steps):
    box(s, X2 + I(0.1), y + I(0.05), I(0.22), I(0.22), fill=AM if i in (2, 6) else TL, shape=MSO_SHAPE.OVAL)
    if i < len(steps) - 1: box(s, X2 + I(0.195), y + I(0.27), I(0.03), I(0.28), fill=LINE)
    text(s, X2 + I(0.42), y, I(0.95), I(0.32), h, size=10, bold=True, color=NV, margin=0, anchor=MSO_ANCHOR.MIDDLE)
    text(s, X2 + I(1.35), y, CW - I(1.35), I(0.32), b, size=9, color=INK, margin=0, anchor=MSO_ANCHOR.MIDDLE)
    y += I(0.55)
card(s, X2, y + I(0.05), CW, I(1.62), fill=TINT)
text(s, X2 + I(0.12), y + I(0.1), CW - I(0.24), I(1.55), [[("Patterns behind the inefficiency", {"bold": True, "color": NV, "size": 10.5})],
    [("• Discovery is solved faster than trust: exchanges match loads, but shippers still route via brokers for accountability", {})],
    [("• Empty return legs and dock misses are coordination failures, not capacity shortages (ToI, Nov 2026; ET, Sep 2026)", {})],
    [("• AI disruption threatens broker margins (Reuters, Feb 2026), yet an AI error has physical cost, so users demand a human fallback", {})]],
    size=8.7, color=INK, margin=0, spacing=1.03, para_space=2)
# --- Col 3: prioritisation + opportunity
hdr(s, X3, Y0, I(4.2), "3", "Prioritised opportunities (impact × feasibility)")
tb = s.shapes.add_table(5, 4, X3, Y0 + I(0.42), I(4.23), I(1.75)).table
data = [["Pain point", "Impact", "AI fit", "Priority"], ["No verifiable reliability record for small operators", "High", "High", "P1"],
        ["Empty return legs / low utilisation", "High", "High", "P2"], ["Dock-slot misses at warehouses", "Med", "Med", "P3"], ["Slow payment & paper POD", "High", "Low", "Enabler"]]
for j, wv in enumerate([I(2.33), I(0.6), I(0.6), I(0.7)]): tb.columns[j].width = wv
for i, r in enumerate(data):
    for j, v in enumerate(r):
        c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = v
        ru.font.name = FONT; ru.font.size = Pt(8.4); ru.font.bold = i == 0 or j == 3; ru.font.color.rgb = rgb("FFFFFF" if i == 0 else (TL if (j == 3 and i in (1, 2)) else INK))
        c.fill.solid(); c.fill.fore_color.rgb = rgb(NV if i == 0 else ("E3F4F1" if i in (1, 2) else "FFFFFF"))
        c.margin_left = c.margin_right = Emu(45000); c.margin_top = c.margin_bottom = Emu(20000)
yo = Y0 + I(2.35)
card(s, X3, yo, I(4.23), I(3.65), fill=NV)
text(s, X3 + I(0.15), yo + I(0.08), I(3.95), I(3.5), [[("Opportunity: an AI 'reliability layer' for small operators", {"bold": True, "color": AM, "size": 11})],
    [("Reliability Passport: ", {"bold": True, "color": AM}), ("each operator's on-time and damage history is built from consented trip data (GPS, FASTag, e-way bill via ULIP). A shipper sees a lane-level confidence score, not just a price.", {"color": "FFFFFF"})],
    [("Backhaul matcher: ", {"bold": True, "color": AM}), ("predicts where a truck will be empty and offers return loads before it unloads. Priority goes to high-score operators.", {"color": "FFFFFF"})],
    [("Incentive to share data: ", {"bold": True, "color": AM}), ("a higher score unlocks faster payment (score-based invoice discounting) and better loads.", {"color": "FFFFFF"})],
    [("Human-in-the-loop: ", {"bold": True, "color": AM}), ("AI auto-books only above a confidence threshold. Below it, a broker 'co-pilot' takes over, so brokers become partners, not casualties.", {"color": "FFFFFF"})],
    [("Adoption: ", {"bold": True, "color": AM}), ("WhatsApp + vernacular voice, no new app.  North-star: empty-km share ↓, on-time % ↑, days-to-cash ↓", {"color": "FFFFFF"})]],
    size=9.2, margin=0, spacing=1.06, para_space=5)
text(s, I(0.35), I(7.12), I(12.6), I(0.25), "Sources: DPIIT–NCAER logistics cost report (FY24); NITI Aayog–RMI 'Fast Tracking Freight in India' (2021); case references (ET Sep 2026, ToI Nov 2026, Reuters Feb 2026); ULIP under the National Logistics Policy. * = industry estimate / assumption.", size=7.3, color=MU, margin=0)
out = os.path.join(HERE, "AshishBommera_ICFAIBusinessSchool.pptx"); prs.save(out)
