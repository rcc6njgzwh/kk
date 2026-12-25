import json, re
D = "data/"
LV = ["A1","A2","B1","B2","C1"]
dic = json.load(open(D+"dict.json"))
rank = {l:i for i,l in enumerate(LV)}
levels = []
problems = []
for lv in LV:
    d = json.load(open(D+lv+".json"))
    assert d["level"] == lv, lv
    lessons = []
    for L in d["lessons"]:
        tpls = []
        for t in L["templates"]:
            slots_en = set(re.findall(r"\{(\w+)\}", t["en"]))
            slots_ar = set(re.findall(r"\{(\w+)\}", t["ar"]))
            if not slots_en or slots_en != slots_ar or slots_en != set(t["slots"]):
                problems.append((lv, L["n"], t["en"], "placeholder mismatch"))
            bank = {}
            for k, cat in t["slots"].items():
                if cat not in dic:
                    problems.append((lv, L["n"], t["en"], "unknown category " + cat)); continue
                words = [{"en": w[0], "ar": w[1]} for w in dic[cat]["words"] if rank[w[2]] <= rank[lv]]
                bank[k] = {"cat": dic[cat]["label_ar"], "words": words}
            tpls.append({"en": t["en"], "ar": t["ar"], "bank": bank})
        lessons.append({"n": L["n"], "title_en": L["title_en"], "title_ar": L["title_ar"], "templates": tpls})
    levels.append({"level": lv, "lessons": lessons})
print("problems:", len(problems))
for p in problems[:20]: print(p)
total = sum(len(l["templates"]) for lv in levels for l in lv["lessons"])
print("lessons:", sum(len(lv["lessons"]) for lv in levels), "templates:", total)
json.dump(levels, open("data/site.json","w"), ensure_ascii=False)
