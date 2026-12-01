"""Licensed music only (Harish, 1 Dec): film background scores got the page flagged as not original, so only tracks marked
free to use go into a reel's file. Run: python -m tests.test_licensed_music   (no keys, no Drive, no Instagram)"""
import sys

from engine import own_music, plancheck as PC

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


lib = [{"key": "lib_rolex_theme", "best": ["tension_pulse"], "hook_at": 12},
       {"key": "lib_free_pulse", "best": ["tension_pulse"], "hook_at": 4, "licence": "free"},
       {"key": "lib_free_warm", "best": ["soft_warm"], "hook_at": 2, "licence": "free"}]
keep = (own_music._tracks, own_music._approved, own_music.licensed_only)
own_music._tracks = lambda name: lib if name == "library.json" else []
own_music._approved = lambda: {"villains_strategy": {"mood": "tension"}, "own_made": {"mood": "warm", "licence": "free"}}
own_music.licensed_only = lambda: True

check(own_music.free_keys() == {"lib_free_pulse", "lib_free_warm", "own_made"}, "free tracks: marked in the library or the approved list")
check(not own_music.allowed("lib_rolex_theme") and not own_music.allowed("villains_strategy"), "a film score is never allowed")
plan = {"reel_id": "2026-12-02-breakdown-x", "music": {"sections": [{"track": "lib_rolex_theme", "screen": 0, "from": 12}]}}
out = own_music.licensed(plan)
check(out == [("lib_rolex_theme", "lib_free_pulse")] and plan["music"]["sections"][0]["from"] == 4,
      "a film score is swapped for a free track of the same mood, from its strongest part")
again = {"reel_id": "2026-12-02-breakdown-x", "music": {"sections": [{"track": "lib_rolex_theme", "screen": 0}]}}
own_music.licensed(again)
check(again == plan, "the same plan always gets the same free track")
own_music._tracks = lambda name: [t for t in lib if not t.get("licence")] if name == "library.json" else []
own_music._approved = lambda: {}
none = {"reel_id": "r", "music": {"sections": [{"track": "lib_rolex_theme", "screen": 0}]}}
own_music.licensed(none)
check(none["music"]["sections"][0]["track"] is None, "no free track at all: the section gets no music, never the film score")
own_music.licensed_only = lambda: False
check(own_music.allowed("lib_rolex_theme"), "switched off: the old library plays again")
own_music._tracks, own_music._approved, own_music.licensed_only = keep

import json
from pathlib import Path
from engine.settings import ENGINE
real = json.loads(Path("plans/2026-11-30/2026-11-30-update-om-second-sunday.json").read_text(encoding="utf-8"))
real["music"]["sections"][0]["track"] = "villains_strategy"
was = (ENGINE.setdefault("music", {})).get("licensed_only")
ENGINE["music"]["licensed_only"] = True
PC.AT_MAKE = False
errs, warns = PC.check(real)
check(any("not marked free to use" in w for w in warns) and not any("not marked free to use" in e for e in errs),
      "the plan check names a film score while planning, without stopping the plan (Make swaps or drops it)")
PC.AT_MAKE = True
errs, warns = PC.check(real)
check(not any("not marked free to use" in e for e in errs) and any("not marked free to use" in w for w in warns),
      "at Make it is only noted (it is swapped or dropped)")
PC.AT_MAKE = False
ENGINE["music"]["licensed_only"] = was
check(ENGINE["music"].get("licensed_only") is True and (ENGINE.get("post") or {}).get("trial_reels", {}).get("enabled") is False,
      "config: licensed music on, Trial Reels off")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
