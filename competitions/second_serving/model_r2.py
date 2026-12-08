"""Illustrative unit economics & break-even for the Dunzo revival (Round 2). All inputs are stated assumptions."""
import json, os
mix = {"Custom errands (B2C)": 0.35, "Partner-store grocery": 0.40, "Dunzo for Business (B2B)": 0.25}
rev = {"Custom errands (B2C)": 79, "Partner-store grocery": 600 * 0.10 + 25, "Dunzo for Business (B2B)": 55}
rider = {"Custom errands (B2C)": 120 / 2.5, "Partner-store grocery": 120 / 2.5, "Dunzo for Business (B2B)": 120 / 4.0}
other = 10                                    # payments, support, promos per order
contrib = {k: rev[k] - rider[k] - other for k in mix}
wavg = sum(mix[k] * contrib[k] for k in mix)
fixed_month = 4e7                             # ₹4 cr/month lean HQ + tech + city ops (vs FY23 loss of ₹1,802 cr/yr)
be_orders_day = fixed_month / wavg / 30
# ramp: orders/day grow from 20k to 90k over 24 months (linear), contribution ramps from ₹8 to steady-state by month 12
months, cum, rows, be_month = list(range(1, 25)), 0, [], None
for m in months:
    od = 20000 + (90000 - 20000) * (m - 1) / 23
    c = 8 + (wavg - 8) * min(m, 12) / 12
    ebitda = od * 30 * c - fixed_month
    cum += min(ebitda, 0)
    if ebitda >= 0 and be_month is None: be_month = m
    rows.append(dict(m=m, orders_day=round(od), contrib=round(c, 1), ebitda_cr=round(ebitda / 1e7, 2)))
out = dict(mix=mix, rev={k: round(v) for k, v in rev.items()}, rider={k: round(v) for k, v in rider.items()}, contrib={k: round(v) for k, v in contrib.items()},
           wavg=round(wavg, 1), fixed_cr=fixed_month / 1e7, be_orders_day=round(be_orders_day), be_month=be_month,
           cum_burn_cr=round(-cum / 1e7), rows=rows)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "r2_model.json"), "w"), indent=1)
print({k: v for k, v in out.items() if k != "rows"})
