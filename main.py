# AI Personalized Learning Assistant
import json, os
import pandas as pd
from sklearn.cluster import KMeans

# name: (level, module to pass first)
mods = {"Python": (1, None), "Pandas": (2, "Python"),
        "ML": (2, "Pandas"), "Deep Learning": (3, "ML"),
        "SQL": (1, None), "Statistics": (1, None),
        "NLP": (3, "ML"), "Flask": (2, "Python")}

db = {}
if os.path.exists("data.json"):
    db = json.load(open("data.json"))

sid = input("Student ID: ")
if sid not in db:
    name = input("Name: ")
    style = input("Style (video/audio/practice/reading): ")
    db[sid] = {"name": name, "style": style, "level": 1, "marks": {}}
s = db[sid]


def passed(m):
    return s["marks"].get(m, 0) >= 60


def next_mods():
    res = []
    for m, (lvl, pre) in mods.items():
        if not passed(m) and (pre is None or passed(pre)):
            res.append(m)
    res.sort(key=lambda m: abs(mods[m][0] - s["level"]))
    return res


while True:
    ch = input("\n1.Report 2.Marks 3.Groups 4.Exit: ")

    if ch == "1":
        print("Name:", s["name"], "| Style:", s["style"], "| Level:", s["level"])
        print("Marks:", s["marks"])
        print("Passed:", sum(passed(m) for m in mods), "/", len(mods))
        print("Study next:", next_mods())

    elif ch == "2":
        print("Choose:", next_mods())
        m = input("Module: ")
        x = input("Marks (0-100): ")
        if m in next_mods() and x.isdigit() and int(x) <= 100:
            x = int(x)
            s["marks"][m] = x
            if x >= 80 and s["level"] < 3:
                s["level"] += 1
            elif x < 40 and s["level"] > 1:
                s["level"] -= 1
        else:
            print("Wrong input")

    elif ch == "3":
        df = pd.DataFrame({"marks": [45, 50, 55, 65, 70, 72, 85, 90, 95],
                           "hours": [2, 3, 2, 5, 6, 5, 8, 9, 10]})
        df["group"] = KMeans(n_clusters=3, n_init=10).fit_predict(df)
        print(df)

    elif ch == "4":
        break

    json.dump(db, open("data.json", "w"))

json.dump(db, open("data.json", "w"))
