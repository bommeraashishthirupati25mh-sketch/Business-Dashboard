import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
FN = json.load(open(os.path.join(HERE, "funnel.json")))
ICON = os.path.join(HERE, "..", "tools", "icons")
NAVY, GOLD, INK, MUTED, TINT, LINE, TEAL = "1C2654", "C9962B", "1B1E28", "5E6473", "F2F3F8", "DADDE8", "2F7D7A"
prs = new_deck()
def ic(s, x, y, d, n, circle=NAVY):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.55), I(0.36), I(12), I(0.3), k.upper(), size=11, bold=True, color=GOLD, margin=0)
    text(s, I(0.55), I(0.66), I(12.3), I(0.65), t, size=26, bold=True, color=NAVY, margin=0, spacing=0.95)
def foot(s, n, src="Desk audit from the App Store listing, release notes (v2.0.22–3.0.7) and reviews; WealthNest case brief; team analysis."):
    text(s, I(0.55), I(7.08), I(11), I(0.25), "Ashish Bommera · ICFAI Business School · Management & Growth  |  " + src, size=8.5, color=MUTED, margin=0)
    text(s, I(12.3), I(7.08), I(0.5), I(0.25), str(n), size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def cards_row(s, items, y, h, cols=None, circ=NAVY, title_size=14, body_size=11.5):
    n = len(items); cw = (W - I(1.1) - I(0.15) * (n - 1)) / n
    for i, it in enumerate(items):
        icn, t, b = it[:3]; x = I(0.55) + i * (cw + I(0.15))
        card(s, x, y, cw, h, fill=TINT, line=None)
        ic(s, x + I(0.2), y + I(0.2), I(0.58), icn, circle=(it[3] if len(it) > 3 else circ))
        text(s, x + I(0.2), y + I(0.9), cw - I(0.35), I(0.55), t, size=title_size, bold=True, color=NAVY, margin=0, spacing=1.0)
        text(s, x + I(0.2), y + I(1.45), cw - I(0.35), h - I(1.5), b, size=body_size, color=INK, margin=0, spacing=1.1)
def table(s, x, y, w, rows, widths, hl=None, size=11):
    tb = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, I(0.4) * len(rows)).table
    for j, wv in enumerate(widths): tb.columns[j].width = wv
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = str(v)
            ru.font.name = FONT; ru.font.size = Pt(size); ru.font.bold = i == 0 or (hl and i in hl); ru.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(NAVY if i == 0 else ("FBF3E2" if hl and i in hl else ("F2F3F8" if i % 2 else "FFFFFF")))
            c.margin_left = c.margin_right = Emu(70000); c.margin_top = c.margin_bottom = Emu(35000)
    return tb

# COVER
s = blank(prs); box(s, 0, 0, W, H, fill=NAVY)
text(s, I(0.75), I(1.5), I(11), I(0.35), "WEALTHNEST NATIONAL CASE STUDY CHALLENGE 2026 · TRACK 1: MANAGEMENT & GROWTH", size=13, bold=True, color=GOLD, margin=0)
text(s, I(0.75), I(2.0), I(8.6), I(1.9), "1,00,000 families, one screen: a trust-first growth plan", size=40, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.75), I(4.15), I(8.3), I(0.8), "Win the household's 'family CFO' through the people they already trust with money (their CA, their employer, their family), at ₹85 per high-intent user",
     size=16, color="CBD2EA", spacing=1.1, margin=0)
text(s, I(0.75), I(6.0), I(9), I(0.7), [[("Team: Ashish Bommera  ·  Member: Ashish Bommera, ICFAI Business School", {"bold": True, "color": "FFFFFF", "size": 14})],
     [("Track: Management & Growth Strategy  ·  Sub-track: n/a", {"color": "CBD2EA", "size": 12})]], margin=0)
for i, (v, l) in enumerate([("1,00,000", "high-intent users, 12 months"), ("₹85 L", "total cash budget"), ("₹85", "per high-intent user"), ("0.30", "family-invite viral factor")]):
    y = I(1.6) + i * I(1.15)
    text(s, I(9.9), y, I(3.0), I(0.55), v, size=30, bold=True, color=GOLD, margin=0)
    text(s, I(9.9), y + I(0.55), I(3.0), I(0.4), l, size=12, color="CBD2EA", margin=0)

# 1 EXEC SUMMARY
s = blank(prs); title(s, "1 · Executive Summary", "Borrow trust from CAs, employers and family. Don't buy it with ads")
cards_row(s, [("FaUserTie", "Who", "The household 'family CFO': a 32–48-year-old professional managing money for a spouse and parents, ₹50L–5Cr investable. Second segment: NRIs looking after parents' money in India."),
              ("FaMagnifyingGlassChart", "The hook", "Lead with a free 'Family Readiness Check' (missing nominees, insurance gaps, idle cash). It's the moment reviewers praise, and a reason to link accounts on day one."),
              ("FaFileInvoiceDollar", "The engine", "CAs and corporate HR teams already hold the trust and the moment (tax season). 70,000 seed users come from four channels, with depth in CA partners."),
              ("FaShareNodes", "The loop", "Each linked user invites the family members whose gaps were found. A 0.30 viral factor adds 30,000 users at ₹50 each.", GOLD),
              ("FaFlask", "Proof in 90 days", "Three experiments with kill or scale thresholds. Scale CA partners only if ≥15 linked families per CA in 30 days.")],
          I(1.6), I(4.2), body_size=11.2)
card(s, I(0.55), I(6.0), W - I(1.1), I(0.9), fill=NAVY, line=None)
text(s, I(0.8), I(6.0), W - I(1.6), I(0.9), [[("Outcome:  ", {"bold": True, "color": GOLD, "size": 13}),
     ("1,00,000 high-intent users (downloaded, signed up and ≥1 account linked) in 12 months, from ~2.3 lakh downloads, ₹85 L cash, and no celebrities or crore-scale ad spend.", {"color": "FFFFFF", "size": 13})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0)
foot(s, 1)

# 2 TARGET USER
s = blank(prs); title(s, "2 · Target User", "The downloader manages money for three or more people")
segs = [("FaUserTie", "Segment A: the metro 'family CFO'  (≈70% of the plan)",
         ["32–48, salaried IT/BFSI/consulting professional in a metro or tier-1 city; household investable assets ₹50L–5Cr",
          "Holds MFs, EPF, FDs and insurance across 3–4 apps, plus parents' FDs and gold on paper",
          "Trigger moments: tax season (Jan–Mar), a parent's retirement, a new child, an insurance renewal",
          "Why they stay: the family view and nominee or insurance gap alerts. A review literally says one found a missing MF nominee"]),
        ("FaPlaneDeparture", "Segment B: the NRI child  (≈30% of the plan)",
         ["Lives abroad and manages ageing parents' Indian FDs, MFs, insurance and property remotely",
          "Pain: no single picture, the inheritance and nominee risk is high, and they can't visit the bank",
          "Trigger moments: a parent's health event, an annual India visit, FD maturities",
          "Why they stay: permissioned family access, so they can see the parent's assets without logging into the parent's accounts"])]
for i, (icn, h, bl) in enumerate(segs):
    x = I(0.55) + i * I(6.24)
    card(s, x, I(1.6), I(6.0), I(4.55), fill=TINT, line=None)
    ic(s, x + I(0.25), I(1.8), I(0.62), icn, circle=NAVY if i == 0 else TEAL)
    text(s, x + I(1.05), I(1.8), I(4.8), I(0.62), h, size=15, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x + I(0.3), I(2.65), I(5.45), I(3.4), bullets(bl, size=12), spacing=1.1, para_space=6, margin=0)
card(s, I(0.55), I(6.3), W - I(1.1), I(0.62), fill="FBF3E2", line=None)
text(s, I(0.8), I(6.3), W - I(1.6), I(0.62), "Not targeted: first-time investors under ₹10L (low intent to link many accounts) and ultra-HNI families (served by private banks).",
     size=12, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0)
foot(s, 2)

# 3 COMPETITOR TEARDOWN
s = blank(prs); title(s, "3 · Competitor Teardown", "Nobody owns the family's whole picture yet")
rows = [["Platform type (examples)", "How they acquire users", "Positioning", "Where they fall short for families"],
        ["DIY brokers & MF apps (Groww, Zerodha)", "Mass digital ads, referrals, content, low-cost onboarding", "Cheap, simple investing for one person", "One login per person; no parents' FDs, insurance or nominees"],
        ["Net-worth & MF trackers (INDmoney, Kuvera)", "Free tracking as the hook, upsell to investing", "'See all your money' for an individual", "Family features are thin or MF-only; little insurance or inheritance view"],
        ["Affluent wealth managers (e.g. Dezerv)", "RM-led sales, referrals, high minimums", "Managed portfolios for the affluent", "Product-led and narrow; skip the ₹50L–2Cr family's full balance sheet"],
        ["Bank wealth desks (private banks)", "Existing bank relationship", "Trust plus an RM", "Only the bank's own products; RM cost rules out sub-₹5Cr families"],
        ["WealthNest", "Today: app stores, LinkedIn content, referral code", "Family wealth manager, SEBI RIA, 4-I", "Strong product, but acquisition is still DIY. Our plan fixes this"]]
table(s, I(0.55), I(1.6), W - I(1.1), rows, [I(2.9), I(3.2), I(2.75), I(3.38)], hl=[5], size=11)
card(s, I(0.55), I(5.65), W - I(1.1), I(1.25), fill=NAVY, line=None)
text(s, I(0.8), I(5.65), W - I(1.6), I(1.25), [[("The gap we exploit:  ", {"bold": True, "color": GOLD, "size": 13}),
     ("Competitors win the individual with ads and free trading. WealthNest's edge is the whole household plus fee-only SEBI RIA advice. So we acquire through the household's trusted advisers and the family's own invitations, where competitors aren't present.", {"color": "FFFFFF", "size": 12.5})]],
     anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.08)
foot(s, 3, "Positioning summarised from competitors' public app-store and website messaging (Dec 2026); team analysis.")

# 4 PRODUCT AUDIT
s = blank(prs); title(s, "4 · Product Audit: Download to First Linked Account", "Three likely drop-off points sit between sign-up and the first link")
steps = [("FaMobileScreen", "Download & sign in", "Free, no card. '~3 minutes to your first full picture'"),
         ("FaLink", "Link (AA) or import CAS", "AA consent per institution or a CAS PDF upload. Repeated import fixes in releases"),
         ("FaPeopleRoof", "See the family picture", "'All Members' dashboard. Insights flag nominees and idle cash"),
         ("FaUserCheck", "Invite family", "Permissioned access. Referral is a code in Profile"),
         ("FaFileInvoiceDollar", "Ascent / advice", "30-day trial, then paid. Aadhaar e-sign for advice")]
sw = (W - I(1.1) - I(0.12) * 4) / 5
for i, (icn, h, b) in enumerate(steps):
    x = I(0.55) + i * (sw + I(0.12))
    card(s, x, I(1.6), sw, I(2.2), fill=TINT, line=None)
    ic(s, x + I(0.18), I(1.75), I(0.55), icn, circle=GOLD if i in (1, 3) else NAVY)
    text(s, x + I(0.18), I(2.38), sw - I(0.3), I(0.4), f"{i+1}. {h}", size=12.5, bold=True, color=NAVY, margin=0)
    text(s, x + I(0.18), I(2.8), sw - I(0.3), I(1.0), b, size=10.8, color=INK, margin=0, spacing=1.05)
drops = [("Drop-off 1 · Trust wall at linking", "Users are asked to consent to bank and investment data from a brand they just met. The case brief notes people don't link accounts in the first five minutes.",
          "Fix: show a 'Family Readiness Check' from a CAS upload before AA consent, with the value first."),
         ("Drop-off 2 · Import friction", "Release notes repeatedly add 'clearer import status messages' and import fixes. That signals failed or unclear CAS imports.",
          "Fix: a progress tracker, auto-retry and a WhatsApp reminder when an import stalls."),
         ("Drop-off 3 · The loop starts too late", "Family invite is step 3 of onboarding, and the referral code sits in Profile, away from the moment a gap is found.",
          "Fix: 'Your father's FD has no nominee: invite him to fix it' as an in-insight invite.")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (h, b, f) in enumerate(drops):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(3.95), cw, I(2.95), fill="FFFFFF")
    text(s, x + I(0.22), I(4.05), cw - I(0.4), I(2.8), [[(h, {"bold": True, "color": GOLD, "size": 13})], [(b, {"size": 11, "color": INK})], [(f, {"size": 11, "bold": True, "color": TEAL})]],
         margin=0, spacing=1.08, para_space=5)
foot(s, 4, "Audit method: App Store listing, 10 release notes and user reviews (Dec 2026); in-app timings to be validated in week 1.")

# 5 HOOK
s = blank(prs); title(s, "5 · The Hook: a 'Family Readiness Check'", "Give value before asking for consent")
left = [("FaListCheck", "What it is", "Upload one CAS statement (no AA consent needed) and get a free one-screen report: missing nominees, insurance gaps, idle cash, concentration risk, KYC gaps."),
        ("FaShieldHalved", "Why it works", "It turns the app's best moment, a review's 'found a missing nominee', into the opening move. Risk-free first value lowers the trust wall at linking."),
        ("FaShareNodes", "Why it spreads", "Gaps are about family members. Fixing a parent's nominee needs the parent, which creates a natural, non-spammy reason to invite them.")]
for i, (icn, h, b) in enumerate(left):
    y = I(1.6) + i * I(1.78)
    card(s, I(0.55), y, I(6.6), I(1.65), fill=TINT, line=None)
    ic(s, I(0.75), y + I(0.25), I(0.62), icn, circle=GOLD if i == 2 else NAVY)
    text(s, I(1.6), y + I(0.12), I(5.4), I(1.45), [[(h, {"bold": True, "color": NAVY, "size": 14})], [(b, {"size": 11.8, "color": INK})]], margin=0, spacing=1.08, anchor=MSO_ANCHOR.MIDDLE)
x0 = I(7.4); w0 = W - x0 - I(0.55)
card(s, x0, I(1.6), w0, I(5.3), fill=NAVY, line=None)
text(s, x0 + I(0.3), I(1.75), w0 - I(0.5), I(0.4), "SAMPLE REPORT (ILLUSTRATIVE)", size=11, bold=True, color=GOLD, margin=0)
mock = [("Family Readiness Score", "62 / 100"), ("Mutual funds without a nominee", "2 folios"), ("Health cover gap (parents)", "₹10 L short"),
        ("Idle cash above 6-month buffer", "₹4.2 L"), ("Top fund-house concentration", "48%"), ("Next step", "Invite Papa to fix nominee →")]
yy = I(2.25)
for k, v in mock:
    card(s, x0 + I(0.3), yy, w0 - I(0.6), I(0.6), fill="2A3570", line=None)
    text(s, x0 + I(0.5), yy, I(3.1), I(0.6), k, size=12, color="E1E5F5", anchor=MSO_ANCHOR.MIDDLE, margin=0)
    text(s, x0 + I(3.5), yy, w0 - I(3.95), I(0.6), v, size=12.5, bold=True, color=GOLD, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    yy += I(0.72)
text(s, x0 + I(0.3), I(6.6), w0 - I(0.5), I(0.3), "Sample data only. No real user data is shown.", size=9.5, color="AEB6D6", margin=0)
foot(s, 5)

# 6 ACQUISITION PLAN
s = blank(prs); title(s, "6 · Acquisition Plan", f"Four channels, ₹{FN['cash_l']:.0f} L in 12 months, with depth in CA partners")
cd = CategoryChartData(); cd.categories = [r["channel"] for r in FN["rows"]] + ["Family-invite & referral loop"]
cd.add_series("High-intent users", [r["high_intent"] for r in FN["rows"]] + [FN["viral"]])
card(s, I(0.55), I(1.6), I(5.4), I(5.3), fill="FFFFFF")
text(s, I(0.8), I(1.72), I(5), I(0.3), "HIGH-INTENT USERS BY SOURCE (12 MONTHS)", size=11, bold=True, color=GOLD, margin=0)
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, I(0.7), I(2.0), I(5.1), I(4.7), cd); ch = gf.chart
ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(10.5)
pl = ch.plots[0]; pl.gap_width = 50; pl.has_data_labels = True; pl.data_labels.number_format = '#,##0'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.bold = True
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(NAVY)
pt = pl.series[0].points[4]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(GOLD)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.category_axis.reverse_order = True; ch.value_axis.maximum_scale = 40000
rows = [["Channel", "How it works", "Budget", "₹ / high-intent user"]]
how = ["1,500 CAs run the Readiness Check for client families in tax season. CA earns free Ascent seats and a co-branded report",
       "120 HR 'family money' sessions at tech and BFSI firms, 400 attendees each, with the Readiness Check run live",
       "Nominee and insurance-gap explainers, CAS import guides, NRI and alumni WhatsApp groups",
       "Search intent only ('CAS statement', 'MF nominee check'), retargeting site visitors",
       "₹50 Ascent credit when an invited member links an account"]
for r, h in zip(FN["rows"] + [dict(channel="Family-invite & referral loop", budget_l=FN["ref_cost_l"], cost_per_hi=50)], how):
    rows.append([r["channel"], h, f"₹{r['budget_l']:.0f} L", f"₹{r['cost_per_hi']}"])
rows.append(["Total", "", f"₹{FN['cash_l']:.0f} L", f"₹{FN['blended_cpi']} blended"])
table(s, I(6.15), I(1.6), W - I(6.7), rows, [I(1.75), I(2.75), I(0.75), I(1.2)], hl=[6], size=10)
foot(s, 6, "Budget assumptions: 12-month horizon, ~₹7 L/month cash, a 2-person growth team; CA rewards are in-kind (Ascent seats).")

# 7 GROWTH LOOP
s = blank(prs); title(s, "7 · Growth Loop: Built on the Family View", "Every gap found is a reason to invite the family member who can fix it")
loop = [("1  Link", "A family CFO links accounts or uploads a CAS"), ("2  Gap found", "'Papa's FD has no nominee' or 'Mom's health cover is short'"),
        ("3  Invite to fix", "One-tap WhatsApp invite with the fix pre-filled. Permissioned view only"),
        ("4  Member links", "The parent or spouse links their own accounts to complete the picture"),
        ("5  Bigger picture", "New gaps appear across the wider family, and the loop restarts")]
import math
cx, cy, rx, ry = I(3.95), I(4.15), I(2.3), I(1.95)
for i, (h, b) in enumerate(loop):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x = int(cx + rx * math.cos(ang) - I(1.1)); y = int(cy + ry * math.sin(ang) - I(0.55))
    card(s, x, y, I(2.2), I(1.1), fill=NAVY if i != 2 else GOLD, line=None)
    text(s, x + I(0.12), y + I(0.05), I(1.96), I(1.0), [[(h, {"bold": True, "size": 12.5, "color": "FFFFFF"})], [(b, {"size": 9.8, "color": "E8EBF7"})]], margin=0, spacing=1.0, anchor=MSO_ANCHOR.MIDDLE)
box(s, cx - I(0.85), cy - I(0.55), I(1.7), I(1.1), fill="FBF3E2", shape=MSO_SHAPE.OVAL)
text(s, cx - I(0.85), cy - I(0.55), I(1.7), I(1.1), [[("↻ Family", {"bold": True, "size": 13, "color": NAVY})], [("loop  k = 0.30", {"size": 11, "color": GOLD, "bold": True})]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0)
x0 = I(7.55); w0 = W - x0 - I(0.55)
kp = [("Viral factor k", f"{FN['k']}", "0.6 invites per linked user × 50% of invitees link"),
      ("Users added", f"{FN['viral']:,}", f"{FN['seed_total']:,} seeds × 1 / (1 − {FN['k']}) = {FN['total']:,}"),
      ("Cost", f"₹{FN['ref_cost_l']:.0f} L", "₹50 Ascent credit per invitee who links"),
      ("Guardrails", "SEBI-safe", "No return claims or performance in invites. The invitee sees only what is shared")]
yy = I(1.6)
for h, v, b in kp:
    card(s, x0, yy, w0, I(1.22), fill=TINT, line=None)
    text(s, x0 + I(0.22), yy, I(2.0), I(1.22), [[(h, {"bold": True, "size": 12, "color": NAVY})], [(v, {"bold": True, "size": 20, "color": GOLD})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.0)
    text(s, x0 + I(2.25), yy, w0 - I(2.45), I(1.22), b, size=11.5, color=INK, anchor=MSO_ANCHOR.MIDDLE, margin=0)
    yy += I(1.33)
foot(s, 7)

# 8 FUNNEL MATH
s = blank(prs); title(s, "8 · Funnel Math", f"≈{FN['downloads_needed']/1e5:.1f} lakh downloads become 1,00,000 high-intent users")
rows = [["Channel", "Downloads", "→ Sign-up", "→ ≥1 account linked", "High-intent users"]]
for r in FN["rows"]:
    rows.append([r["channel"], f"{r['downloads']:,}", f"{r['s1']*100:.0f}%", f"{r['s2']*100:.0f}%", f"{r['high_intent']:,}"])
rows.append(["Family-invite loop", f"{round(FN['viral']/0.6):,}", "80%", "75%", f"{FN['viral']:,}"])
rows.append(["Total", f"{FN['downloads_needed']:,}", "", "", f"{FN['total']:,}"])
table(s, I(0.55), I(1.6), I(8.4), rows, [I(3.3), I(1.3), I(1.1), I(1.5), I(1.2)], hl=[6], size=11.5)
x0 = I(9.2); w0 = W - x0 - I(0.55)
card(s, x0, I(1.6), w0, I(5.3), fill=NAVY, line=None)
text(s, x0 + I(0.25), I(1.75), w0 - I(0.45), I(5.1),
     [[("Why these rates are defensible", {"bold": True, "color": GOLD, "size": 13.5})],
      [("• CA-referred users arrive with an adviser's endorsement and a reason to link (their tax file), so 85% → 65% is the highest", {"color": "FFFFFF", "size": 11})],
      [("• Ads convert worst (65% → 40%) because a cold user meets the trust wall", {"color": "FFFFFF", "size": 11})],
      [("• Invited family members already see a gap that concerns them, so linking is high (75%)", {"color": "FFFFFF", "size": 11})],
      [("• Every rate is a hypothesis tested in the first 90 days (next slide) before money scales", {"color": "FFFFFF", "size": 11})]],
     margin=0, spacing=1.1, para_space=6)
card(s, I(0.55), I(5.3), I(8.4), I(1.6), fill=TINT, line=None)
text(s, I(0.8), I(5.4), I(8.0), I(1.45), [[("North-star metric: ", {"bold": True, "color": NAVY}), ("weekly high-intent users (≥1 linked account).", {})],
     [("Supporting: ", {"bold": True, "color": NAVY}), ("download→link conversion, time to first link, invites per linked user, invitee link rate, 30-day retention.", {})],
     [("Monthly run-rate needed: ", {"bold": True, "color": NAVY}), ("≈8,300 high-intent users, front-loaded into Jan–Mar tax season.", {})]], size=11.5, color=INK, margin=0, spacing=1.1, para_space=4)
foot(s, 8)

# 9 FIRST 90 DAYS
s = blank(prs); title(s, "9 · First 90 Days", "Three experiments, each with a clear scale or stop line")
ex = [("Days 1–30", "CA pilot: 50 CAs in Bengaluru, Pune and Hyderabad", "Readiness Check co-branded for CA clients; Ascent seats as the reward",
       "Scale if ≥15 linked families per CA and ≥60% link rate", "Stop if under 5 per CA. Move budget to corporate sessions"),
      ("Days 15–60", "Readiness-Check-first onboarding (A/B)", "Half of new sign-ups see the CAS-based check before the AA consent screen",
       "Scale if download→link improves ≥8 pts", "Stop if it hurts 7-day retention"),
      ("Days 30–90", "In-insight family invite", "'Invite Papa to fix this nominee' inside the insight card, not in Profile",
       "Scale if k ≥ 0.25 within 30 days of first link", "Stop if invite → link is under 30%; redesign the invitee view")]
cw = (W - I(1.1) - I(0.3)) / 3
for i, (when, h, what, go, stop) in enumerate(ex):
    x = I(0.55) + i * (cw + I(0.15))
    card(s, x, I(1.6), cw, I(5.3), fill=TINT, line=None)
    text(s, x + I(0.25), I(1.75), cw - I(0.4), I(0.3), when.upper(), size=11, bold=True, color=GOLD, margin=0)
    text(s, x + I(0.25), I(2.1), cw - I(0.4), I(0.8), h, size=15, bold=True, color=NAVY, margin=0, spacing=1.0)
    text(s, x + I(0.25), I(2.95), cw - I(0.4), I(1.1), what, size=11.5, color=INK, margin=0, spacing=1.08)
    card(s, x + I(0.2), I(4.25), cw - I(0.4), I(1.15), fill="E3F1EF", line=None)
    text(s, x + I(0.35), I(4.25), cw - I(0.7), I(1.15), [[("SCALE  ", {"bold": True, "color": TEAL, "size": 11})], [(go, {"size": 11, "color": INK})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
    card(s, x + I(0.2), I(5.55), cw - I(0.4), I(1.15), fill="FBE7E2", line=None)
    text(s, x + I(0.35), I(5.55), cw - I(0.7), I(1.15), [[("STOP  ", {"bold": True, "color": "B5432F", "size": 11})], [(stop, {"size": 11, "color": INK})]], anchor=MSO_ANCHOR.MIDDLE, margin=0, spacing=1.05)
foot(s, 9)

# 10 COMPLIANCE & RISKS
s = blank(prs); title(s, "10 · Compliance, Risks & What We Need", "Every channel stays inside SEBI's rules for investment advisers")
cards_row(s, [("FaShieldHalved", "SEBI-safe messaging", "No promised returns or performance claims. Content is educational (nominees, insurance gaps, tax rules). RIA number and risk disclaimer on every asset. CA partners share reports, not advice."),
              ("FaLink", "Data trust", "The Readiness Check works from a CAS the user uploads. AA consent is per institution and revocable. Invitees see only what's shared. No PII in referral links."),
              ("FaTriangleExclamation", "Key risks", "CAs see us as a competitor (mitigation: we refer advisory back, CAs keep tax work). Seasonal spike strains import support. Low k-factor if parents are not app-savvy (mitigation: WhatsApp-first invite view).", GOLD),
              ("FaUserTie", "What we need", "2 growth hires (partnerships, lifecycle), ₹7 L/month cash, Ascent seats as partner currency, and a CAS-only Readiness Check (≈4–6 weeks of engineering).")],
          I(1.6), I(5.3), body_size=11.5)
foot(s, 10)

out = os.path.join(HERE, "AshishBommera_Management.pptx"); prs.save(out); print(out)
