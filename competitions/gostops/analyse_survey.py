"""Reads the Google Form responses CSV (exported from the linked Sheet) and writes survey.json for the deck."""
import csv, json, sys, collections, os
path = sys.argv[1]; rows = list(csv.DictReader(open(path, encoding="utf-8")))
n = len(rows); out = {"n": n}
def col(k): return next(c for c in rows[0] if c.strip().lower().startswith(k.lower()))
def single(k): c = col(k); return collections.Counter(r[c] for r in rows if r[c]).most_common()
def multi(k):
    c = col(k); cnt = collections.Counter()
    for r in rows:
        for v in [x.strip() for x in r[c].split(",") if x.strip()]: cnt[v] += 1
    return cnt.most_common()
pct = lambda pairs: [(a, round(b * 100 / n)) for a, b in pairs]
out["age"] = pct(single("Your age")); out["who"] = pct(single("What best describes"))
out["when"] = pct(single("When do you usually travel")); out["remote"] = pct(single("Could you work remotely"))
out["stay_factors"] = pct(multi("What matters most")); out["barriers"] = pct(multi("What stops you"))
out["discovery"] = pct(multi("How do you usually discover")); out["aware"] = pct(single("Have you heard of goSTOPS"))
out["compare"] = pct(single("Compared with other hostel")); out["alibaug_image"] = pct(single("When you think of Alibaug"))
out["weekday_intent"] = pct(single("Would you consider")); out["triggers"] = pct(multi("What would make"))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "survey.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
