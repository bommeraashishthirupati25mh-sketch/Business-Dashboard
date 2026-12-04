"""Funnel math for 1,00,000 high-intent (downloaded + signed up + >=1 linked account) users in 12 months."""
import json
seeds = {  # channel: (high-intent users, cash budget ₹ lakh, download->signup, signup->link)
    "CA & tax-adviser partners": (30000, 20, 0.85, 0.65),
    "Corporate financial-wellness sessions": (15000, 15, 0.80, 0.50),
    "Content, SEO & NRI/alumni communities": (15000, 10, 0.70, 0.45),
    "Intent-based search & retargeting ads": (10000, 25, 0.65, 0.40),
}
k = 0.30                                   # each high-intent user brings 0.30 more via family invites + referral
seed_total = sum(v[0] for v in seeds.values())
total = seed_total / (1 - k)
viral = total - seed_total
ref_reward = 50                            # ₹ per referred high-intent user (Ascent credit, cash-equivalent)
ref_cost_l = viral * ref_reward / 1e5
rows = []
for ch, (hi, bud, s1, s2) in seeds.items():
    dl = hi / (s1 * s2)
    rows.append(dict(channel=ch, high_intent=hi, downloads=round(dl), budget_l=bud, cost_per_hi=round(bud * 1e5 / hi), s1=s1, s2=s2))
cash = sum(v[1] for v in seeds.values()) + ref_cost_l
out = dict(rows=rows, k=k, seed_total=seed_total, viral=round(viral), total=round(total), ref_cost_l=round(ref_cost_l, 1),
           cash_l=round(cash, 1), blended_cpi=round(cash * 1e5 / total), downloads_needed=round(sum(r["downloads"] for r in rows) + viral / 0.6))
json.dump(out, open(__file__.replace("funnel.py", "funnel.json"), "w"), indent=1); print(json.dumps(out, indent=1))
