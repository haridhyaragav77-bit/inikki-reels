"""Every reel gets a credited Instagram song (Harish, 1 Dec: "auto, with a backup song").
Run: python -m tests.test_backup_song   (no keys, no Instagram)"""
import json
import sys
import tempfile
from pathlib import Path

from engine import ig_audio

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


tmp = Path(tempfile.mkdtemp()) / "ig_trending.json"
tmp.write_text(json.dumps({"ok": True, "songs": [{"song": "Veezha Veera", "id": "111", "title": "Veezha Veera"},
                                                  {"song": "Monica", "id": "222", "title": "Monica"},
                                                  {"song": "No id"}]}), encoding="utf-8")
keep = (ig_audio.OUT, ig_audio.cfg, ig_audio.pick, ig_audio.search)
ig_audio.OUT = tmp
ig_audio.cfg = lambda: {"enabled": True, "series": "all", "backup": True}
ig_audio.pick = lambda ig, song, film: None                 # the plan's song is not on Instagram
ig_audio.search = lambda ig, q=None, audio_type="music", limit=20: []

r = {"reel_id": "2026-12-02-update-x", "series": "movie-updates", "voiced": False, "ig_audio": {"song": "Tum Tum", "film": "Enemy"}}
c = ig_audio.configuration(None, r)
check(c and c["audio_id"] in ("111", "222") and c["audio_volume"] == 100, "the plan's song is not on Instagram: a backup song goes on")
check(ig_audio.configuration(None, r)["audio_id"] == c["audio_id"], "the same reel always gets the same backup song")
c2 = ig_audio.configuration(None, {"reel_id": "2026-12-02-breakdown-y", "series": "film-breakdown", "voiced": True})
check(c2 and c2["audio_volume"] == 25 and c2["video_volume"] == 100, "a reel with no pick gets a backup song, under the voice")
ig_audio.cfg = lambda: {"enabled": True, "series": "all", "backup": False}
try:
    ig_audio.configuration(None, r)
    check(False, "backup off: the missing song is refused")
except LookupError:
    check(True, "backup off: the missing song is refused (the reel keeps its own free music)")
check(ig_audio.choice({"series": "film-breakdown"}) is None, "backup off: no pick, no song")
ig_audio.cfg = lambda: {"enabled": True, "series": "all", "backup": True}
tmp.write_text(json.dumps({"ok": True, "songs": []}), encoding="utf-8")
try:
    ig_audio.configuration(None, r)
    check(False, "an empty list: refused")
except LookupError:
    check(True, "an empty song list: refused, the reel keeps its own free music")
ig_audio.OUT, ig_audio.cfg, ig_audio.pick, ig_audio.search = keep
from engine.settings import ENGINE
ia = ENGINE["music"]["ig_audio"]
check(ia.get("backup") is True and ia.get("voice_copy_always") is True and ia.get("series") == "all", "config: backup song on, every series")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
