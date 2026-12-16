import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt, Emu
ICON = os.path.join(HERE, "..", "tools", "icons")
BRN, GOLD, INK, MUTED, TINT, LINE, CREAM = "4A2311", "E8A33D", "1F1A17", "6B625B", "F6F1EA", "E4DACD", "FFF8EE"
prs = new_deck()
def ic(s, x, y, d, n, c=BRN):
    box(s, x, y, d, d, fill=c, shape=MSO_SHAPE.OVAL); p = d * 0.25
    s.shapes.add_picture(os.path.join(ICON, f"{n}_FFFFFF.png"), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))
def card(s, x, y, w, h, fill="FFFFFF", line=LINE): return box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
def title(s, k, t):
    text(s, I(0.5), I(0.3), I(12.3), I(0.3), k.upper(), size=11, bold=True, color=GOLD, margin=0)
    text(s, I(0.5), I(0.58), I(12.3), I(0.6), t, size=24, bold=True, color=BRN, margin=0)
def foot(s, n, src="Public news reports (Apr 2023–Apr 2024); brand communications; team analysis. * = assumption / proposal target."):
    text(s, I(0.5), I(7.1), I(11.6), I(0.25), "Ashish Bommera · ICFAI Business School · The Marketing Reset  |  " + src, size=8.3, color=MUTED, margin=0)
    text(s, I(12.3), I(7.1), I(0.5), I(0.25), f"{n}", size=9, color=MUTED, align=PP_ALIGN.RIGHT, margin=0)
def tbl(s, x, y, w, rows, widths, size=11, hl=()):
    tb = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, I(0.38) * len(rows)).table
    for j, wv in enumerate(widths): tb.columns[j].width = wv
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = tb.cell(i, j); c.text = ""; p = c.text_frame.paragraphs[0]; ru = p.add_run(); ru.text = str(v)
            ru.font.name = FONT; ru.font.size = Pt(size); ru.font.bold = i == 0 or j == 0 or i in hl; ru.font.color.rgb = rgb("FFFFFF" if i == 0 else INK)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(BRN if i == 0 else ("FBE7C6" if i in hl else (TINT if i % 2 else "FFFFFF")))
            c.margin_left = c.margin_right = Emu(65000); c.margin_top = c.margin_bottom = Emu(35000)
def cards(s, y, h, items, cols=None, fill=TINT, hs=14, bs=11.5, icons=True):
    n = cols or len(items); cw = (W - I(1.0) - I(0.15) * (n - 1)) / n
    for i, it in enumerate(items):
        x = I(0.5) + (i % n) * (cw + I(0.15)); yy = y + (i // n) * (h + I(0.15))
        card(s, x, yy, cw, h, fill=fill, line=None)
        off = I(0.2)
        if icons and len(it) == 3:
            ic(s, x + I(0.2), yy + I(0.2), I(0.58), it[0], c=GOLD if i == 0 else BRN); off = I(0.95); it = it[1:]
        text(s, x + I(0.2), yy + off, cw - I(0.35), I(0.5), it[0], size=hs, bold=True, color=BRN, margin=0, spacing=1.0)
        text(s, x + I(0.2), yy + off + I(0.5), cw - I(0.35), h - off - I(0.55), it[1], size=bs, color=INK, margin=0, spacing=1.12)

# 1 COVER
s = blank(prs); box(s, 0, 0, W, H, fill=BRN)
box(s, I(0.6), I(1.2), I(0.12), I(2.4), fill=GOLD)
text(s, I(0.95), I(1.1), I(11.5), I(0.4), "THE MARKETING RESET · MARKHUB24 × ARKA JAIN UNIVERSITY", size=12, bold=True, color=GOLD, margin=0)
text(s, I(0.95), I(1.55), I(11.5), I(1.5), "Bournvita: from 'Tayyari Jeet Ki' to 'Trust Ki Tayyari'", size=40, bold=True, color="FFFFFF", spacing=0.95, margin=0)
text(s, I(0.95), I(3.05), I(11), I(0.8), "Rebuilding a 75-year-old family brand for the label-reading millennial parent", size=18, color="F3DFC1", margin=0)
text(s, I(0.95), I(6.2), I(11), I(0.4), "Ashish Bommera  ·  MBA (Marketing), ICFAI Business School, Hyderabad", size=13, color="F3DFC1", margin=0)

# 2 EXEC SUMMARY
s = blank(prs); title(s, "Executive summary", "The product didn't fail. The promise did. Parents stopped believing it")
cards(s, I(1.4), I(2.6), [
    ("FaTriangleExclamation", "The problem", "In April 2023, one influencer's viral video asked one question: 'How much sugar is in this?' A 'strength' brand was suddenly seen as a sugar drink. Regulators followed."),
    ("FaMagnifyingGlass", "The insight", "Today's parent (25–38) reads labels, trusts creators more than ads and wants to see proof. They don't want to drop Bournvita. They want permission to keep giving it."),
    ("FaShieldHeart", "The reset", "Reposition from 'makes kids win' to 'the most transparent nutrition drink in India': open label, a real lower-sugar range and creator-verified proof. The message is 'Ask us anything.'")], hs=15)
cards(s, I(4.15), I(2.75), [
    ("Strategy", "1. Fix the product story (reformulation in front, not in fine print)\n2. Build radical transparency (QR on every jar, open-lab creator visits)\n3. Win back the parent through doctors, dietitians and creator parents"),
    ("Hero campaign", "'Ask Bournvita': every question from the 2023 controversy is answered on pack, on reels and in a live 'Label Lab'. The critics are invited in, not fought."),
    ("What success looks like*", "Brand trust score back to pre-2023 level in 12 months · 40% positive share of voice (from a negative baseline) · repeat purchase held while sugar per serve falls")], icons=False, fill=CREAM, hs=15)
foot(s, 2)

# 3 BRAND BACKGROUND
s = blank(prs); title(s, "Brand background", "A 75-year-old 'strength' promise meets a label-reading generation")
tl = [("1948", "Launched in India (then Cadbury); 'malted health drink'"), ("2010s", "'Tayyari Jeet Ki': the drink of winners, exams and sport"),
      ("Apr 2023", "Influencer video on sugar content goes viral; legal notice; video taken down"), ("2023", "Child-rights body (NCPCR) seeks review of claims and labelling"),
      ("Late 2023", "Mondelez announces ~14.4% cut in added sugar"), ("Apr 2024", "Government advises e-commerce sites to drop drinks like Bournvita from the 'health drink' category")]
y0 = I(1.55); box(s, I(1.75), y0, I(0.05), I(5.2), fill=LINE)
for i, (d, t) in enumerate(tl):
    y = y0 + i * I(0.87)
    box(s, I(1.62), y + I(0.1), I(0.3), I(0.3), fill=GOLD if i >= 2 else BRN, shape=MSO_SHAPE.OVAL)
    text(s, I(0.5), y + I(0.05), I(1.05), I(0.4), d, size=12, bold=True, color=BRN, align=PP_ALIGN.RIGHT, margin=0)
    text(s, I(2.15), y + I(0.03), I(5.2), I(0.75), t, size=12, color=INK, margin=0, spacing=1.05)
card(s, I(7.7), I(1.45), I(5.13), I(5.45), fill=BRN, line=None)
text(s, I(7.95), I(1.6), I(4.7), I(5.2), [[("What Bournvita still owns", {"bold": True, "color": GOLD, "size": 14})],
    [("• Near-universal awareness and a strong childhood memory for today's parents", {"color": "FFFFFF"})],
    [("• Real nutrition credentials: vitamins D, B and minerals; a 'milk-additive' habit", {"color": "FFFFFF"})],
    [("• Distribution in every kirana and on every quick-commerce app", {"color": "FFFFFF"})],
    [("", {"size": 6})], [("What it has lost", {"bold": True, "color": GOLD, "size": 14})],
    [("• The right to say 'health' without being questioned", {"color": "FFFFFF"})],
    [("• The digital conversation, now led by creators, not the brand", {"color": "FFFFFF"})],
    [("• Its default place in the parent's mind as 'the good choice'", {"color": "FFFFFF"})]], size=12.5, margin=0, spacing=1.1, para_space=5)
foot(s, 3)

# 4 PROBLEM DIAGNOSIS
s = blank(prs); title(s, "Problem diagnosis", "Three gaps turned one viral video into a brand crisis")
cards(s, I(1.4), I(2.6), [
    ("FaFlask", "1 · Promise–product gap", "The brand said 'strength' and 'health drink'. Parents found sugar near the top of the ingredient list. The ads over-promised and the label couldn't back them up."),
    ("FaMobileScreen", "2 · Conversation gap", "The brand answered with legal notices and press statements, while the critic spoke in reels. Shutting down a creator looked defensive and amplified the 'hiding something' story."),
    ("FaPeopleGroup", "3 · Generation gap", "The 1990s parent trusted TV and the doctor's word. Today's parent trusts other parents, creators and the label. Bournvita's playbook was built for the old parent.")], hs=14.5)
card(s, I(0.5), I(4.15), W - I(1.0), I(1.15), fill=CREAM, line=None)
text(s, I(0.75), I(4.2), W - I(1.5), I(1.05), [[("Root cause: ", {"bold": True, "color": BRN}), ("a trust problem, not a taste or distribution problem. Reformulating quietly (sugar cut ~14.4%) didn't fix perception, because nobody was told in a way they believed. The fix must be visible proof, not new claims.", {})]],
     size=13, color=INK, margin=0, anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)
rows = [["Symptom", "Evidence (public)", "So what"], ["Viral criticism", "Influencer video (Apr 2023), millions of views before takedown", "The narrative is set by others"],
        ["Regulatory pressure", "NCPCR review (2023); e-commerce 'health drink' advisory (Apr 2024)", "The 'health' halo is formally weakened"]]
tbl(s, I(0.5), I(5.45), W - I(1.0), rows, [I(2.4), I(6.0), I(3.93)], size=11)
foot(s, 4)

# 5 CONSUMER INSIGHT + PERSONA
s = blank(prs); title(s, "Consumer insights", "Parents aren't leaving. They're looking for a reason to stay")
cards(s, I(1.4), I(2.3), [
    ("FaChildReaching", "'My child won't drink plain milk'", "Mixing a powder into milk is a daily ritual. The real need, getting milk into the child, hasn't gone away."),
    ("FaMagnifyingGlass", "'I check the label now'", "Label-reading has gone mainstream with creator-led food audits. Parents compare sugar per serve across brands."),
    ("FaHandshake", "'Show me, don't tell me'", "Proof from a paediatrician, dietitian or real parent beats any brand claim. Transparency itself builds trust.")], hs=14)
card(s, I(0.5), I(3.85), I(6.2), I(3.05), fill=BRN, line=None)
text(s, I(0.75), I(3.95), I(5.8), I(2.9), [[("Core persona: 'Label-reading Leena', 33", {"bold": True, "color": GOLD, "size": 15})],
    [("Working mother in a metro or Tier-1 city, one child aged 6–10. Grew up on Bournvita.", {"color": "FFFFFF"})],
    [("Watches: parenting and nutrition creators on Instagram and YouTube", {"color": "FFFFFF"})],
    [("Fear: 'Am I giving my child sugar in the name of health?'", {"color": "FFFFFF"})],
    [("Wants: a drink she can defend in the parents' WhatsApp group", {"color": "FFFFFF"})]], size=12.5, margin=0, spacing=1.1, para_space=5)
card(s, I(6.85), I(3.85), W - I(7.35), I(3.05), fill=CREAM, line=None)
text(s, I(7.1), I(3.95), W - I(7.8), I(2.9), [[("The insight we build on", {"bold": True, "color": BRN, "size": 15})],
    [("“I loved Bournvita as a kid. I want to give it to my child. Just let me feel good about it.”", {"italic": True, "size": 15})],
    [("", {"size": 5})], [("Opportunity: turn nostalgia + proof into permission. The brand must be the first to show what's inside, not the last.", {})]],
    size=12.5, color=INK, margin=0, spacing=1.1, para_space=5)
foot(s, 5, src="Insights synthesised from public social conversation and category behaviour; persona is illustrative. * = assumption.")

# 6 COMPETITION
s = blank(prs); title(s, "Market & competitive landscape", "New-age brands are winning the 'clean label' story Bournvita used to own")
rows = [["Player", "Positioning", "Strength", "Weakness vs. parent need"],
        ["Bournvita (Mondelez)", "Strength / 'Tayyari Jeet Ki'", "Nostalgia, reach, price", "Sugar perception, defensive image"],
        ["Horlicks (HUL)", "Growth / 'taller, stronger'", "Science claims, variants", "Faces the same 'health drink' scrutiny"],
        ["Boost, Complan", "Energy / growth", "Sports, height associations", "Same category baggage"],
        ["D2C 'clean label' brands", "No refined sugar, transparent", "Creator-led trust, Gen-Z tone", "Premium price, low reach"],
        ["Plain milk + homemade mixes", "'Natural', zero brand", "Feels safest", "Kids refuse; time-consuming"]]
tbl(s, I(0.5), I(1.4), W - I(1.0), rows, [I(2.7), I(3.0), I(3.0), I(3.63)], size=11.5, hl=(1,))
card(s, I(0.5), I(3.95), I(6.1), I(2.95), fill=TINT, line=None)
text(s, I(0.75), I(4.05), I(5.7), I(2.8), [[("White space", {"bold": True, "color": BRN, "size": 15})],
    [("No mass brand owns 'transparent + affordable + kid-approved taste'. D2C brands own transparency but not price or reach. Heritage brands own reach but not trust.", {})],
    [("Bournvita is the only brand with the reach and the nostalgia to claim it at scale.", {"bold": True})]], size=12.5, color=INK, margin=0, spacing=1.12, para_space=6)
card(s, I(6.75), I(3.95), W - I(7.25), I(2.95), fill=BRN, line=None)
text(s, I(7.0), I(4.05), W - I(7.7), I(2.8), [[("Market tailwinds", {"bold": True, "color": GOLD, "size": 15})],
    [("• Label literacy and 'food audit' creators are mainstream", {"color": "FFFFFF"})],
    [("• Quick-commerce makes trial of new variants easy", {"color": "FFFFFF"})],
    [("• FSSAI focus on front-of-pack labelling raises the bar for everyone. The first mover gains trust", {"color": "FFFFFF"})]], size=12.5, margin=0, spacing=1.1, para_space=6)
foot(s, 6)

# 7 REPOSITIONING
s = blank(prs); title(s, "The reset: repositioning", "From 'makes your child a winner' to 'nothing to hide from your child'")
tbl(s, I(0.5), I(1.4), I(7.0), [["", "Before (old Bournvita)", "After (reset)"], ["Promise", "Strength, winning", "Honest nutrition your child will drink"],
    ["Proof", "Ad claims", "Open label, lab visits, expert voices"], ["Tone", "Aspirational, parent-to-child pressure", "Warm, open, a little self-aware"],
    ["Hero product", "Classic jar", "'Bournvita Less Sugar' + classic, side by side"], ["Response to critics", "Legal notice", "'Come to the lab'"]],
    [I(1.6), I(2.6), I(2.8)], size=11.5)
card(s, I(7.7), I(1.4), W - I(8.2), I(5.5), fill=BRN, line=None)
text(s, I(7.95), I(1.55), W - I(8.65), I(5.3), [[("Positioning statement", {"bold": True, "color": GOLD, "size": 15})],
    [("For millennial parents who read labels, Bournvita is the childhood drink that shows you exactly what's inside, so the glass of milk you give your child is one you can stand behind.", {"color": "FFFFFF", "size": 14})],
    [("", {"size": 8})], [("New brand line", {"bold": True, "color": GOLD, "size": 15})],
    [("“Poochho. Hum Bataayenge.”", {"color": "FFFFFF", "size": 22, "bold": True})], [("(Ask. We'll tell you.)", {"color": "F3DFC1", "size": 12})],
    [("", {"size": 8})], [("Brand pillars: Transparency · Nostalgia · Real nutrition", {"color": "FFFFFF", "size": 12.5})]], margin=0, spacing=1.1, para_space=4)
foot(s, 7)

# 8 CAMPAIGN
s = blank(prs); title(s, "Hero campaign: 'Ask Bournvita'", "Invite the critics in. Answer every question in public")
cards(s, I(1.4), I(2.6), [
    ("FaFlask", "The Label Lab", "An open-house lab visit for 50 food and parenting creators, including the sceptics. They film the process uncut. The brand answers every question from 2023 on camera."),
    ("FaCartShopping", "The Honest Jar", "A front-of-pack 'sugar per glass' badge in plain numbers, plus a QR code linking to batch lab reports. Both jars sit side by side on shelf and quick-commerce."),
    ("FaBullhorn", "Ask Me Anything", "Weekly Instagram and YouTube Lives with paediatricians and dietitians. Parents' toughest comments become the next reel's script.")], hs=14.5)
cards(s, I(4.15), I(2.75), [
    ("FaChildReaching", "Nostalgia film", "'Tumhari Maa Ne Bhi Poochha Tha': a 60-second film where a mother, once a Bournvita kid, reads the new label with her daughter. Emotional, not defensive."),
    ("FaPeopleGroup", "Parent ambassadors", "A 1,000-strong 'Parent Panel' of micro-creators (10k–100k followers) in 20 cities. They review the product honestly, including negatives."),
    ("FaLeaf", "School & doctor outreach", "Nutrition-education kits for schools (no selling to kids) and paediatrician detailing on the lower-sugar variant.")], hs=14.5)
foot(s, 8)

# 9 ROADMAP
s = blank(prs); title(s, "Implementation roadmap", "Proof first, noise second: a 12-month, three-phase reset")
ph = [("0–3 months", "Fix & prove", "• Launch Honest Jar labels + QR lab reports\n• Lead with Bournvita Less Sugar on quick-commerce\n• First Label Lab with 50 creators, including critics\n• Social listening baseline"),
      ("3–6 months", "Amplify", "• Nostalgia film on YouTube and CTV\n• Parent Panel of 1,000 micro-creators goes live\n• Weekly 'Ask Me Anything' Lives with doctors\n• Paediatrician detailing in top 20 cities"),
      ("6–12 months", "Make it the habit again", "• School nutrition kits; mother-community partnerships\n• Bundles with milk brands on quick-commerce\n• Annual 'Transparency Report'\n• Expand to Tier-2 in regional languages")]
cw = (W - I(1.0) - I(0.3)) / 3
for i, (t, h, b) in enumerate(ph):
    x = I(0.5) + i * (cw + I(0.15)); card(s, x, I(1.4), cw, I(4.0), fill=TINT, line=None)
    box(s, x, I(1.4), cw, I(0.12), fill=GOLD if i == 0 else BRN)
    text(s, x + I(0.22), I(1.65), cw - I(0.4), I(0.35), t.upper(), size=11, bold=True, color=GOLD, margin=0)
    text(s, x + I(0.22), I(1.98), cw - I(0.4), I(0.5), h, size=18, bold=True, color=BRN, margin=0)
    text(s, x + I(0.22), I(2.6), cw - I(0.4), I(2.75), b, size=12, color=INK, margin=0, spacing=1.2)
card(s, I(0.5), I(5.55), W - I(1.0), I(1.35), fill=BRN, line=None)
text(s, I(0.75), I(5.6), W - I(1.5), I(1.25), [[("Budget logic*: ", {"bold": True, "color": GOLD}), ("shift ~30% of mass TV spend to creators, the lab programme and doctor outreach. Earned and creator media carry trust more cheaply than paid reach, and the brand already has awareness. What it lacks is credibility.", {"color": "FFFFFF"})]],
     size=13, margin=0, anchor=MSO_ANCHOR.MIDDLE, spacing=1.1)
foot(s, 9)

# 10 KPIs & RISKS
s = blank(prs); title(s, "KPIs, risks & why this will work", "Measure trust, not just reach")
tbl(s, I(0.5), I(1.4), I(7.2), [["KPI*", "Baseline", "12-month target"], ["Positive share of voice (social listening)", "Negative-skewed", "≥ 40% positive"],
    ["Brand trust score among parents (tracker)", "Post-2023 low", "Back to pre-2023 level"], ["Less Sugar variant share of brand sales", "New", "25%"],
    ["Creator content mentioning 'transparent'", "—", "5,000+ pieces"], ["Repeat purchase rate (quick-commerce)", "Current", "Held or improved"]],
    [I(3.6), I(1.6), I(2.0)], size=11.5)
card(s, I(0.5), I(4.0), I(7.2), I(2.9), fill=TINT, line=None)
text(s, I(0.75), I(4.1), I(6.8), I(2.75), [[("Risks → mitigation", {"bold": True, "color": BRN, "size": 14})],
    [("Sceptic creators turn the lab visit negative → ", {"bold": True}), ("that's the point: uncut honesty is what earns trust; prepare answers, not scripts", {})],
    [("'Less sugar' still seen as sugary → ", {"bold": True}), ("show grams per glass vs. common alternatives; never claim 'healthy'", {})],
    [("Regulatory change → ", {"bold": True}), ("move to the new labelling standards ahead of the deadline", {})]], size=12, color=INK, margin=0, spacing=1.1, para_space=6)
card(s, I(7.9), I(1.4), W - I(8.4), I(5.5), fill=BRN, line=None)
text(s, I(8.15), I(1.55), W - I(8.85), I(5.3), [[("Why it will work", {"bold": True, "color": GOLD, "size": 16})],
    [("It reverses the cause, not the symptom: the crisis came from hiding, so the cure is showing.", {"color": "FFFFFF"})],
    [("It uses the same channel that hurt the brand, creators, to rebuild it.", {"color": "FFFFFF"})],
    [("It keeps what Bournvita uniquely owns: 75 years of childhood memory.", {"color": "FFFFFF"})],
    [("", {"size": 8})], [("“Poochho. Hum Bataayenge.”", {"color": GOLD, "size": 20, "bold": True})]], size=13, margin=0, spacing=1.12, para_space=8)
foot(s, 10)
out = os.path.join(HERE, "AshishBommera_MarketingReset_Bournvita.pptx"); prs.save(out); print(out)
