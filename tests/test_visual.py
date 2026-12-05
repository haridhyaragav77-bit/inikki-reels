"""Visual guardrails (Harish, 29 Nov: priority 4): ₹ only for money, face-safe crops, a checked cover on every reel and
the fix-it loop. Run: python -m tests.test_visual   (no keys, nothing fetched; picture checks are skipped where the
picture tools are not installed, as on the push test machine)"""
import copy
import json
import os
import subprocess
import sys
import tempfile

from engine import faces, plancheck, visual


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print(("ok   " if cond else "FAIL ") + name)

    # 1. ₹ only for money: the 22 Nov "Pongal 2027" ladder counted films as ₹1 CR, ₹2 CR, ₹3 CR.
    pongal = json.load(open("plans/2026-11-22/2026-11-22-update-pongal-2027-race.json", encoding="utf-8"))
    tpl = plancheck.series_of(pongal).get("template")
    check("the plan check catches ₹ on a count of films", any("money unit" in e for e in plancheck.check_money(pongal, tpl, pongal["id"])))
    p = copy.deepcopy(pongal)
    notes = visual.fix_plan(p)
    check("the fix-it loop takes the ₹ and CR off the count", notes and p["screens"][1]["money"] is False and p["screens"][1]["unit"] == "")
    check("after the fix the plan check is satisfied", not plancheck.check_money(p, tpl, p["id"]))
    ref = json.load(open("plans/reference/update-scene-week1.json", encoding="utf-8"))
    r2 = copy.deepcopy(ref)
    check("a real box office screen keeps its ₹", not visual.fix_plan(r2) and r2["screens"][1] == ref["screens"][1])
    r3 = copy.deepcopy(ref)
    r3["screens"][1]["kicker"] = "IN THEATRES ₹20 NOV"
    check("₹ on a date is refused by the plan check", any("not money" in e for e in plancheck.check_money(r3, "bulletin", r3["id"])))
    visual.fix_plan(r3)
    check("₹ on a date is taken off by itself", r3["screens"][1]["kicker"] == "IN THEATRES 20 NOV")
    r4 = copy.deepcopy(ref)
    r4["id"] = "2026-11-30-update-test"
    r4["screens"][1].pop("unit", None)
    check("from 30 Nov a number screen must name its unit", any("name the unit" in e for e in plancheck.check_money(r4, "bulletin", r4["id"])))
    check("prices are money: '₹420 tickets' is fine", not plancheck.RUPEE_NOT_MONEY.search("Tickets from ₹420 to ₹1,500.")
          and plancheck.RUPEE_NOT_MONEY.search("₹3 FILMS"))

    # 2. Faces: a big doubtful box (29 Nov test: score 0.61) never outranks the lead; a crowd behind the lead is left out.
    fs = [[0.03, 0.13, 0.25, 0.65, 0.61], [0.52, 0.27, 0.11, 0.33, 0.86], [0.9, 0.1, 0.02, 0.04, 0.9]]
    m = faces.main_faces(fs)
    check("a doubtful box is never a face; the tiny one is left out", m[0][4] == 0.86 and len(m) == 1)
    check("one box around the main faces", faces.box([[0.1, 0.1, 0.1, 0.2, 0.9], [0.5, 0.2, 0.1, 0.2, 0.9]]) == [0.1, 0.1, 0.5, 0.3])

    # 3. The fix-it loop centres a lost face once, and never makes the reel again for nothing.
    plan = {"screens": [{"kind": "number", "image": "a", "fx": 0.5, "fy": 0.5}]}
    n1 = visual.fix_faces(plan, [(0, [0.8, 0.3])])
    n2 = visual.fix_faces(plan, [(0, [0.8, 0.3])])
    check("a lost face gets its crop centred on it", n1 and plan["screens"][0]["fx"] == 0.8 and plan["screens"][0]["fy"] == 0.3)
    check("the same fix twice changes nothing (no second make)", not n2)
    check("the loop is bounded", 0 <= visual.rounds() <= 3)
    js = open("templates/_shared/runtime.js", encoding="utf-8").read()
    check("every crop keeps the faces in frame (shared crop helper)", "keepFaces(img.faces" in js and "env.img[k].faces = a.faces" in js)

    # 4. A cover on every reel: a black moment of the title screen is passed over for a good one.
    try:
        import numpy  # noqa: F401
        from PIL import Image  # noqa: F401
        import imageio_ffmpeg
        ff = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        ff = None
    if ff:
        faces.find = lambda *a, **k: []                    # no face model here: nothing is fetched in tests
        os.environ["PATH"] = os.path.dirname(ff) + os.pathsep + os.environ.get("PATH", "")
        visual._ffmpeg = lambda: ff
        with tempfile.TemporaryDirectory() as d:
            mp4 = os.path.join(d, "t.mp4")
            subprocess.run([ff, "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=size=540x960:rate=30:duration=1.5",
                            "-f", "lavfi", "-i", "color=c=black:size=540x960:rate=30:duration=1",
                            "-filter_complex", "[0:v][1:v]concat=n=2:v=1[v]", "-map", "[v]", "-pix_fmt", "yuv420p", mp4], check=True)
            tl = {"screens": [{"start": 0, "end": 2.0}, {"start": 2.0, "end": 2.5}]}
            t, rep = visual.pick_cover(mp4, tl, os.path.join(d, "cover.jpg"))
            check("a black cover moment is passed over for a good one", t is not None and t < 1.5 and rep["ok"] and rep["moved"])
            check("the cover picture is saved", os.path.getsize(os.path.join(d, "cover.jpg")) > 5000)
    else:
        print("skip cover frames (no picture tools on this machine)")
    # 5 Dec: emojis on a film's name held three updates; a clash that is only an emoji drops the burst and remakes
    with tempfile.TemporaryDirectory() as d:
        pl = {"screens": [{"kind": "title", "burst": "🔥🔥"}, {"kind": "end"}]}
        open(os.path.join(d, "overlaps.json"), "w", encoding="utf-8").write(json.dumps([{"lines": "AVENGERS: DOOMSDAY | 🎟️", "y": 634}]))
        check("an emoji on a word: the burst is dropped and the reel made again", visual.fix_overlaps(pl, d) and "burst" not in pl["screens"][0])
        pl = {"screens": [{"kind": "title", "burst": "🔥"}]}
        open(os.path.join(d, "overlaps.json"), "w", encoding="utf-8").write(json.dumps([{"lines": "13 DAYS | 4 MEN", "y": 1220}]))
        check("words on words are not fixed by dropping emojis (still held)", not visual.fix_overlaps(pl, d) and pl["screens"][0].get("burst"))
    print("\nALL PASSED" if ok else "\nFAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
