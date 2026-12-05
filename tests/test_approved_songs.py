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
_real_dp = plancheck.day_plans
plancheck.day_plans = lambda rid, days=1: []          # no other plans: the variety rule is tested below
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

# the song log (Harish, 2 Dec: suggest more songs, let me approve, keep a log, keep them diverse)
rows = ig_audio.log_rows()
check(any(r["status"] == "approved" and r["id"] == "24561201036911060" for r in rows), "log: Pavazha Malli approved")
check(any(r["status"] == "blocked" and r["id"] == "26739005155780582" for r in rows), "log: Raga of Revenge blocked")
check("26739005155780582" in {str(v) for v in ia.get("blocked")} and "24561201036911060" in {str(v) for v in ia.get("approved")},
      "config matches the log")
keep_rows = ig_audio.log_rows
ig_audio.log_rows = lambda: rows + [{"id": "555", "song": "New Hit", "film": "F", "moods": "sad|emotional", "status": "to_hear"},
                                    {"id": "26739005155780582", "song": "Raga of Revenge", "status": "to_hear"}]
waiting = [x["id"] for x in ig_audio.to_hear()]
check(waiting == ["555"], "suggestions wait for his yes; a blocked or approved song is never suggested again")
ig_audio.log_rows = keep_rows
check("emotional" in ig_audio.uncovered_moods() and "tense" not in ig_audio.uncovered_moods(), "suggestions start with moods no song covers (3 Dec: tense is covered now, emotional is not)")
plancheck.day_plans = lambda rid, days=1: [{"id": "2026-12-02-update-y", "ig_audio": {"id": "27243064078706294"}}]
E = plancheck.check_song(dict(base, ig_audio={"id": "27243064078706294", "song": "Pesamale", "mood": "romance"}), "2026-12-03-update-test")
check(E and "variety" in E[0], "yesterday's song is refused when another approved song fits the mood")
E = plancheck.check_song(dict(base, ig_audio={"id": "24561201036911060", "song": "Pavazha Malli", "mood": "soft"}), "2026-12-03-update-test")
check(not E, "a song that did not play yesterday passes")
plancheck.day_plans = _real_dp

# Harish, 5 Dec: Monica (a song with singing) went under the Rajini voiceover. A reel that speaks takes only an
# instrumental song; the Post run drops a sung one even when a plan names it.
sung, bgm = "1248636753214119", "415355463357631"
check((ig_audio.choice({"series": "movie-updates", "voiced": True, "ig_audio": {"id": sung, "mood": "fun"}}) or {}).get("id") != sung,
      "a sung song is never attached to a reel that speaks")
check((ig_audio.choice({"series": "movie-updates", "voiced": True, "ig_audio": {"id": bgm, "mood": "tense"}}) or {}).get("id") == bgm,
      "an instrumental song may go under the voice")
check((ig_audio.choice({"series": "movie-updates", "voiced": False, "ig_audio": {"id": sung, "mood": "fun"}}) or {}).get("id") == sung,
      "a music-only reel keeps its sung song")
check((ig_audio.choice({"series": "movie-updates", "voice": {"on": True}, "ig_audio": {"id": sung}}) or {}).get("id") != sung,
      "a plan with its voice on counts as speaking")
pl = {"id": "2026-12-06-update-x", "series": "movie-updates", "voice": {"on": True}, "ig_audio": {"id": sung, "mood": "fun"}}
_out = ig_audio.OUT
import tempfile as _tf
_t = Path(_tf.mkdtemp()) / "ig.json"
_t.write_text(json.dumps({"ok": True, "beds": [{"id": "900", "title": "Monica flute cover", "song": "Monica", "kind": "cover"},
                                               {"id": "901", "title": "Hukum instrumental", "song": "Hukum", "kind": "cover"},
                                               {"id": "902", "title": "Trap beat", "song": "", "kind": "beat"}]}), encoding="utf-8")
ig_audio.OUT = _t
b = ig_audio.choice({"reel_id": "r1", "series": "movie-updates", "voiced": True, "ig_audio": {"id": sung, "song": "Monica", "mood": "fun"}})
check(b and b["id"] == "900", "a reel that speaks gets its own song's instrumental cover, not the singing")
b = ig_audio.choice({"reel_id": "r1", "series": "film-breakdown", "voiced": True, "ig_audio": {"none": "x"}})
check(b and b["id"] in ("900", "901"), "a speaking reel with no song still gets a Tamil cover as its beat")
check(ig_audio.choice({"reel_id": "r1", "series": "movie-updates", "voiced": False, "ig_audio": {"none": "x"}}) is None,
      "a music-only reel that chose no song keeps our own music")
check(ig_audio.is_bed({"title": "Monica - Flute Cover", "ms": 30000}, "Monica") and not ig_audio.is_bed({"title": "Monica female version cover", "ms": 30000}, "Monica")
      and not ig_audio.is_bed({"title": "Monica", "ms": 30000}, "Monica"), "a bed names an instrument and never singing")
check(not ig_audio.is_bed({"title": "Monica J - Piano man", "ms": 60000}, "Monica (Coolie)")
      and ig_audio.is_bed({"title": "Monica flute cover | Coolie", "ms": 60000}, "Monica (Coolie)"), "a song with a person's name counts only with its film")
ig_audio.OUT = _out

print("all passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
