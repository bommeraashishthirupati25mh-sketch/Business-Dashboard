import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
ICON = os.path.join(HERE, "..", "tools", "icons")
SV = json.load(open(os.path.join(HERE, "survey.json"))) if os.path.exists(os.path.join(HERE, "survey.json")) else None
SEA, CORAL, SUN, INK, MUTED, TINT, LINE = "0E4C5A", "F26B4F", "F6B83C", "17242A", "5C6B70", "EEF5F6", "D6E4E7"
prs = new_deck()
def ic(s, x, y, d, n, circle=SEA):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.55), I(0.36), I(12), I(0.3), k.upper(), size=11, bold=True, color=CORAL, margin=0)
    text(s, I(0.55), I(0.66), I(12.3), I(0.65), t, size=26, bold=True, color=SEA, margin=0)
def foot(s, n, src="Sources: goSTOPS case brief; ferry operator schedules (GatewayPass, M2M, Dec 2026); team survey; team analysis."):
    text(s, I(0.55), I(7.08), I(11), I(0.25), "Ashish Bommera · ICFAI Business School · goSTOPS Alibaug  |  " + src, size=8.5, color=MUTED, margin=0)
    text(s, I(12.3), I(7.08), I(0.5), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def get(key, label_prefix):
    if not SV: return None
    return next((v for k, v in SV[key] if k.lower().startswith(label_prefix.lower())), 0)
def bar(s, x, y, w, h, pairs, color=SEA, maxv=None, top=5):
    cd = CategoryChartData(); pairs = pairs[:top]; cd.categories = [k for k, _ in pairs]; cd.add_series("%", [v for _, v in pairs])
    gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, x, y, w, h, cd); ch = gf.chart
    ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(10.5)
    pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.number_format = '0"%"'; pl.data_labels.number_format_is_linked = False
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.bold = True
    pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(color)
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = maxv or 110; ch.category_axis.reverse_order = True

# COVER
s = blank(prs); box(s, 0, 0, W, H, fill=SEA)
text(s, I(0.75), I(1.6), I(11), I(0.35), "goSTOPS MARKETING CASE COMPETITION 2026 · THE ROAD LESS BOOKED · OPTION 2: ALIBAUG", size=13, bold=True, color=SUN, margin=0)
text(s, I(0.75), I(2.1), I(9.5), I(1.9), "Sea-Fi Weekdays: making Alibaug Mumbai's one-hour office by the sea", size=40, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.75), I(4.35), I(9), I(0.8), "Turning empty Monday–Thursday beds into a weekday habit for Mumbai and Pune's remote workers, students and start-up teams",
     size=16, color="CFE3E6", spacing=1.1, margin=0)
text(s, I(0.75), I(6.2), I(9), I(0.4), "Ashish Bommera  ·  ICFAI Business School", size=15, bold=True, color="FFFFFF", margin=0)
for i, (v, l) in enumerate([("~1 hr", "Gateway → Mandwa by ferry"), ("₹185–285", "ferry fare incl. bus"), (f"{SV['n']}" if SV else "n = —", "young travellers surveyed"), ("₹6 L", "3-month campaign")]):
    y = I(1.6) + i * I(1.15)
    text(s, I(10.2), y, I(2.8), I(0.55), v, size=28, bold=True, color=SUN, margin=0)
    text(s, I(10.2), y + I(0.55), I(2.8), I(0.4), l, size=12, color="CFE3E6", margin=0)

# 1 PROBLEM
s = blank(prs); title(s, "1 · The Problem", "Alibaug fills on weekends and sleeps on weekdays")
pb = [("FaUmbrellaBeach", "Image: 'villas, not hostels'", "Alibaug is seen as an upmarket villa escape. Budget travellers don't picture themselves there (case brief)."),
      ("FaCalendarDays", "Demand: weekend-only", "Guests arrive Friday to Sunday. Monday to Thursday the property sits mostly empty, which is pure lost margin on beds already paid for."),
      ("FaShip", "Access: easier than people think", "Gateway → Mandwa by ferry takes about 1 hour for ₹185–285 including the bus, from 6–7 AM to around 8 PM. That's closer in time than many Mumbai commutes."),
      ("FaHouseLaptop", "Opportunity: the weekday traveller", "Hybrid and remote workers, students between exams and small teams can travel on weekdays, when Alibaug is quiet and cheap.", CORAL)]
cw = (W - I(1.1) - I(0.45)) / 4
for i, it in enumerate(pb):
    icn, h, b = it[:3]; x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(3.7), fill=TINT, line=None)
    ic(s, x + I(0.2), I(1.8), I(0.6), icn, circle=it[3] if len(it) > 3 else SEA)
    text(s, x + I(0.2), I(2.55), cw - I(0.35), I(0.6), h, size=14, bold=True, color=SEA, margin=0, spacing=1.0)
    text(s, x + I(0.2), I(3.2), cw - I(0.35), I(2.0), b, size=11.5, color=INK, margin=0, spacing=1.1)
card(s, I(0.55), I(5.5), W - I(1.1), I(1.4), fill=SEA, line=None)
text(s, I(0.8), I(5.5), W - I(1.6), I(1.4), [[("The job to be done:  ", {"bold": True, "color": SUN, "size": 14}),
     ("give young Mumbai and Pune travellers a reason to go on a weekday, and make the ferry, the stay and the work set-up feel like one easy, budget-friendly product.", {"color": "FFFFFF", "size": 14})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.1)
foot(s, 1)

# 2 SURVEY
s = blank(prs)
if SV:
    title(s, "2 · What Young Travellers Told Us", f"Survey of {SV['n']} travellers aged 20–35: weekday trips are possible, but Alibaug isn't on their map")
    blocks = [("Top stay criteria", SV["stay_factors"], SEA), ("Top barriers to a destination", SV["barriers"], CORAL), ("What would make a weekday Alibaug trip a 'yes'", SV["triggers"], SEA)]
    cw = (W - I(1.1) - I(0.3)) / 3
    for i, (h, pairs, col) in enumerate(blocks):
        x = I(0.55) + i * (cw + I(0.15)); card(s, x, I(1.6), cw, I(3.6))
        text(s, x + I(0.2), I(1.7), cw - I(0.3), I(0.3), h.upper(), size=10.5, bold=True, color=CORAL, margin=0)
        bar(s, x + I(0.05), I(2.0), cw - I(0.1), I(3.1), pairs, color=col)
    stats = [(f"{get('remote','Yes')+get('remote','Sometimes')}%", "can work remotely from a trip at least sometimes"),
             (f"{get('weekday_intent','Very likely')+get('weekday_intent','Somewhat likely')}%", "would consider a weekday Alibaug hostel stay"),
             (f"{get('alibaug_image','Expensive')}%", "think of Alibaug as villas / luxury first"),
             (f"{get('aware','Yes, and')+get('aware','Yes, but')}%", "have heard of goSTOPS")]
    sw = (W - I(1.1) - I(0.45)) / 4
    for i, (v, l) in enumerate(stats):
        x = I(0.55) + i * (sw + I(0.15)); card(s, x, I(5.35), sw, I(1.55), fill=TINT, line=None)
        text(s, x + I(0.2), I(5.42), sw - I(0.3), I(0.65), v, size=28, bold=True, color=CORAL if i == 2 else SEA, margin=0)
        text(s, x + I(0.2), I(6.07), sw - I(0.3), I(0.8), l, size=11.5, color=INK, margin=0, spacing=1.05)
else:
    title(s, "2 · What Young Travellers Told Us", "[PENDING SURVEY DATA]")
    text(s, I(0.55), I(2), I(12), I(1), "Survey responses not yet loaded. Run analyse_survey.py on the responses CSV, then rebuild.", size=16, color=CORAL)
foot(s, 2, "Team survey via Google Forms, Dec 2026; respondents aged 20–35, mainly MBA students and young professionals (convenience sample).")

# 3 INSIGHT + SEGMENTS
s = blank(prs); title(s, "3 · Key Insight, Target & Positioning", "Weekday travel isn't a price problem. It's a packaging problem")
card(s, I(0.55), I(1.6), W - I(1.1), I(1.25), fill=SEA, line=None)
ins = (f"{get('weekday_intent','Very likely')+get('weekday_intent','Somewhat likely')}% would consider a weekday stay, and {get('remote','Yes')+get('remote','Sometimes')}% can work from a trip, "
       f"yet {get('alibaug_image','Expensive')}% still see Alibaug as villas. ") if SV else ""
text(s, I(0.8), I(1.6), W - I(1.6), I(1.25), [[("KEY INSIGHT  ", {"bold": True, "color": SUN, "size": 13}),
     (ins + "Young Mumbaikars don't need persuading to escape on a weekday. They need a ready-made reason, with Wi-Fi, the ferry and activities in one price.", {"color": "FFFFFF", "size": 13.5})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.08)
segs = [("FaHouseLaptop", "Primary · Hybrid workers (24–32)", "Mumbai and Pune professionals with 2–3 remote days. They want a change of scene with reliable Wi-Fi, without taking leave.", SEA),
        ("FaGraduationCap", "Secondary · Students in groups (20–24)", "MBA and college groups after exams or between terms. Price-sensitive, travel in 4–8s, and weekdays are free.", SEA),
        ("FaUsers", "Tertiary · Start-up team offsites", "10–25-person teams looking for a cheap two-day offsite near Mumbai, Monday to Thursday. One sale fills a dorm floor.", CORAL)]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (icn, h, b, col) in enumerate(segs):
    x = I(0.55) + i * (cw + I(0.15)); card(s, x, I(3.0), cw, I(2.3), fill=TINT, line=None)
    ic(s, x + I(0.2), I(3.15), I(0.55), icn, circle=col)
    text(s, x + I(0.9), I(3.15), cw - I(1.0), I(0.55), h, size=13, bold=True, color=SEA, anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.0)
    text(s, x + I(0.2), I(3.85), cw - I(0.35), I(1.4), b, size=11.5, color=INK, margin=0, spacing=1.1)
card(s, I(0.55), I(5.45), W - I(1.1), I(1.45), fill="FFFFFF")
text(s, I(0.8), I(5.5), W - I(1.6), I(1.35), [[("POSITIONING  ", {"bold": True, "color": CORAL, "size": 12}), ("For young Mumbai and Pune travellers who can't wait for the weekend, ", {"size": 13}),
     ("goSTOPS Alibaug is the one-hour office by the sea", {"bold": True, "size": 13, "color": SEA}),
     (": ferry-close, Wi-Fi-strong and social, at a weekday price villas can't touch. Alibaug isn't just villas. It's your Tuesday.", {"size": 13})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.1)
foot(s, 3)

# 4 OFFER + CHANNELS + COST
s = blank(prs); title(s, "4 · Strategy: Offer, Channels & Cost", "One weekday product, four scalable channels, ₹6 L over three months")
card(s, I(0.55), I(1.6), I(4.3), I(5.3), fill=SEA, line=None)
text(s, I(0.8), I(1.75), I(3.9), I(5.1), [[("THE OFFER", {"bold": True, "color": SUN, "size": 12})],
     [("Sea-Fi Weekday Pass", {"bold": True, "color": "FFFFFF", "size": 20})],
     [("Mon–Thu · 3 nights · from ₹2,999*", {"color": SUN, "size": 13, "bold": True})],
     [("• Dorm bed plus a desk in the co-work lounge with guaranteed Wi-Fi", {"color": "FFFFFF", "size": 11.5})],
     [("• Return ferry voucher (co-marketed with the ferry operator)", {"color": "FFFFFF", "size": 11.5})],
     [("• One planned activity: kayak, Kolaba Fort walk or cycling", {"color": "FFFFFF", "size": 11.5})],
     [("• Group of 4+: 5th bed free · team offsite: custom quote", {"color": "FFFFFF", "size": 11.5})],
     [("*Indicative price to test; set from current weekday rates.", {"color": "A9C9CF", "size": 9.5})]], margin=0, spacing=1.1, para_space=5)
rows = [["Channel", "What we do", "Budget"],
        ["Instagram reels & creators", "10 micro-creators (20–80k followers) stay free on weekdays and post 'my Tuesday office' reels. Paid boost to Mumbai and Pune, 22–32", "₹2.4 L"],
        ["Ferry & transit partnership", "Combo ticket and QR posters at Gateway, Mandwa and Ferry Wharf. Ferry app or partner listing", "₹0.8 L"],
        ["Campus ambassadors", "15 ambassadors at Mumbai and Pune colleges and B-schools. Group codes, post-exam trips", "₹1.0 L"],
        ["Offsite sales (LinkedIn + WhatsApp)", "Outreach to 300 Mumbai start-ups. Mon–Thu offsite package", "₹0.6 L"],
        ["Content & booking apps", "Weekday-only pricing on booking apps and Google Maps, reviews drive, shoot", "₹1.2 L"],
        ["Total (3 months)", "", "₹6.0 L"]]
tb = s.shapes.add_table(len(rows), 3, I(5.05), I(1.6), W - I(5.6), I(4.6)).table
for j, wv in enumerate([I(2.1), I(4.55), I(0.98)]): tb.columns[j].width = wv
for i, r in enumerate(rows):
    for j, v in enumerate(r):
        c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = v
        ru.font.name = FONT; ru.font.size = Pt(10.8); ru.font.bold = i in (0, 6) or j == 0; ru.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
        c.fill.solid(); c.fill.fore_color.rgb = rgb(SEA if i == 0 else ("FDEBD8" if i == 6 else ("EEF5F6" if i % 2 else "FFFFFF")))
        c.margin_left = c.margin_right = Emu(70000); c.margin_top = c.margin_bottom = Emu(35000)
text(s, I(5.05), I(6.4), W - I(5.6), I(0.5), "Target: +1,200 weekday bed-nights over 3 months at ≤₹500 marketing cost per bed-night. Creator stays use otherwise-empty weekday beds, so their marginal cost is near zero.",
     size=10.8, color=MUTED, margin=0, spacing=1.05)
foot(s, 4)

# 5 CAMPAIGN + EXECUTIONS
s = blank(prs); title(s, "5 · Campaign: 'Alibaug Isn't Just Villas. It's Your Tuesday.'", "Three executions, one idea: the weekday upgrade")
ex = [("FaInstagram", "Instagram reel (15 s)", ["0–3s: a Mumbai desk, rain on the window, a 'Mon 9:58 AM' Slack ping", "3–8s: smash cut to the ferry deck, then a hostel desk facing the sea", "8–13s: kayak at sunset with new friends", "End card: 'Your Tuesday, upgraded. Sea-Fi Weekday Pass from ₹2,999 · goSTOPS Alibaug'"]),
      ("FaShip", "Ferry-dock poster (Gateway & Mandwa)", ["Headline: 'Your commute is 1 hour anyway.'", "Sub: 'Spend it on a ferry. Work from the sea. Back by Friday.'", "QR: book the Ferry + Stay combo", "Visual: a laptop on a hostel desk, the sea and the ferry wake behind"]),
      ("FaLinkedin", "LinkedIn / WhatsApp offsite card", ["'Your next offsite costs less than one team dinner in BKC.'", "Mon–Thu · 10–25 people · dorms, co-work lounge, beach games", "'Book a 2-day offsite → DM us'", "Variant for college groups: 'Post-exam escape: 5th bed free'"])]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (icn, h, bl) in enumerate(ex):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(5.3), fill=TINT, line=None)
    ic(s, x + I(0.2), I(1.78), I(0.58), icn, circle=CORAL if i == 0 else SEA)
    text(s, x + I(0.95), I(1.78), cw - I(1.05), I(0.58), h, size=14, bold=True, color=SEA, anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.0)
    mock = card(s, x + I(0.2), I(2.55), cw - I(0.4), I(1.55), fill=SEA if i != 1 else CORAL, line=None)
    head = {0: "Your Tuesday,\nupgraded.", 1: "Your commute is\n1 hour anyway.", 2: "Offsite < one team\ndinner in BKC."}[i]
    text(s, x + I(0.35), I(2.55), cw - I(0.7), I(1.55), [[(head, {"bold": True, "size": 16, "color": "FFFFFF"})], [("goSTOPS Alibaug · Sea-Fi Weekdays", {"size": 10, "color": SUN, "bold": True})]],
         anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05, para_space=6)
    text(s, x + I(0.2), I(4.25), cw - I(0.35), I(2.6), bullets(bl, size=11), margin=0, spacing=1.08, para_space=4)
foot(s, 5)

# 6 ROLLOUT + KPIs
s = blank(prs); title(s, "6 · Rollout, KPIs & Scale", "Test for four weeks, prove it, then copy the model")
ph = [("Weeks 1–4 · Pilot", "Launch the Pass, 5 creators and the ferry-dock QR. A/B test ₹2,999 against ₹3,499.", "Kill or keep: ≥150 weekday bed-nights and CPA ≤ ₹500"),
      ("Weeks 5–8 · Scale", "Add 5 more creators, launch campus ambassadors and offsite outreach", "Weekday occupancy ≥ 2× the pre-campaign baseline"),
      ("Weeks 9–12 · Habit", "Repeat-stay codes and a 'Tuesday Club' for monthly regulars", "≥20% of Pass buyers rebook within 60 days")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (h, b, k) in enumerate(ph):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(3.2), fill=TINT, line=None)
    text(s, x + I(0.25), I(1.75), cw - I(0.4), I(0.4), h, size=15, bold=True, color=SEA, margin=0)
    text(s, x + I(0.25), I(2.25), cw - I(0.4), I(1.3), b, size=12, color=INK, margin=0, spacing=1.1)
    card(s, x + I(0.2), I(3.65), cw - I(0.4), I(1.0), fill="FFFFFF")
    text(s, x + I(0.35), I(3.65), cw - I(0.7), I(1.0), [[("KPI  ", {"bold": True, "color": CORAL, "size": 11})], [(k, {"size": 11.5, "color": INK})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
card(s, I(0.55), I(4.95), W - I(1.1), I(1.95), fill=SEA, line=None)
text(s, I(0.8), I(5.05), W - I(1.6), I(1.8), [[("Why it scales  ", {"bold": True, "color": SUN, "size": 13})],
     [("• The Sea-Fi Weekday Pass is a template. Any goSTOPS property that's quiet on weekdays and within ~3 hours of a metro (e.g. Mussoorie from Delhi, Coorg from Bengaluru) can run it", {"color": "FFFFFF", "size": 12})],
     [("• Creators and campus ambassadors are paid mostly in empty weekday beds, so cash cost stays low as volume grows", {"color": "FFFFFF", "size": 12})],
     [("• Every weekday bed sold is near-pure margin on fixed costs goSTOPS already carries", {"color": "FFFFFF", "size": 12})]], margin=0, spacing=1.08, para_space=3)
foot(s, 6)

out = os.path.join(HERE, "AshishBommera_goSTOPS_Alibaug.pptx"); prs.save(out); print(out)
