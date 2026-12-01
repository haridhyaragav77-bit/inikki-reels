"""Fresh every time (Harish, 1 Dec; AGENT.md 5.10 #12): hashtags, songs, angles and builds that do not repeat."""
import copy
import json
import shutil
import sys

from engine import plancheck as PC
from engine.settings import ROOT

ok = True


def t(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok &= bool(cond)


base = json.load(open("plans/samples/2026-12-01-sample-original-mammootty-wait-music.json", encoding="utf-8"))
base.pop("reserve", None)
day = ROOT / "plans" / "2099-01-01"
day.mkdir(exist_ok=True)
try:
    a = copy.deepcopy(base); a["id"] = "2099-01-01-update-a"; a["package"]["slot"] = "08:30"
    a["package"]["hashtags"] = ["#Mammootty", "#Rajinikanth", "#OMOperationMole", "#fyp"]
    (day / "a.json").write_text(json.dumps(a, ensure_ascii=False), encoding="utf-8")

    b = copy.deepcopy(base); b["id"] = "2099-01-01-update-b"; b["package"]["slot"] = "11:00"
    b["ig_audio"] = {"song": "God Mode", "id": "27399615783071878"}; b["lead"]["angle_type"] = "record"
    b["screens"] = [base["screens"][0], base["screens"][2], base["screens"][1], base["screens"][3]]
    b["package"]["hashtags"] = ["#Dhanush", "#KollywoodBoxOffice", "#SceneMovie", "#viral"]
    E = PC.check_hashtags(b, b["id"])
    t("#viral right after a post with #fyp is refused", any("never two in a row" in e for e in E))
    b["package"]["hashtags"] = ["#Dhanush", "#KollywoodBoxOffice", "#SceneMovie"]
    t("topic tags after a generic one pass", not PC.check_hashtags(b, b["id"]))
    b["package"]["hashtags"] = ["#fyp", "#viral", "#reels"]
    E = PC.check_hashtags(b, b["id"])
    t("only generic tags are refused", any("generic" in e for e in E) and any("about this reel" in e for e in E))
    b["package"]["hashtags"] = ["#Mammootty", "#Rajinikanth", "#OMOperationMole", "#Kollywood"]
    t("3 tags shared with the post before are refused", any("same as the post before" in e for e in PC.check_hashtags(b, b["id"])))

    b2 = copy.deepcopy(b); b2["ig_audio"] = a["ig_audio"]
    t("the same song twice in a day is refused", any("one song on one reel a day" in e for e in PC.check_song(b2, b2["id"])))
    b2["ig_audio"] = {"song": "Veezha Veera", "id": "30245449658409016"}
    t("a blocked song is refused", any("blocked" in e for e in PC.check_song(b2, b2["id"])))

    t("a new angle and build pass", not PC.check_angle_and_build(b, "bulletin", b["id"]))
    c = copy.deepcopy(a); c["id"] = "2099-01-01-update-c"; c["package"]["slot"] = "12:30"
    t("the same build as the update before is refused", any("same build" in e for e in PC.check_angle_and_build(c, "bulletin", c["id"])))
    (day / "b.json").write_text(json.dumps(dict(b, lead=dict(b["lead"], angle_type="long_wait")), ensure_ascii=False), encoding="utf-8")
    t("a third update with the same angle type is refused", any("already on 2 updates" in e for e in PC.check_angle_and_build(c, "bulletin", c["id"])))
    c["lead"]["angle_type"] = "made_up"
    t("an unknown angle type is refused", any("lead.angle_type" in e for e in PC.check_angle_and_build(c, "bulletin", c["id"])))
finally:
    shutil.rmtree(day, ignore_errors=True)

sys.exit(0 if ok else 1)
