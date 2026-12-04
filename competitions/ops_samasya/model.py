"""KashmirStorz (Ops Samasya 2026, IIM Udaipur): all calculations behind the deck. Writes results.json."""
import json, numpy as np
from scipy.stats import norm
from scipy.optimize import milp, LinearConstraint, Bounds

R = {}
# ---------------- 1. Demand forecast (plain SE) ----------------
hist = np.array([[446, 321, 827, 483], [445, 359, 902, 482], [520, 399, 955, 558], [552, 417, 1046, 570]], float)
annual = hist.sum(1)                                         # 2077 2188 2432 2585
x = np.arange(1, 5); b, a = np.polyfit(x, annual, 1)         # linear trend on annual totals
fy27 = a + b * 5; fy28 = a + b * 6
si = (hist / annual[:, None]).mean(0)                         # average seasonal share
fc27 = fy27 * si; fc28_q1 = fy28 * si[0]
cagr = (annual[-1] / annual[0]) ** (1 / 3) - 1
R["forecast"] = dict(annual_hist=annual.tolist(), trend_slope=round(b, 1), fy27=round(fy27), fy28=round(fy28), cagr=round(cagr * 100, 2),
                     seasonal_share=[round(s * 100, 1) for s in si], fy27_q=[round(v) for v in fc27], fy28_q1=round(fc28_q1))

# ---------------- 2. Fibre purchase (newsvendor) ----------------
se_cover = fc27[1] + fc27[2] + fc27[3] + fc28_q1            # Jul-26 .. Jun-27
mu = se_cover * 0.25; sd = 0.12 * mu
cu = 26000 - 17000                                            # premium per kg short
co = 17000 * (0.11 + 0.04)                                    # carrying a kg for a year
cr = cu / (cu + co); z = norm.ppf(cr)
target = mu + z * sd; buy = target - 60
R["fibre"] = dict(se_cover=round(se_cover), mean_kg=round(mu, 1), sd_kg=round(sd, 1), cu=cu, co=co, critical_ratio=round(cr, 3), z=round(z, 2),
                  target_kg=round(target), buy_kg=round(buy), safety_kg=round(z * sd), spend_lakh=round(buy * 17000 / 1e5, 1),
                  rule_of_thumb_kg=round(annual[-1] * 1.1 * 0.25 - 0), fill_prob=round(cr * 100, 1))

# ---------------- 3. Unit economics & price (Q1) ----------------
fibre_se = 0.25 * 17000
spin_hand = 0.25 * 31000; spin_mach = 0.25 * 2500
weave_se = 21600 / 18
finish_se = 9000 - (fibre_se + 0.3 * spin_hand + 0.7 * spin_mach + weave_se)   # implied by FG value ₹9,000/SE
cost_gi = fibre_se + spin_hand + weave_se + finish_se
cost_mc = fibre_se + spin_mach + weave_se + finish_se
target_margin = 0.30
price = lambda c: c / (1 - target_margin)
sozni_border = 11000 + 28 * 300; sozni_jaal = 11000 + 150 * 300
R["unit"] = dict(fibre=fibre_se, spin_hand=spin_hand, spin_mach=spin_mach, weave=weave_se, finish=round(finish_se),
                 cost_gi=round(cost_gi), cost_mc=round(cost_mc),
                 margin_gi_at_15k=round((15000 - cost_gi) / 15000 * 100, 1), margin_mc_at_15k=round((15000 - cost_mc) / 15000 * 100, 1),
                 price_gi_30=round(price(cost_gi), -2), price_mc_30=round(price(cost_mc), -2),
                 sozni_border_cost=sozni_border, sozni_jaal_cost=sozni_jaal,
                 sozni_border_margin=round((30000 - sozni_border) / 30000 * 100, 1), sozni_jaal_margin=round((95000 - sozni_jaal) / 95000 * 100, 1))
# spinning capacity check
yarn_hand_kg = 0.3 * fy27 * 0.25
R["spinning"] = dict(hand_yarn_kg=round(yarn_hand_kg, 1), spinners_traditional=round(yarn_hand_kg * 1000 / (4.0 * 200)),
                     spinners_pedal=round(yarn_hand_kg * 1000 / (6.25 * 200)))
R["spinning"]["wheel_capex_lakh"] = round(R["spinning"]["spinners_pedal"] * 7000 / 1e5, 1)

# ---------------- 4. Karkhana aggregate plan (Q3) — MILP ----------------
D = np.round(fc27).astype(int).tolist()
T = 4; W0, I0, Iend = 28, 140, 140
# vars per t: W H F R O S I  (R = regular production <= 18W)
n = 7 * T
idx = lambda v, t: 7 * t + "WHFROSI".index(v)
c = np.zeros(n)
for t in range(T):
    c[idx("W", t)] = 21600; c[idx("H", t)] = 9000; c[idx("F", t)] = 7000; c[idx("O", t)] = 1700; c[idx("S", t)] = 2100; c[idx("I", t)] = 300
A, lo, hi = [], [], []
def row(): return np.zeros(n)
for t in range(T):
    r = row(); r[idx("W", t)] = 1; r[idx("H", t)] = -1; r[idx("F", t)] = 1
    if t: r[idx("W", t - 1)] = -1; A.append(r); lo.append(0); hi.append(0)
    else: A.append(r); lo.append(W0); hi.append(W0)
    r = row(); r[idx("R", t)] = 1; r[idx("W", t)] = -18; A.append(r); lo.append(-np.inf); hi.append(0)
    r = row(); r[idx("O", t)] = 1; r[idx("W", t)] = -3; A.append(r); lo.append(-np.inf); hi.append(0)
    r = row(); r[idx("I", t)] = 1; r[idx("R", t)] = -1; r[idx("O", t)] = -1; r[idx("S", t)] = -1
    if t: r[idx("I", t - 1)] = -1; A.append(r); lo.append(-D[t]); hi.append(-D[t])
    else: A.append(r); lo.append(I0 - D[t]); hi.append(I0 - D[t])
r = row(); r[idx("I", T - 1)] = 1; A.append(r); lo.append(Iend); hi.append(np.inf)
ub = np.full(n, np.inf)
for t in range(T): ub[idx("S", t)] = 250
res = milp(c, constraints=LinearConstraint(np.array(A), lo, hi), integrality=np.ones(n), bounds=Bounds(0, ub))
sol = np.round(res.x).astype(int)
plan = [{v: int(sol[idx(v, t)]) for v in "WHFROSI"} | {"D": D[t]} for t in range(T)]
R["karkhana"] = dict(demand=D, plan=plan, cost=round(res.fun), cost_lakh=round(res.fun / 1e5, 2))
# comparison: level (no hire/fire, max OT then subcontract) and pure chase
def evaluate(Ws):
    I = I0; cost = 0; rows = []
    for t in range(T):
        W = Ws[t]; prev = W0 if t == 0 else Ws[t - 1]
        H = max(0, W - prev); F = max(0, prev - W)
        need = D[t] + (Iend if t == T - 1 else 0) - I
        Rg = min(18 * W, max(0, need)) if t == T - 1 else 18 * W
        if t < T - 1: Rg = min(18 * W, max(0, need + 0))
        rem = max(0, need - Rg); O = min(3 * W, rem); rem -= O; S = min(250, rem); rem -= S
        I = I + Rg + O + S - D[t]
        cost += 21600 * W + 9000 * H + 7000 * F + 1700 * O + 2100 * S + 300 * max(I, 0)
        rows.append(dict(W=W, R=Rg, O=O, S=S, I=I, lost=rem))
    return cost, rows
R["karkhana"]["status_quo_28_cost_lakh"] = round(evaluate([28] * 4)[0] / 1e5, 2)
R["karkhana"]["status_quo_rows"] = evaluate([28] * 4)[1]

# ---------------- 5. Sozni aggregate plan (Q4) ----------------
sales = [12, 12, 10, 8, 8, 20, 50, 65, 60, 50, 45, 20]
border_share = 280 / 360
days_per_shawl = border_share * 28 + (1 - border_share) * 150       # mix-weighted artisan-days
need_days = [s * days_per_shawl for s in sales]
start_stock = 40; end_stock = 40
total_days = (sum(sales) + end_stock - start_stock) * days_per_shawl
level_artisans = int(np.ceil(total_days / (22 * 12)))
# simulate level plan with that many artisans; check feasibility month by month
def sim(arts):
    inv = start_stock; rows = []; ok = True
    for m in range(12):
        made = arts[m] * 22 / days_per_shawl
        inv = inv + made - sales[m]
        if inv < -1e-6: ok = False
        rows.append(dict(art=arts[m], made=round(made, 1), inv=round(inv, 1)))
    return ok, rows
A_lvl = level_artisans
while not sim([A_lvl] * 12)[0]: A_lvl += 1
ok, rows = sim([A_lvl] * 12)
avg_cost = border_share * sozni_border + (1 - border_share) * sozni_jaal
hold = sum(max(r["inv"], 0) for r in rows) * avg_cost * 0.015
# chase-style: artisans follow demand with 1-month lead
chase = [int(np.ceil(sales[(m + 1) % 12] * days_per_shawl / 22)) for m in range(12)]
okc, rows_c = sim(chase)
R["sozni"] = dict(days_per_shawl=round(days_per_shawl, 1), total_artisan_days=round(total_days), level_artisans=A_lvl, level_rows=rows,
                  level_hold_cost_lakh=round(hold / 1e5, 2), peak_inv=round(max(r["inv"] for r in rows)),
                  chase_artisans=chase, chase_feasible=okc, artisan_pool=80, utilisation=round(A_lvl / 80 * 100),
                  jaal_start_by="June", oct_feb_share=round(sum(sales[6:11]) / 360 * 100))

# ---------------- 6. Cost to serve & cost of disruption (Q2) ----------------
fibre_cost = buy * 17000 + (target - mu) * co * 0.5
cts_total = fibre_cost + R["karkhana"]["cost"] + 0.3 * fy27 * spin_hand + 0.7 * fy27 * spin_mach + fy27 * finish_se \
            + 280 * sozni_border + 80 * sozni_jaal + hold
rev = fy27 * (0.5 * 15000 + 0.5 * 16000) + 280 * 30000 + 80 * 95000          # assume half SE as shawls, half via stoles
dec_lost_se = 0.5 * (1046 * 0.45)                                               # 2 weeks of a December ~45% of Q3
contrib = 15000 - (fibre_se + 0.3 * spin_hand + 0.7 * spin_mach + finish_se)
R["cts"] = dict(total_cr=round(cts_total / 1e7, 2), per_se_plain=round((fibre_cost + R["karkhana"]["cost"] + fy27 * (0.3 * spin_hand + 0.7 * spin_mach + finish_se)) / fy27),
                revenue_cr=round(rev / 1e7, 2), dec_lost_se=round(dec_lost_se), contrib_per_se=round(contrib),
                dec_lost_lakh=round(dec_lost_se * contrib / 1e5, 1), premium_per_kg=cu, emergency_premium_pct=round(cu / 17000 * 100))
json.dump(R, open(__file__.replace("model.py", "results.json"), "w"), indent=1, default=float)
print(json.dumps(R, indent=1, default=float))
