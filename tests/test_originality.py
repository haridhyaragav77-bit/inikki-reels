"""Instagram's original-content rule in the plan check (Harish, 1 Dec; AGENT.md 5.10 #11)."""
import copy
import json
import sys

from engine import plancheck as PC

ok = True


def t(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok &= bool(cond)


good = json.load(open("plans/samples/2026-12-01-sample-original-mammootty-wait-music.json", encoding="utf-8"))
E, W = PC.check(good)
t("the original-style sample passes", not [e for e in E if "Original content" in e or "film still" in e])

old = json.load(open("plans/samples/2026-12-01-sample-analysis-mammootty-wait.json", encoding="utf-8"))
E, _ = PC.check(old)
t("full-screen stills are refused for updates", any("backdrop" in e for e in E))

p = copy.deepcopy(good); p["lead"]["analysis"] = ""; p["lead"].pop("angle", None)
t("an update without our angle is refused", any("lead.analysis" in e for e in PC.check(p)[0]))

p = copy.deepcopy(good); p["package"]["caption"] = ["Mammootty waited 55 years.", "Who had it toughest?"]
t("a caption without its sources is refused", any("sources in the caption" in e for e in PC.check(p)[0]))

p = copy.deepcopy(good); p["screens"][0]["still_s"] = 6
t("a still longer than 3 s is refused", any("at most 3" in e for e in PC.check(p)[0]))

p = copy.deepcopy(good); [s.__setitem__("still_s", 2) for s in p["screens"]]
t("a still on more than 2 screens is refused", any("on 3 screens" in e for e in PC.check(p)[0]))

p = copy.deepcopy(good); p["screens"] = [s for s in p["screens"] if s["kind"] != "bars"]
t("fewer than 2 of our charts is refused", any("number, bars or ladder" in e for e in PC.check(p)[0]))

p = copy.deepcopy(good); p["reference"] = True; p.pop("backdrop")
t("reference plans are not checked", not [e for e in PC.check(p)[0] if "Original content" in e])

sys.exit(0 if ok else 1)
