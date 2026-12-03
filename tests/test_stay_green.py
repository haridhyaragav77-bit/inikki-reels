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

from engine import post
check(post.stale_bank({"reel_id": "2026-12-02-breakdown-nayakan-real-don"}, "2026-12-04"),
      "a bank breakdown with a YouTube thumbnail and 'Comment 1, 2 or 3' never fills a slot")
check(not post.stale_bank({"reel_id": "no-such-bank-reel"}, "2026-12-04"), "a bank entry with no plan file is judged as before (fail soft)")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
