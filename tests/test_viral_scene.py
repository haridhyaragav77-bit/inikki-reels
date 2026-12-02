"""Every update its own viral scene, a crazy hook with an emoji burst, words never out of frame (Harish, 2 Dec:
"each of them has to have a unique viral factor... make sure that it's drilled into everything from the run all the
way to publishing"). Run: python -m tests.test_viral_scene   (no keys, no rendering)"""
import copy
import sys
from pathlib import Path

from engine import plancheck as pc

failed = 0
ROOT = Path(__file__).resolve().parents[1]


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


RID = "2026-12-03-update-test-rocket"
TITLE = {"kind": "title", "dur": 4.0, "lines": [{"text": "TRAILER ROCKET 🚀", "y": 1150}, {"text": "8.3 → 15.4 LAKH IN A DAY", "y": 1290}],
         "burst": {"emoji": ["🚀", "🔥"], "n": 7}}
ROCKET = {"kind": "rocket", "dur": 6.2, "kicker": "TRAILER VIEWS", "unit": " LAKH", "money": False,
          "stops": [{"label": "1 DEC", "value": 8.3}, {"label": "2 DEC", "value": 15.4}], "result": "NEARLY DOUBLED 🚀"}
PLAN = {"id": RID, "series": "movie-updates", "template": "bulletin", "screens": [TITLE, ROCKET, {"kind": "end", "dur": 5}],
        "lead": {"angle_type": "momentum"}, "ig_audio": {"none": "test"}, "package": {"slot": "18:00"}}


def plan(**kw):
    p = copy.deepcopy(PLAN)
    p.update(kw)
    return p


# the crazy hook: a hype word and a burst of emojis, on reserves too
check(not pc.check_hook(plan(), plan()["screens"], RID), "a crazy hook with a burst passes")
p = plan(); p["screens"][0]["lines"][0]["text"] = "MAKKAL KAAVALAN TRAILER 🚀"
check(any("crazy" in e for e in pc.check_hook(p, p["screens"], RID)), "a plain title (no hype word) is refused")
p = plan(); p["screens"][0].pop("burst")
check(any("burst" in e for e in pc.check_hook(p, p["screens"], RID)), "a title without the emoji burst is refused")
p = plan(reserve=True); p["screens"][0].pop("burst")
check(pc.check_hook(p, p["screens"], RID), "reserves follow the hook rules too")
check(not pc.check_hook(plan(series="film-breakdown"), plan()["screens"], RID), "breakdowns keep their own hooks")

# one playful scene, never the same as today's other updates or the last 3
keep = pc.day_plans
try:
    pc.day_plans = lambda rid, days=1: []
    e, w = pc.check_fun_scene(plan(), "bulletin", plan()["screens"], RID)
    check(not e and not w, "an update with its own playful scene passes")
    p = plan(); p["screens"][1] = {"kind": "number", "dur": 4, "value": 15, "unit": " LAKH", "money": False}
    e, _ = pc.check_fun_scene(p, "bulletin", p["screens"], RID)
    check(e and "playful scene" in e[0], "an update with only number, bars or ladder screens is refused")
    other = plan(id="2026-12-03-update-other"); other["package"]["slot"] = "08:30"
    pc.day_plans = lambda rid, days=1: [other]
    e, _ = pc.check_fun_scene(plan(), "bulletin", plan()["screens"], RID)
    check(e and "rocket" in e[0], "the same scene as another update today is refused")
    pc.AT_MAKE = True
    e, w = pc.check_fun_scene(plan(), "bulletin", plan()["screens"], RID)
    check(not e and w, "at Make a repeat is only noted (a planned reel is never held for variety)")
    pc.AT_MAKE = False
    y = plan(id="2026-12-02-update-yesterday"); y["package"]["slot"] = "21:30"
    pc.day_plans = lambda rid, days=1: [y]
    e, _ = pc.check_fun_scene(plan(), "bulletin", plan()["screens"], RID)
    check(e and "last 3" in e[0], "the scene of one of the last 3 updates is refused")
    e, w = pc.check_fun_scene(plan(reserve=True), "bulletin", plan()["screens"], RID)
    check(not e and w, "a reserve's repeat is only noted")
finally:
    pc.day_plans = keep
    pc.AT_MAKE = False

# reading pace for the new scenes, simple scoreboards, money only on rupees
p = plan(); p["screens"][1]["dur"] = 4.0
check(any("too fast" in e for e in pc.check_pacing(p, "bulletin", p["screens"], RID)), "a rocket with 2 stops in 4 s is too fast to read")
check(not pc.check_pacing(plan(), "bulletin", plan()["screens"], RID), "6.2 s is enough for 2 stops")
fight = {"kind": "fight", "left": {"name": "ALAAKAA"}, "right": {"name": "AASA"},
         "rounds": [{"label": "R", "left": "1", "right": "2", "win": "right"}] * 4}
check(pc.check_scoreboard([fight], RID), "a fight keeps to 1-3 rounds, like the match")
race = {"kind": "race", "unit": " L", "lanes": [{"name": "A", "value": 3}, {"name": "B", "value": 2}]}
check(any("money: true" in e for e in pc.check_money({"screens": [race]}, "bulletin", RID)), "views in lakh must say money: false (else a ₹ shows)")
check(not pc.check_money({"screens": [dict(race, money=False)]}, "bulletin", RID), "money: false passes")

# the settings, the template and the planning notes all carry the same build
E = pc.ENGINE
check(list(E["fun_scenes"]["kinds"]) == list(pc.FUN_SCENES) and E["hook_rules"]["burst"] and E["hook_rules"]["reserves"], "config: scenes, burst, reserves")
tpl = (ROOT / "templates/bulletin/template.js").read_text(encoding="utf-8")
check(all(f"  {k}(env, s, i, T)" in tpl for k in pc.FUN_SCENES) and "function burst(" in tpl, "the bulletin template draws every scene and the burst")
rt = (ROOT / "templates/_shared/runtime.js").read_text(encoding="utf-8")
check("export function safeRoom" in rt and "fitIn(ctx" in rt, "the runtime shrinks every line to the safe area")
for doc in (".claude/skills/plan-reel/SKILL.md", "runs/plan.md", "runs/refresh.md", "niches/tamil-cinema/series/movie-updates/series.yaml"):
    t = (ROOT / doc).read_text(encoding="utf-8")
    check("Same build as the reference" not in t and ("scene" in t.lower()), f"{doc}: the viral-scene build, not the old reference build")
ref = ROOT / "plans/reference/update-viral-scene.json"
check(ref.exists() and not pc.check(__import__("json").loads(ref.read_text(encoding="utf-8")))[0], "the new reference plan passes the plan check")

# the cover (Harish, 2 Dec: thumbnails weak, actors too small, poster words cut at the card's edges)
p = plan(); p["screens"][0] = dict(TITLE, image="key"); p["assets"] = {"key": {"src": "x.jpg"}}
check(any(e.startswith("Cover:") for e in pc.check_cover(p, p["screens"], RID)[0]), "a cover picture with no crop and no face zoom is refused")
p["assets"]["key"]["crop"] = [0.45, 0.1, 0.42, 0.5]
check(not pc.check_cover(p, p["screens"], RID)[0], "a cover cropped to the stars' faces passes")
p["assets"]["key"]["crop"] = [0.8, 0.1, 0.42, 0.5]
check(pc.check_cover(p, p["screens"], RID)[0], "a crop that leaves the picture is refused")
p["assets"]["key"]["crop"] = [0.5, 0.5, 0.1, 0.1]
check(pc.check_cover(p, p["screens"], RID)[0], "a tiny crop (blurred stars) is refused")
p["assets"]["key"].pop("crop"); p["screens"][0]["still_face"] = 0.45
check(not pc.check_cover(p, p["screens"], RID)[0], "a trailer frame zoomed onto the faces passes")
check(not pc.check_pacing(p, "bulletin", p["screens"], RID), "the face zoom is not a word to read")
p["screens"][0].pop("still_face"); pc.AT_MAKE = True
e, w = pc.check_cover(p, p["screens"], RID); pc.AT_MAKE = False
check(not e and w, "at Make a missing crop is only noted (a planned reel is never held for its cover)")
check(not pc.check_cover(plan(), plan()["screens"], RID)[0], "a VS opener or a title without a picture is left alone")
check("function faceFit(" in tpl and "face: s.still_face" in tpl, "the title card zooms onto the stars' faces")
check(E["cover_rules"]["series"] == ["movie-updates"], "config: the cover rule covers the updates")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
