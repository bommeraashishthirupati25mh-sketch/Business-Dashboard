import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
ICON = os.path.join(HERE, "..", "tools", "icons")
NAVY, ORG, INK, MUTED, TINT, LINE, GRN = "14325C", "EF7B2D", "1A2230", "5B6576", "F1F4F9", "D9E0EA", "1E8F6B"
prs = new_deck()
def ic(s, x, y, d, n, circle=NAVY):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.5), I(0.3), I(12.3), I(0.3), k.upper(), size=11, bold=True, color=ORG, margin=0)
    text(s, I(0.5), I(0.58), I(12.3), I(0.6), t, size=24, bold=True, color=NAVY, margin=0)
def foot(s, n, src="Website audit of fabguard.co.in (12 Dec 2026); Urban Company FY26 Annual Report (MD&A); Reuters (17 Sep 2025); team analysis. * = assumption."):
    text(s, I(0.5), I(7.1), I(11.6), I(0.25), "Ashish Bommera · ICFAI Business School · Product Pioneer PRD: Fabguard  |  " + src, size=8.3, color=MUTED, margin=0)
    text(s, I(12.3), I(7.1), I(0.5), I(0.25), f"{n}/8", size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def tbl(s, x, y, w, rows, widths, size=10.5, hl=()):
    tb = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, I(0.36) * len(rows)).table
    for j, wv in enumerate(widths): tb.columns[j].width = wv
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = str(v)
            ru.font.name = FONT; ru.font.size = Pt(size); ru.font.bold = i == 0 or j == 0 or i in hl; ru.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(NAVY if i == 0 else ("FDEBDD" if i in hl else ("F1F4F9" if i % 2 else "FFFFFF")))
            c.margin_left = c.margin_right = Emu(60000); c.margin_top = c.margin_bottom = Emu(30000)
def qtag(s, x, y, q):
    box(s, x, y, I(0.5), I(0.3), fill=ORG, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
    text(s, x, y, I(0.5), I(0.3), q, size=10, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0)

# 1 COVER + EXEC SUMMARY
s = blank(prs); box(s, 0, 0, W, H, fill=NAVY)
text(s, I(0.6), I(0.6), I(12), I(0.35), "PRODUCT PIONEER · BOOK MY MENTOR × UNSTOP · LIVE PROJECT PRD", size=12, bold=True, color=ORG, margin=0)
text(s, I(0.6), I(1.05), I(12), I(1.3), "Fabguard: from 'pan-India' promises to one city that can't live without it", size=34, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.6), I(2.45), I(12), I(0.4), "Ashish Bommera · ICFAI Business School  |  Answers to Q1–Q9, traced from diagnosis (Q6–Q7) to users (Q3–Q5) to execution (Q1–Q2, Q8–Q9)", size=13, color="C9D4E6", margin=0)
ex = [("Diagnosis (Q6, Q7)", "Fabguard sells 'pan-India' trust it can't prove. Its prices are only visit charges, so customers fear surprise bills. It spreads two businesses (repairs + laundry) thinly across one city with no density."),
      ("Who and why (Q3–Q5)", "Win the time-poor apartment households in a few dense clusters: working couples, elderly parents and tenants. They need trusted, upfront-priced, on-time fixes and weekly laundry."),
      ("Product and PMF (Q2, Q4)", "Fixed-price rate card for the top 30 jobs, verified-pro profiles, a 30-day re-fix warranty, booked slots and a weekly laundry plan. PMF = 40% 60-day repeat rate + 40% 'very disappointed'."),
      ("Money and growth (Q1, Q8, Q9)", "₹99/month FabCare plan + 20% take rate. Zero-budget growth through RWAs, WhatsApp, Google reviews and pro referrals. Expand cluster → city → 2 nearby cities only after the PMF gates are met.")]
cw = (W - I(1.2) - I(0.45)) / 4
for i, (h, b) in enumerate(ex):
    x = I(0.6) + i * (cw + I(0.15))
    card(s, x, I(3.15), cw, I(3.75), fill="1E4275", line=None)
    text(s, x + I(0.2), I(3.3), cw - I(0.35), I(0.5), h, size=14, bold=True, color=ORG, margin=0)
    text(s, x + I(0.2), I(3.85), cw - I(0.35), I(3.0), b, size=11.5, color="FFFFFF", margin=0, spacing=1.12)

# 2 WEBSITE AUDIT (Q6)
s = blank(prs); title(s, "Q6 · Website audit (fabguard.co.in)", "The site asks for trust it hasn't earned, then hides the price")
rows = [["What we saw on the site", "Why it hurts conversion", "Fix"],
        ["'Pan India coverage' and testimonials tagged Delhi, Mumbai, Bengaluru, but the platform serves one city", "Overclaiming destroys credibility the moment a user checks their own city", "Show the real launch city and areas served; a pincode checker on the home page"],
        ["'1000+ customers', '4.9★ from 1000+ reviews', '100% satisfaction': no link to where the reviews live", "Unverifiable claims read as fake to first-time users", "Embed live Google reviews; show the count honestly"],
        ["Prices are 'visit charges' (₹100–150); the final price is set after inspection", "Fear of a surprise bill is the #1 reason to stay with the known local guy", "Fixed rate card for the top 30 jobs; price shown before booking"],
        ["Memberships ₹2,000–2,499/yr for just 10% off; Gold (₹2,000) covers only laundry yet costs nearly as much as Platinum", "A weak, confusing value ladder for a brand-new customer", "One ₹99/month plan; see Q8"],
        ["No time slots, technician profiles, warranty or booking confirmation flow visible", "No reassurance about who will come or when", "Slot picker, pro photo/ID/rating, 30-day re-fix promise"],
        ["Mixed Hinglish/English copy; footer shows 'Ahad Tech Labs' and '©BAT Software'; LinkedIn is a personal profile", "Brand feels unfinished, which adds to the trust gap", "One brand voice; a company LinkedIn page; a consistent legal name"]]
tbl(s, I(0.5), I(1.4), W - I(1.0), rows, [I(4.4), I(3.95), I(3.98)], size=10.3, hl=(1, 3))
foot(s, 2)

# 3 RCA (Q7)
s = blank(prs); title(s, "Q7 · Root cause analysis", "Not flourishing = no density, no trust, no reason to come back")
card(s, I(0.5), I(1.4), I(3.3), I(5.5), fill=NAVY, line=None)
text(s, I(0.7), I(1.55), I(2.95), I(5.3), [[("SYMPTOM", {"bold": True, "color": ORG, "size": 12})], [("Low and irregular orders in the only city it serves, despite a broad catalogue and memberships.", {"color": "FFFFFF", "size": 12.5})],
     [("", {"size": 6})], [("5-WHYS (summary)", {"bold": True, "color": ORG, "size": 12})],
     [("Why low orders? → First-time users don't book. → Why? → They can't see the final price or who will come. → Why? → The product was built as a listing, not a service with standards. → Why? → The team chased breadth (6 services, 'pan-India') before proving one loop in one area.", {"color": "FFFFFF", "size": 11.5})]],
     margin=0, spacing=1.1, para_space=4)
causes = [("FaUserShield", "Trust deficit", "Unverifiable claims, no visible pro vetting, no warranty. Home entry needs high trust, especially for elderly users and women living alone."),
          ("FaRupeeSign", "Price uncertainty", "Visit-charge-only pricing creates fear of a surprise bill. Customers default to the known local electrician."),
          ("FaMapLocationDot", "No density", "Serving a whole city thinly means long travel, slow arrival and idle pros. Supply quality drops, and pros leave."),
          ("FaShirt", "Two businesses, one brand", "Laundry (weekly, logistics) and repairs (occasional, skilled) need different operations. Neither gets done well."),
          ("FaRoute", "No retention loop", "Repairs are infrequent. Without a habit product (laundry plan, maintenance check) there's no reason to reopen the app.")]
y = I(1.4)
for icn, h, b in causes:
    card(s, I(3.95), y, W - I(4.45), I(1.02), fill=TINT, line=None)
    ic(s, I(4.12), y + I(0.2), I(0.6), icn, circle=ORG if icn == "FaUserShield" else NAVY)
    text(s, I(4.9), y, I(2.35), I(1.02), h, size=13.5, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, I(7.3), y, W - I(7.95), I(1.02), b, size=11, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
    y += I(1.1)
foot(s, 3)

# 4 MARKET RESEARCH + PERSONAS (Q3, Q5)
s = blank(prs); title(s, "Q3 · Market research  ·  Q5 · Personas", "A huge, offline market. Win it apartment block by apartment block")
mk = [("₹5.1–5.2 lakh cr", "India home-services market (FY25)"), ("<1%", "is booked online (₹4,100–4,300 cr)"), ("₹1,144 cr", "Urban Company FY25 revenue; listed Sep 2025 at ~$3 bn"), ("22.4%", "online on-demand services CAGR, 2023–30 (Grand View, via Reuters)")]
cw = (W - I(1.0) - I(0.45)) / 4
for i, (v, l) in enumerate(mk):
    x = I(0.5) + i * (cw + I(0.15)); card(s, x, I(1.35), cw, I(1.15), fill=TINT, line=None)
    text(s, x + I(0.18), I(1.4), cw - I(0.3), I(0.55), v, size=22, bold=True, color=ORG if i == 1 else NAVY, margin=0)
    text(s, x + I(0.18), I(1.95), cw - I(0.3), I(0.55), l, size=10.5, color=INK, margin=0, spacing=1.0)
text(s, I(0.5), I(2.62), W - I(1.0), I(0.45), [[("Insight: ", {"bold": True, "color": NAVY}), ("the competitor is the neighbourhood handyman, not Urban Company. Fabguard wins where UC is thin (non-metro cities, mid-price repairs, laundry) by matching the handyman's familiarity and adding fixed prices and accountability.", {})]],
     size=11.2, color=INK, margin=0, spacing=1.05)
ps = [("FaHouseUser", "Priya & Rahul, 30, working couple", "Goal: fixes done without taking leave. Frustration: no-shows, vague prices. Driver: booked slot plus upfront price. Uses: repairs + weekly laundry."),
      ("FaUserShield", "Mr & Mrs Sharma, 64, retired", "Goal: safe, honest help at home. Frustration: strangers, being overcharged. Driver: verified pro, the same familiar technician, COD. Uses: plumbing, electrical."),
      ("FaShirt", "Aman, 24, tenant / PG resident", "Goal: clean, ironed clothes weekly at low cost. Frustration: no washing machine or time. Driver: a cheap weekly plan and pickup. Uses: laundry, ironing."),
      ("FaBuilding", "Mrs Rao, landlord / PG owner", "Goal: quick turnaround between tenants. Frustration: chasing 4 different repairmen. Driver: one vendor, monthly invoice. Uses: bundled maintenance (B2B).")]
cw = (W - I(1.0) - I(0.45)) / 4
for i, (icn, h, b) in enumerate(ps):
    x = I(0.5) + i * (cw + I(0.15)); card(s, x, I(3.2), cw, I(3.7), fill="FFFFFF")
    ic(s, x + I(0.2), I(3.35), I(0.6), icn, circle=ORG if i == 0 else NAVY)
    text(s, x + I(0.2), I(4.05), cw - I(0.35), I(0.55), h, size=13, bold=True, color=NAVY, margin=0, spacing=1.0)
    text(s, x + I(0.2), I(4.65), cw - I(0.35), I(2.2), b, size=11, color=INK, margin=0, spacing=1.1)
foot(s, 4)

# 5 PROBLEMS->SOLUTIONS + PMF (Q4, Q2)
s = blank(prs); title(s, "Q4 · Problems → product solutions  ·  Q2 · Product-market fit", "Five features that turn a listing into a service people trust")
rows = [["Customer problem", "Product / service solution"],
        ["'I don't know what it will cost'", "Fixed-price rate card for the top 30 jobs; quote approved in-app before work"],
        ["'Who is coming into my home?'", "Verified pro profile: photo, ID check, rating, jobs done; same-pro rebooking"],
        ["'They never come on time'", "2-hour booked slots, live ETA on WhatsApp, ₹50 credit if late"],
        ["'What if it breaks again?'", "30-day free re-fix warranty on every repair"],
        ["'Laundry eats my weekend'", "Weekly pickup plan with fixed per-kg pricing and 48-hour return"]]
tbl(s, I(0.5), I(1.4), I(7.4), rows, [I(2.6), I(4.8)], size=11)
x0 = I(8.15); w0 = W - x0 - I(0.5)
card(s, x0, I(1.4), w0, I(5.5), fill=NAVY, line=None)
text(s, x0 + I(0.25), I(1.55), w0 - I(0.45), I(5.3), [[("PMF: value proposition", {"bold": True, "color": ORG, "size": 13})],
     [("'Trusted home help at a fixed price, on time, guaranteed', focused on one cluster at a time.", {"color": "FFFFFF", "size": 11.5})],
     [("", {"size": 5})], [("PMF metrics & targets*", {"bold": True, "color": ORG, "size": 13})],
     [("• 60-day repeat rate ≥ 40%", {"color": "FFFFFF", "size": 11.5})], [("• Sean Ellis test: ≥ 40% 'very disappointed' without Fabguard", {"color": "FFFFFF", "size": 11.5})],
     [("• NPS ≥ 50 · on-time arrival ≥ 90% · re-fix rate ≤ 5%", {"color": "FFFFFF", "size": 11.5})], [("• ≥ 50% of new users come organically (referral or RWA)", {"color": "FFFFFF", "size": 11.5})],
     [("", {"size": 5})], [("Validation milestones", {"bold": True, "color": ORG, "size": 13})],
     [("M1: 3 apartment clusters, 300 households · M2: repeat ≥ 40% for 2 cohorts · M3: pro utilisation ≥ 60% → only then expand", {"color": "FFFFFF", "size": 11.5})]],
     margin=0, spacing=1.08, para_space=3)
card(s, I(0.5), I(4.15), I(7.4), I(2.75), fill=TINT, line=None)
text(s, I(0.7), I(4.25), I(7.0), I(2.6), [[("Build order (what ships first)", {"bold": True, "color": NAVY, "size": 13})],
     [("Weeks 1–4: ", {"bold": True}), ("rate card, honest city and areas page, embedded Google reviews, slot picker (fixes Q6 issues)", {})],
     [("Weeks 5–8: ", {"bold": True}), ("pro profiles, WhatsApp booking and ETA bot, warranty claim flow", {})],
     [("Weeks 9–12: ", {"bold": True}), ("weekly laundry plan, FabCare membership, referral credits, landlord (B2B) monthly invoice", {})]],
     size=11.3, color=INK, margin=0, spacing=1.1, para_space=4)
foot(s, 5)

# 6 PRICING & BUSINESS MODEL (Q8)
s = blank(prs); title(s, "Q8 · Pricing strategy & business model", "Fixed prices for customers, fuller days for pros, ~20% for the platform")
rows = [["Revenue line*", "Customer price", "Pro / partner gets", "Platform keeps"],
        ["Repair job (avg ticket)", "₹600 fixed rate-card price", "₹480 (80%)", "₹120 (20% take rate)"],
        ["Visit-only diagnosis", "₹149, waived if the job is booked", "₹100", "₹49"],
        ["Weekly laundry plan", "₹699/month (≈12 kg)", "₹420 to laundry partner", "₹279 (40%) incl. logistics"],
        ["FabCare membership", "₹99/month: no visit fees, priority slots, 10% off", "n/a", "₹99, plus higher frequency"],
        ["Landlord / PG maintenance (B2B)", "₹1,999/month per property, bundled", "Per-job payouts", "~25% margin"]]
tbl(s, I(0.5), I(1.4), W - I(1.0), rows, [I(3.0), I(3.6), I(2.8), I(2.93)], size=11, hl=(4,))
uc = [("Unit economics per repair*", "₹120 take − ₹15 payment/support − ₹25 CAC (amortised, organic-led) = ₹80 contribution per job"),
      ("Pro economics*", "Density means 5–6 jobs a day instead of 2–3, so a pro earns ₹2,400–2,900/day. That's why good pros stay"),
      ("Why ₹99/month beats ₹2,000/year", "A low upfront commitment lowers trial risk. It's ₹1,188/yr, priced below the current Gold plan, and it builds habit")]
cw = (W - I(1.0) - I(0.3)) / 3
for i, (h, b) in enumerate(uc):
    x = I(0.5) + i * (cw + I(0.15)); card(s, x, I(4.4), cw, I(2.5), fill=TINT if i else NAVY, line=None)
    text(s, x + I(0.22), I(4.55), cw - I(0.4), I(2.3), [[(h, {"bold": True, "size": 13.5, "color": ORG if i == 0 else NAVY})], [(b, {"size": 11.5, "color": "FFFFFF" if i == 0 else INK})]],
         margin=0, spacing=1.1, para_space=4)
foot(s, 6)

# 7 EXPANSION + ZERO-BUDGET GTM (Q1, Q9)
s = blank(prs); title(s, "Q1 · Expansion & scalability  ·  Q9 · Zero-budget GTM", "Grow like a neighbourhood brand: block, cluster, city, then the next city")
ph = [("Phase 1 · 0–3 months", "3 apartment clusters", "• RWA tie-ups: a free 'Fix-it Sunday' camp in each society\n• Society WhatsApp groups: verified-pro intro and the rate card\n• Google Business Profile with review requests after every job"),
      ("Phase 2 · 3–9 months", "Whole launch city", "• Referral: ₹100 credit for both sides\n• Pros bring their own clients (they earn more on Fabguard)\n• Hardware-store and laundry-counter QR posters; local Instagram and Justdial"),
      ("Phase 3 · 9–18 months", "2 nearby cities", "• Replicate the cluster playbook with a local partner hub (franchise-light)\n• Landlord and PG accounts for recurring B2B revenue\n• Expand only when the PMF gates (Q2) are met")]
cw = (W - I(1.0) - I(0.3)) / 3
for i, (h, sub, b) in enumerate(ph):
    x = I(0.5) + i * (cw + I(0.15)); card(s, x, I(1.4), cw, I(3.65), fill=TINT, line=None)
    text(s, x + I(0.22), I(1.52), cw - I(0.4), I(0.35), h, size=11, bold=True, color=ORG, margin=0)
    text(s, x + I(0.22), I(1.85), cw - I(0.4), I(0.45), sub, size=16, bold=True, color=NAVY, margin=0)
    text(s, x + I(0.22), I(2.4), cw - I(0.4), I(2.6), b, size=11.3, color=INK, margin=0, spacing=1.15)
card(s, I(0.5), I(5.2), W - I(1.0), I(1.7), fill=NAVY, line=None)
text(s, I(0.75), I(5.3), W - I(1.5), I(1.5), [[("Why this scales  ", {"bold": True, "color": ORG, "size": 13})],
     [("• Density first: 5–6 jobs a day per pro inside a cluster cuts travel and arrival time, and keeps the best pros", {"color": "FFFFFF", "size": 11.5})],
     [("• A repeatable playbook (RWA camp → WhatsApp group → reviews → referrals) costs almost nothing per cluster", {"color": "FFFFFF", "size": 11.5})],
     [("• Laundry and FabCare give a weekly habit, so repair demand comes to Fabguard first", {"color": "FFFFFF", "size": 11.5})]],
     margin=0, spacing=1.08, para_space=2)
foot(s, 7)

# 8 ROADMAP & KPIs
s = blank(prs); title(s, "Roadmap, KPIs & risks", "90 days to prove it in three clusters before spending on growth")
rows = [["Metric*", "Today (est.)", "Day 90 target", "Month 12 target"],
        ["Active clusters", "Whole city, thin", "3", "12 (whole city)"],
        ["Monthly orders", "Low, irregular", "900", "6,000"],
        ["60-day repeat rate", "Unknown", "35%", "45%"],
        ["On-time arrival", "Not tracked", "85%", "92%"],
        ["Organic share of new users", "Not tracked", "50%", "65%"],
        ["Contribution per repair", "Not tracked", "₹50", "₹80"]]
tbl(s, I(0.5), I(1.4), I(7.6), rows, [I(2.6), I(1.6), I(1.6), I(1.8)], size=11.5)
x0 = I(8.35); w0 = W - x0 - I(0.5)
card(s, x0, I(1.4), w0, I(5.5), fill=TINT, line=None)
text(s, x0 + I(0.22), I(1.55), w0 - I(0.4), I(5.3), [[("Key risks → mitigation", {"bold": True, "color": NAVY, "size": 13})],
     [("Pro supply quality → ", {"bold": True}), ("vetting, training day, rating-based job allocation", {})],
     [("Price-matching by the local handyman → ", {"bold": True}), ("compete on warranty and reliability, not price", {})],
     [("Laundry logistics cost → ", {"bold": True}), ("cluster-batched pickups, partner laundries", {})],
     [("COD leakage → ", {"bold": True}), ("UPI-first with COD kept for the elderly persona", {})],
     [("", {"size": 6})], [("North-star metric", {"bold": True, "color": ORG, "size": 13})],
     [("Weekly households served per cluster: it captures trust, frequency and density in one number.", {})]],
     size=11.3, color=INK, margin=0, spacing=1.1, para_space=5)
text(s, I(0.5), I(4.4), I(7.6), I(2.4), [[("Assumptions & method", {"bold": True, "color": NAVY, "size": 12})],
     [("Figures marked * are planning assumptions. Fabguard does not publish its order volumes or financials. The website audit was done on 12 Dec 2026. Market figures come from Urban Company's FY26 annual report (Indian home-services industry overview) and Reuters' coverage of the September 2025 Urban Company IPO.", {})]],
     size=10.5, color=MUTED, margin=0, spacing=1.1, para_space=3)
foot(s, 8)
out = os.path.join(HERE, "AshishBommera_ProductPioneer_Fabguard.pptx"); prs.save(out); print(out)
