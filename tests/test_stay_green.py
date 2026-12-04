"""Stay green (Harish, 3 Dec: Instagram stopped recommending the page for unoriginal content): no YouTube thumbnail, no ask,
the face badge on every movie update, a song that covers a music-only reel. Today's flagged plan must fail; its remade
version must pass. Run: python -m tests.test_stay_green   (no keys)"""
import copy
import json
import sys
from pathlib import Path

from engine import plancheck

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


def as_tomorrow(path):
    p = json.loads(Path(path).read_text(encoding="utf-8"))
    p["id"] = p["id"].replace("2026-12-03", "2026-12-04")
    return p


D = "plans/2026-12-03/2026-12-03-"
# the flagged 08:30 reel as it was planned (thumbnail key, a tag ask, the big poster card)
flagged = {"id": "2026-12-04-update-x", "series": "movie-updates", "template": "bulletin",
           "assets": {"key": {"src": "engine/.cache/stills/x/abc_maxresdefault.jpg", "fetch": {"youtube": "abc", "frame": "maxresdefault"}}},
           "screens": [{"kind": "title", "image": "key", "still_w": 880, "lines": [{"text": "TAMIL TRAILER ROCKETS 🚀"}], "dur": 4},
                       {"kind": "end", "question": [{"text": "WATCHING IT IN TAMIL?"}], "cta": "TAG YOUR FRIDAY GANG 👇", "dur": 5}],
           "package": {"caption": ["Watching it in Tamil?"], "first_comment": "Friday: Vrushakarma or a Tamil film? 👇"}}
E = plancheck.check_stay_green(flagged, "bulletin", flagged["screens"], flagged["id"])
check(any("thumbnail" in e for e in E), "a YouTube thumbnail is refused")
check(any("TAG YOUR FRIDAY GANG" in e for e in E), "a tag ask on screen is refused")
check(any("first comment" in e for e in E), "a 👇 ask in the first comment is refused")
check(any("face badge" in e for e in E), "a movie update without the face badge is refused")

for n in ("update-friday-trailer-race", "breakdown-jailer-cameo-map", "breakdown-soorarai-pottru-real-maara"):
    p = as_tomorrow(D + n + ".json")
    E = plancheck.check_stay_green(p, p.get("template"), p["screens"], p["id"])
    check(not E, f"the remade {n} passes" + (f": {E}" if E else ""))

q = copy.deepcopy(as_tomorrow(D + "update-friday-trailer-race.json"))
q["package"]["caption"].append("Comment 1 or 2!")
check(any("caption" in e for e in plancheck.check_stay_green(q, "bulletin", q["screens"], q["id"])), "an ask in the caption is refused")
q = copy.deepcopy(as_tomorrow(D + "update-friday-trailer-race.json"))
q["ig_audio"] = {"id": "26330788493205427", "song": "Rowdy Baby", "mood": "fun"}       # 11 s on a 24 s music-only reel
check(any("covers it" in e for e in plancheck.check_stay_green(q, "bulletin", q["screens"], q["id"])), "a song shorter than the reel is refused")
q["ig_audio"] = {"id": "1248636753214119", "song": "Monica", "mood": "fun"}            # 94 s
check(not plancheck.check_stay_green(q, "bulletin", q["screens"], q["id"]), "a song that covers the reel passes")
check(not plancheck.check_stay_green(dict(flagged, id="2026-12-03-update-x"), "bulletin", flagged["screens"], "2026-12-03-update-x"),
      "plans before 4 Dec are not held by the new rule")

# 4 Dec (AGENT.md 5.10 #14): Instagram flagged these three movie updates; from 5 Dec an update shows no film picture,
# speaks on every screen (free Microsoft voice) and carries our own finding.
for n in ("update-hello-kadhal-arya-out-today-reserve", "update-train-vs-makkal-kaavalan-out-today", "update-scene-netflix-5-languages"):
    p = json.loads(Path(f"plans/2026-12-04/2026-12-04-{n}.json").read_text(encoding="utf-8"))
    p["id"] = p["id"].replace("2026-12-04", "2026-12-05")
    E = plancheck.check_stay_green(p, "bulletin", p["screens"], p["id"])
    check(any("No film pictures" in e for e in E) and any("no voice line" in e for e in E) and any("finding" in e for e in E),
          f"the flagged {n} is refused from 5 Dec (picture, no voice, no finding)")
own = json.loads(Path("plans/reference/update-own.json").read_text(encoding="utf-8"))
own = dict(own, id="2026-12-05-update-own", reference=False)
E = plancheck.check_stay_green(own, "bulletin", own["screens"], own["id"])
check(not E, "the new reference update (no picture, our voice, our finding) passes" + (f": {E}" if E else ""))
q = copy.deepcopy(own); q["voice"]["provider"] = "elevenlabs"
check(any("Microsoft" in e for e in plancheck.check_stay_green(q, "bulletin", q["screens"], q["id"])), "updates use the free voice, never ElevenLabs credits")
q = copy.deepcopy(own); q["lead"]["finding"] = q["lead"]["facts"][0]
check(any("word for word" in e for e in plancheck.check_stay_green(q, "bulletin", q["screens"], q["id"])), "a finding copied from a source is refused")

# 4 Dec face test: one free Commons photo of the actor, credited, at most one a day, until 18 Dec
face = json.loads(Path("plans/samples/2026-12-05-sample-face-test-makkal-kaavalan.json").read_text(encoding="utf-8"))
face = dict(face, sample=False)
check(not plancheck.check_own_update(face, face["screens"]), "a face test with a credited Commons photo passes")
q = copy.deepcopy(face); q["assets"]["face"]["fetch"] = {"youtube": "_kmYit57O_4", "frame": "maxres2"}
check(any("Wikimedia Commons only" in e for e in plancheck.check_own_update(q, q["screens"])), "a face test with a trailer frame is refused")
q = copy.deepcopy(face); q["package"]["caption"] = q["package"]["caption"][:-1]
check(any("credit" in e for e in plancheck.check_own_update(q, q["screens"])), "a face test without the credit in the caption is refused")
q = copy.deepcopy(face); q["id"] = "2026-12-19-update-face"
check(any("not running" in e for e in plancheck.check_own_update(q, q["screens"])), "the face test stops after its end date")

import importlib.util, yaml, sys, types
try:
    import PIL  # the test box on GitHub has no picture library; press_author needs none
except ImportError:
    sys.modules["PIL"] = types.SimpleNamespace(Image=None, ImageFilter=None)
_spec = importlib.util.spec_from_file_location("assets", "engine/render/assets.py"); A = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(A)
_press = yaml.safe_load(open("config/engine.yaml", encoding="utf-8"))["stay_green"]["face_test"]["press_authors"]
check(A.press_author("Time of india", _press), "a 'free' photo credited to Time of india is refused as a press photo")
check(A.press_author("Behindwoods", _press) and A.press_author("Lyca Productions", _press), "film sites and studios are refused too")
check(not A.press_author("Vinoth Kumar", _press) and not A.press_author("Prestonee", _press), "a photographer's own work passes")

from engine import post
import tempfile
real_root = post.ROOT
post.ROOT = Path(tempfile.mkdtemp())
(post.ROOT / "plans" / "bank").mkdir(parents=True)
old = {"id": "2026-12-02-breakdown-old", "series": "film-breakdown", "template": "stage",
       "assets": {"key": {"src": "engine/.cache/stills/x/abc_maxresdefault.jpg", "fetch": {"youtube": "abc", "frame": "maxresdefault"}}},
       "screens": [{"kind": "title", "image": "key"}, {"kind": "end", "question": [{"text": "WHICH ONE?"}], "sub": "Comment 1, 2 or 3"}],
       "package": {"caption": ["Send this to your friend."]}}
(post.ROOT / "plans" / "bank" / "2026-12-02-breakdown-old.json").write_text(json.dumps(old), encoding="utf-8")
check(post.stale_bank({"reel_id": "2026-12-02-breakdown-old"}, "2026-12-04"),
      "a bank breakdown with a YouTube thumbnail and 'Comment 1, 2 or 3' never fills a slot")
post.ROOT = real_root
for f in sorted(Path("plans/bank").glob("*.json")):
    check(not post.stale_bank({"reel_id": f.stem}, "2026-12-04"), f"the fixed bank breakdown {f.stem} may fill a slot again")
spoken = {"voice": "இது தான் கிளாக். கமெண்ட்ல சொல்லுங்க.", "voice_tg": "Idhu thaan clock. Comment-la sollunga."}
check(any("in the voice" in e for e in plancheck.check_stay_green({"id": "2026-12-04-breakdown-v"}, "stage", [spoken], "2026-12-04-breakdown-v")),
      "an ask in the spoken line is refused")
check(not plancheck.check_stay_green({"id": "2026-12-04-breakdown-v"}, "stage",
                                     [dict(spoken, voice_drop=[{"ta": "கமெண்ட்ல சொல்லுங்க.", "tg": "Comment-la sollunga."}])], "2026-12-04-breakdown-v"),
      "...unless it is cut out of the kept take (voice_drop): no new voice credits")
check(not post.stale_bank({"reel_id": "no-such-bank-reel"}, "2026-12-04"), "a bank entry with no plan file is judged as before (fail soft)")
check(post.stale_bank({"reel_id": "2026-11-13-breakdown-kaithi", "hash": "000000000000"}, "2026-12-04"),
      "a bank reel made from an older version of its plan waits for the remake")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
