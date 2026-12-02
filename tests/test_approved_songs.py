"""Only songs Harish approved, and only on a reel whose mood they fit (Harish, 2 Dec: "again a spoof song... songs that
don't even fit... never use spoofs, use hits that fit").
Run: python -m tests.test_approved_songs   (no keys, no Instagram)"""
import json
import sys
import tempfile
from pathlib import Path

from engine import ig_audio, plancheck

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


tmp = Path(tempfile.mkdtemp()) / "ig_trending.json"
tmp.write_text(json.dumps({"ok": True, "songs": [{"song": "Spoof", "id": "111", "title": "Spoof"},
                                                  {"song": "Mass Hit", "id": "222", "title": "Mass Hit"},
                                                  {"song": "Love Hit", "id": "333", "title": "Love Hit"}]}), encoding="utf-8")
keep = (ig_audio.OUT, ig_audio.cfg, ig_audio.pick, ig_audio.search)
ig_audio.OUT = tmp
C = {"enabled": True, "series": "all", "backup": True, "approved_only": True, "approved": ["222", "333"],
     "moods": {"222": ["mass", "rivalry"], "333": ["romance"]}, "blocked": ["111"]}
ig_audio.cfg = lambda: C
ig_audio.pick = lambda ig, song, film: {"id": "111", "title": "Spoof"}      # a title match finds a spoof upload
ig_audio.search = lambda ig, q=None, audio_type="music", limit=20: [{"id": "111"}]


def song(a, rid="2026-12-02-update-x"):
    try:
        c = ig_audio.configuration(None, {"reel_id": rid, "series": "movie-updates", "voiced": False, "ig_audio": a})
        return c and c["audio_id"]
    except LookupError:
        return None


check(song({"id": "222", "mood": "rivalry"}) == "222", "an approved song named by its id goes on")
check(song({"song": "Some Famous Song", "film": "X"}) is None, "a song named only by title is never matched (it could be a spoof)")
check(song({"search": "Some Famous Song"}) is None, "no search in Instagram's library either")
check(song({"id": "999", "song": "Unknown", "mood": "tense"}) is None, "an id Harish did not approve, no approved song fits: no song, our own music")
check(song({"id": "999", "song": "Unknown", "mood": "romance"}) == "333", "...unless an approved song fits the reel's mood")
check(song({"none": "nothing fits"}) is None and ig_audio.choice({"series": "movie-updates", "ig_audio": {"none": "x"}}) is None,
      "a plan that chose no song gets none")
check(ig_audio.choice({"series": "film-breakdown"}) is None, "no pick: no backup song (it might not fit the mood)")
lines = ig_audio.brief_lines()
check(any("222" in l and "mass" in l for l in lines) and not any("Spoof" in l for l in lines), "the brief lists only approved songs, with their moods")
ig_audio.OUT, ig_audio.cfg, ig_audio.pick, ig_audio.search = keep

# the plan check: approved id + a mood the song fits, or none
ia = plancheck.ENGINE["music"]["ig_audio"]
ok_id, ok_moods = next(iter(plancheck.song_moods().items()))
base = {"id": "2026-12-03-update-test", "series": "movie-updates", "screens": []}
E = plancheck.check_song(dict(base, ig_audio={"id": ok_id, "song": "x", "mood": ok_moods[0]}), "2026-12-03-update-test")
check(not E, "plan check: an approved song with a mood it fits passes")
E = plancheck.check_song(dict(base, ig_audio={"id": ok_id, "song": "x", "mood": "nonsense"}), "2026-12-03-update-test")
check(E and "mood" in E[0], "plan check: a mood the song does not fit is refused")
E = plancheck.check_song(dict(base, ig_audio={"song": "Don'u Don'u Don'u", "film": "Maari"}), "2026-12-03-update-test")
check(E, "plan check: a song by title only is refused")
E = plancheck.check_song(dict(base, ig_audio={"id": "25293677783624070", "song": "Don'u Don'u Don'u", "mood": "mass"}), "2026-12-03-update-test")
check(E, "plan check: the spoof is refused")
E = plancheck.check_song(dict(base, ig_audio={"none": "no approved song fits"}), "2026-12-03-update-test")
check(not E, "plan check: no song, with the reason, passes")
check(ia.get("approved_only") is True and "25293677783624070" in ia.get("blocked") and "30245449658409016" in ia.get("blocked"),
      "config: approved songs only; both spoofs blocked")
check(all(str(i) in (ia.get("moods") or {}) for i in ia.get("approved") or []), "config: every approved song says which moods it fits")

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
