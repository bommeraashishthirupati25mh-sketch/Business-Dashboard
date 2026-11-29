import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from slidekit import *
from pptx.util import Inches as I, Pt
ICON = os.path.join(HERE, "..", "tools", "icons")
def ic(name, color): return os.path.join(ICON, f"{name}_{color}.png")

NAVY, YEL, INK, MUTED, BG, CARD, LINE = "0B1F3A", "FFC20E", "16202E", "5E6B7D", "F2F4F8", "FFFFFF", "DCE1E8"
prs = new_deck(); s = blank(prs)
box(s, 0, 0, W, H, fill=BG)

def icon_circle(x, y, d, name, circle=YEL, color=NAVY, pad=0.24):
    box(s, x, y, d, d, fill=circle, shape=MSO_SHAPE.OVAL)
    p = d * pad
    s.shapes.add_picture(ic(name, color), int(x + p), int(y + p), int(d - 2 * p), int(d - 2 * p))

# ================= LEFT PANEL (dark) =================
LW = I(4.35)
box(s, 0, 0, LW, H, fill=NAVY)
text(s, I(0.5), I(0.45), I(3.6), I(0.3), "TVS EUROGRIP · TORQ 4.0 · CASE 4", size=11, bold=True, color=YEL)
text(s, I(0.5), I(0.8), I(3.6), I(0.9), "Pit Crew", size=44, bold=True, color="FFFFFF")
text(s, I(0.5), I(1.65), I(3.5), I(0.9), "Turning India's tyre mechanics into Eurogrip's most loyal advocates",
     size=15, color="C8D3E3", spacing=1.1)

# the gap funnel
text(s, I(0.5), I(2.75), I(3.6), I(0.3), "THE GAP WE CLOSE", size=10.5, bold=True, color=YEL)
fun = [("Aware of Eurogrip", 3.35, "33507A", "FFFFFF"), ("Stock Eurogrip", 2.75, "33507A", "FFFFFF"),
       ("Recommend Eurogrip", 2.25, YEL, NAVY)]
fy = I(3.1)
for lbl, wv, fc, tc in fun:
    box(s, I(0.5), fy, I(wv), I(0.42), fill=fc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    text(s, I(0.62), fy, I(wv) - I(0.1), I(0.42), lbl, size=12, bold=True, color=tc, anchor=MSO_ANCHOR.MIDDLE)
    fy += I(0.5)
text(s, I(0.5), I(4.62), I(3.5), I(0.6), "Mechanics know the brand. Stocking and recommendation lag behind (Eurogrip brand-track).",
     size=11, color="9FB0C8", spacing=1.08)

# big stats
for i, (num, lab) in enumerate([("₹10 cr", "Year-1 cost, within the 1.5–2% budget"), ("1.5 lakh", "mechanics enrolled by Year 3")]):
    y = I(5.45) + i * I(0.95)
    text(s, I(0.5), y, I(1.9), I(0.6), num, size=30, bold=True, color=YEL, anchor=MSO_ANCHOR.MIDDLE)
    text(s, I(2.35), y + I(0.05), I(1.85), I(0.55), lab, size=11, color="C8D3E3", anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)

# ================= RIGHT AREA =================
RX = I(4.75); RW = W - RX - I(0.45)
# insights row
text(s, RX, I(0.38), RW, I(0.35), "Built on three brand-track insights", size=13, bold=True, color=NAVY, margin=0)
ins = [("FaToolbox", "Tools beat cash", "Now ranked above cash incentives"),
       ("FaCrown", "Status is rising", "Boards and uniforms gaining fast"),
       ("FaHandshake", "Advocacy ≠ stock", "Non-stockists already recommend us")]
cw = (RW - I(0.3)) / 3
for i, (n, t, b) in enumerate(ins):
    x = RX + i * (cw + I(0.15))
    box(s, x, I(0.82), cw, I(0.95), fill=CARD, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    icon_circle(x + I(0.15), I(0.98), I(0.62), n, circle=NAVY, color="FFFFFF")
    text(s, x + I(0.88), I(0.9), cw - I(0.98), I(0.8),
         [[(t, {"bold": True, "size": 12.5, "color": NAVY})], [(b, {"size": 10.5, "color": MUTED})]], spacing=1.02,
         anchor=MSO_ANCHOR.MIDDLE)

# programme flow
text(s, RX, I(2.0), RW, I(0.35), "How Pit Crew works: one loop, four steps", size=13, bold=True, color=NAVY, margin=0)
steps = [("FaWhatsapp", "JOIN", "2-minute WhatsApp sign-up via the dealer. Free tool kit and shop board."),
         ("FaQrcode", "EARN", "Scan the QR on every tyre fitted. Non-stockists earn via the rider's warranty code."),
         ("FaScrewdriverWrench", "REDEEM", "Credits buy tools only (bead breaker, inflator, compressor), never cash."),
         ("FaCrown", "RISE", "Bronze → Gold tiers. Gold shops go on our 'Find a Pit Crew' map.")]
gap = I(0.32); sw = (RW - 3 * gap) / 4; sy = I(2.38); sh = I(2.32)
for i, (n, t, b) in enumerate(steps):
    x = RX + i * (sw + gap)
    box(s, x, sy, sw, sh, fill=CARD, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    icon_circle(x + I(0.18), sy + I(0.18), I(0.62), n)
    text(s, x + I(0.9), sy + I(0.18), sw - I(1.0), I(0.62), f"0{i+1}", size=20, bold=True, color=LINE, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    text(s, x + I(0.18), sy + I(0.88), sw - I(0.3), I(0.35), t, size=15, bold=True, color=NAVY, margin=0)
    text(s, x + I(0.18), sy + I(1.25), sw - I(0.3), sh - I(1.3), b, size=11, color=INK, spacing=1.08, margin=0)
    if i < 3:
        s.shapes.add_picture(ic("FaArrowRight", "FFC20E"), int(x + sw + I(0.05)), int(sy + sh / 2 - I(0.11)), int(I(0.22)), int(I(0.22)))

# bottom: budget | proof | rollout
by = I(4.9); bh = I(1.98)
bw1 = I(3.05); bw2 = I(2.55); bw3 = RW - bw1 - bw2 - I(0.3)
# budget
box(s, RX, by, bw1, bh, fill=CARD, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, RX + I(0.18), by + I(0.12), bw1 - I(0.3), I(0.3), "Where the ₹10 cr goes", size=12.5, bold=True, color=NAVY)
bud = [("Starter kits (40k × ₹1,200)", 4.8, NAVY), ("Tool credits, paid per tyre", 2.5, YEL),
       ("Dealer-led fitter meets", 1.2, "5B7BA6"), ("WhatsApp bot, QR & data", 1.0, "9DB2CF"), ("Certification & events", 0.5, "C9D3E1")]
bx = RX + I(0.18); barw = bw1 - I(0.36); yy = by + I(0.5)
acc = 0
for lbl, v, c in bud:
    seg = box(s, bx + int(barw * acc / 10), yy, int(barw * v / 10), I(0.2), fill=c); acc += v
yy += I(0.32)
for lbl, v, c in bud:
    box(s, bx, yy + I(0.06), I(0.13), I(0.13), fill=c)
    text(s, bx + I(0.2), yy, I(2.1), I(0.25), lbl, size=10.5, color=INK, margin=0)
    text(s, bx + barw - I(0.6), yy, I(0.6), I(0.25), f"₹{v:.1f} cr", size=10.5, bold=True, color=NAVY, align=PP_ALIGN.RIGHT, margin=0)
    yy += I(0.215)
# proof / KPIs
x2 = RX + bw1 + I(0.15)
box(s, x2, by, bw2, bh, fill=CARD, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, x2 + I(0.18), by + I(0.12), bw2 - I(0.3), I(0.3), "How we'll know it works", size=12.5, bold=True, color=NAVY)
kp = ["Active scanners per month", "Non-stockist → stockist", "Cost per extra tyre sold", "Mechanics recommending"]
yy = by + I(0.52)
for k in kp:
    box(s, x2 + I(0.2), yy + I(0.08), I(0.1), I(0.1), fill=YEL, shape=MSO_SHAPE.OVAL)
    text(s, x2 + I(0.4), yy, bw2 - I(0.55), I(0.33), k, size=11, color=INK, margin=0)
    yy += I(0.36)
# rollout
x3 = x2 + bw2 + I(0.15)
box(s, x3, by, bw3, bh, fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, x3 + I(0.2), by + I(0.12), bw3 - I(0.3), I(0.3), "Rollout", size=12.5, bold=True, color=YEL)
ro = [("Pilot · H1", "3 states · 5k mechanics"), ("Scale · H2", "40k · top 200 towns"), ("National · Y3", "1.5 lakh (Castrol-scale)")]
yy = by + I(0.52)
for t, b in ro:
    box(s, x3 + I(0.22), yy + I(0.07), I(0.14), I(0.14), fill=YEL, shape=MSO_SHAPE.OVAL)
    text(s, x3 + I(0.46), yy, bw3 - I(0.6), I(0.45), [[(t + "  ", {"bold": True, "color": "FFFFFF", "size": 11})], [(b, {"color": "C8D3E3", "size": 10.5})]],
         spacing=1.0, margin=0)
    yy += I(0.47)

text(s, RX, I(7.0), RW, I(0.4),
     "Basis: TVS Srichakra FY26 operating revenue ≈ ₹3,390 cr (sum of quarterly results). Domestic 2W replacement assumed ~40%, "
     "so 1.5–2% = ₹20–27 cr. Universe: ~1.15 lakh motorcycle repair shops (Ken Research) up to ~5 lakh mechanics (industry estimates). "
     "Castrol India Fast Scan: 1.5 lakh mechanics and retailers (Castrol, 2019).", size=8, color=MUTED, spacing=1.0, margin=0)

out = os.path.join(HERE, "Eurogrip_PitCrew_ExecSummary.pptx"); prs.save(out); print(out)
