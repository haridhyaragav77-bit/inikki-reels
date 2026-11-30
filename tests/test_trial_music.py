"""Trial Reels retried before a normal post, and our own music instead of film songs (Harish, 30 Nov evening).
Run: python -m tests.test_trial_music   (no keys, no Drive, no Instagram)"""
import contextlib
import sys

from engine import own_music, post
from engine.instagram import InstagramError
post.time.sleep = lambda s: None

class Perms:
    def __init__(s, log): s.log = log
    def create(s, **k): s.log.append("open"); return type("X", (), {"execute": lambda self: {"id": "p1"}})()
    def delete(s, **k): s.log.append("close"); return type("X", (), {"execute": lambda self: {}})()
class Svc:
    def __init__(s, log): s._p = Perms(log)
    def permissions(s): return s._p
class Drive:
    def __init__(s): s.log = []; s.svc = Svc(s.log)

class IG:
    def __init__(s, fails): s.fails = fails; s.calls = []
    def create_reel_from_url(s, *a, **k): s.calls.append("url"); return "c%d" % len(s.calls)
    def wait_ready(s, cid, **k): return {}
    def get(s, cid, fields=None): return {"status_code": "FINISHED"}
    def publish(s, cid, trial=False):
        s.calls.append(("pub", cid, trial))
        if s.fails > 0:
            s.fails -= 1; raise InstagramError("An unexpected error has occurred. Please retry your request later. (code 2)")
        return "m1", {"permalink": "x"}


failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


r = {"reel_id": "r1", "drive_reel": "f1", "caption": "c"}
d, ig = Drive(), IG(2)
with contextlib.ExitStack() as st:
    check(post.publish_trial(ig, d, r, "c0", "SS_PERFORMANCE", InstagramError("x"), st) == ("m1", {"permalink": "x"}),
          "a Trial Reel refused twice is published on a retry, as a trial")
check(all(c[2] for c in ig.calls if c[0] == "pub"), "every retry publishes as a trial")

d, ig = Drive(), IG(3)
with contextlib.ExitStack() as st:
    got = post.publish_trial(ig, d, r, "c0", "SS_PERFORMANCE", InstagramError("x"), st)
    check(got and d.log == ["open"], "refused three times: a fresh upload from the link, link still open at publish")
check(d.log == ["open", "close"], "the Drive link is closed when the Post run is done with the reel")

d, ig = Drive(), IG(99)
try:
    with contextlib.ExitStack() as st:
        post.publish_trial(ig, d, r, "c0", "SS_PERFORMANCE", InstagramError("x"), st)
    check(False, "refused every time: it gives up")
except InstagramError:
    check(d.log == ["open", "close"], "refused every time: it gives up (a normal reel follows) and the link is closed")

check(post.prep_usable({"ig_prepared": {"id": "c", "at": post.status.now().isoformat()}}, post.status.now()) is None,
      "a Trial Reel is not published from an upload made hours ahead")

songs = sorted(own_music.trending_keys())
if songs:
    plan = {"reel_id": "2026-12-01-update-x", "music": {"sections": [{"track": songs[0], "screen": 0, "from": 50}, {"track": "the_story", "screen": 2}]}}
    sw = own_music.swap(plan)
    new = plan["music"]["sections"][0]
    check(len(sw) == 1 and new["track"] not in songs, "a film song in a plan is swapped for our own track")
    again = {"reel_id": "2026-12-01-update-x", "music": {"sections": [{"track": songs[0], "screen": 0}, {"track": "the_story", "screen": 2}]}}
    own_music.swap(again)
    check(again["music"]["sections"][0] == new, "the same plan always gets the same track, from its strongest part")
    import json
    from pathlib import Path
    from engine import plancheck as PC
    real = json.loads(Path("plans/2026-11-30/2026-11-30-update-om-second-sunday.json").read_text(encoding="utf-8"))
    real["music"]["sections"][0]["track"] = songs[0]
    PC.AT_MAKE = False
    errs, _ = PC.check(real)
    check(any("Film songs are off" in e for e in errs), "the plan check refuses a film song while planning")
    PC.AT_MAKE = True
    errs, warns = PC.check(real)
    check(not any("Film songs are off" in e for e in errs) and any("Film songs are off" in w for w in warns),
          "at Make a film song is only noted (it is swapped), never holds the reel")
    PC.AT_MAKE = False

sys.exit(1 if failed else 0)
