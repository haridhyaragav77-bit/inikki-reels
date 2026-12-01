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
    check(len(sw) >= 1 and new["track"] not in songs, "a film song in a plan is swapped for our own track")
    again = {"reel_id": "2026-12-01-update-x", "music": {"sections": [{"track": songs[0], "screen": 0}, {"track": "the_story", "screen": 2}]}}
    own_music.swap(again)
    check(again["music"]["sections"][0] == new, "the same plan always gets the same track, from its strongest part")
    import json
    from pathlib import Path
    from engine import plancheck as PC
    real = json.loads(Path("plans/2026-11-30/2026-11-30-update-om-second-sunday.json").read_text(encoding="utf-8"))
    real["music"]["sections"][0]["track"] = songs[0]
    real["series"] = "film-breakdown"          # updates may name one (it becomes their Instagram song); others may not
    from engine.settings import ENGINE
    igc = ENGINE["music"]["ig_audio"]
    keep_ser, igc["series"] = igc.get("series"), ["movie-updates"]    # since 1 Dec every series may; this checks the rule itself
    PC.AT_MAKE = False
    errs, _ = PC.check(real)
    check(any("Film songs are off" in e for e in errs), "the plan check refuses a film song while planning (outside movie updates)")
    PC.AT_MAKE = True
    errs, warns = PC.check(real)
    check(not any("Film songs are off" in e for e in errs) and any("Film songs are off" in w for w in warns),
          "at Make a film song is only noted (it is swapped), never holds the reel")
    PC.AT_MAKE = False
    igc["series"] = keep_ser

# --- Instagram's own song on a Trial Reel (Harish, 30 Nov: "trendy music, like I would post manually")
from engine import ig_audio


class MusicIG(IG):
    def __init__(s, refuse=False):
        super().__init__(0); s.refuse = refuse; s.urls = []
    def create_reel_from_url(s, url, cap, thumb_offset_ms=None, trial=None, audio=None):
        s.urls.append((url.split("id=")[1].split("&")[0], audio))
        if audio and s.refuse:
            raise InstagramError("Audio not available for this account (code 100)")
        return "c%d" % len(s.urls)


keep_cfg = ig_audio.cfg
keep_post_cfg = post._post_cfg                     # Trial Reels are off in config since 1 Dec; these checks test them on
post._post_cfg = lambda: {"trial_reels": {"enabled": True, "series": "all"}}
ig_audio.cfg = lambda: {"enabled": True, "series": ["movie-updates"], "voiced": {"audio_volume": 25, "video_volume": 100}, "music_only": {"audio_volume": 100, "video_volume": 40}}
song = {"reel_id": "s1", "series": "movie-updates", "drive_reel": "OWN", "drive_reel_voice": "VOICE", "caption": "c", "voiced": True,
        "ig_audio": {"id": "777", "title": "Veezha Veera", "why": "bold"}}
d, ig = Drive(), MusicIG()
with contextlib.ExitStack() as st:
    cid, tr = post.create(ig, "x.mp4", song, d, st)
check(ig.urls == [("VOICE", {"audio_id": "777", "audio_volume": 25, "video_volume": 100})] and post.IG_MUSIC.get("s1"),
      "a picked song goes on the voice-only copy as a Trial Reel, the voice leading")
d, ig = Drive(), MusicIG(refuse=True)
with contextlib.ExitStack() as st:
    post.create(ig, "x.mp4", song, d, st)
check([u for u, _ in ig.urls] == ["VOICE", "OWN"] and ig.urls[1][1] is None and not post.IG_MUSIC.get("s1"),
      "Instagram refuses the song: the same Trial Reel goes up with our own music")
d, ig = Drive(), MusicIG()
with contextlib.ExitStack() as st:
    post.create(ig, "x.mp4", {k: v for k, v in song.items() if k != "drive_reel_voice"}, d, st)
check(ig.urls == [("OWN", None)], "no voice-only copy: our own music, no song")
c = ig_audio.configuration(None, dict(song, voiced=False))
check(c == {"audio_id": "777", "audio_volume": 100, "video_volume": 40}, "a music-only reel: the song leads")
n = ig_audio.norm({"id": 5, "title": "Monica", "display_artist": "Anirudh", "duration_in_ms": 30000})
check(n["id"] == "5" and n["artist"] == "Anirudh" and n["ms"] == 30000, "Meta's track fields are read loosely")
check(ig_audio.choice(dict(song, series="film-breakdown")) is None, "a breakdown keeps our own music (updates only, Harish 30 Nov)")
check(ig_audio._song_words({"music": "song_god_mode", "series": "movie-updates"}) in (None, "God Mode Karuppu"),
      "the test post finds the update's own film song in Instagram's library by its name and film")
ig_audio.cfg = lambda: {"enabled": False}
check(ig_audio.choice(song) is None, "switched off: no song is attached")
ig_audio.cfg = keep_cfg

# --- the film's own song among Instagram's original sounds (tested live 30 Nov)
ig_audio.cfg = lambda: {"enabled": True, "series": ["movie-updates"], "min_score": 4}
rows = [{"id": "1", "title": "Veezha Veera by Chandrasekhar", "ms": 55000, "type": "original_sound"},
        {"id": "2", "title": "Veezha Veera (From \"O.M: Operation Mole\")", "ms": 26000, "type": "original_sound"},
        {"id": "3", "title": "Veezha Veera Remix", "ms": 40000, "type": "original_sound"}]
keep_search = ig_audio.search
ig_audio.search = lambda ig, q=None, audio_type="music", limit=20: [dict(x, user="u", artist=None, trending=None, page=None) for x in rows] if audio_type == "original_sound" else []
check(ig_audio.pick(None, "Veezha Veera", "O.M: Operation Mole")["id"] == "2", "the film's own song is picked, not a cover or a remix")
c = ig_audio.configuration(None, {"series": "movie-updates", "voiced": False, "ig_audio": {"song": "Veezha Veera", "film": "O.M: Operation Mole"}})
check(c and c["audio_id"] == "2" and c["audio_volume"] == 100, "a plan's song and film become Instagram's audio at posting")
rows[:] = rows[:1]
try:
    ig_audio.configuration(None, {"series": "movie-updates", "ig_audio": {"song": "Veezha Veera", "film": "O.M: Operation Mole"}})
    check(False, "only a cover on Instagram: not used")
except LookupError:
    check(True, "only a cover on Instagram: not used (the reel keeps our own music)")
ig_audio.search = keep_search
songs = sorted(own_music.trending_keys())
if songs:
    keep_on = own_music.own_only
    own_music.own_only = lambda: True
    up = {"reel_id": "u1", "series": "movie-updates", "music": {"sections": [{"track": songs[0], "screen": 0}]}}
    own_music.swap(up)
    check((up.get("ig_audio") or {}).get("song") and up["music"]["sections"][0]["track"] not in songs,
          "an update's planned film song becomes its Instagram song; the file gets our own music")
    bd = {"reel_id": "b1", "series": "film-breakdown", "music": {"sections": [{"track": songs[0], "screen": 0}]}}
    own_music.swap(bd)
    check(not bd.get("ig_audio"), "a breakdown gets no Instagram song")
    own_music.own_only = keep_on
ig_audio.cfg = keep_cfg

# --- Instagram's daily Trial Reel cap and the block memory (30 Nov: 8 in 16 hours, then refused)
import datetime as dt
now = post.status.now()


class Led:
    def __init__(s, rows): s.rows = rows
    def reels(s, *st): return [x for x in s.rows if not st or x.get("state") in st]


class BlockDrive:
    def __init__(s, blk=None): s.blk, s.saved = blk, None
    def read_json(s, folder, name, default=None): return s.blk
    def write_json(s, folder, name, obj): s.saved = obj


keep_pc = post._post_cfg
post._post_cfg = lambda: {"trial_reels": {"enabled": True, "series": "all", "max_per_day": 5, "block_hours": 3}}
four = [{"state": "posted", "trial_used": True, "posted_at": (now - dt.timedelta(hours=h)).isoformat()} for h in (1, 3, 5, 7)]
check(post.trial_room(None, Led(four), now)[0], "4 Trial Reels in 24 hours: the next is a Trial Reel")
five = four + [{"state": "posted", "trial_used": True, "posted_at": (now - dt.timedelta(hours=9)).isoformat()}]
check(not post.trial_room(None, Led(five), now)[0], "5 in 24 hours: the next posts normally (Instagram's daily cap)")
old = four + [{"state": "posted", "trial_used": True, "posted_at": (now - dt.timedelta(hours=30)).isoformat()}]
check(post.trial_room(None, Led(old), now)[0], "a Trial Reel older than 24 hours does not count")
bd = BlockDrive()
post.trial_blocked(bd, "unexpected error")
check(bd.saved and not post.trial_room(BlockDrive(bd.saved), Led([]), now)[0], "after a refusal: normal posts at once, no 4-minute retries")
check(post.trial_room(BlockDrive(bd.saved), Led([]), now + dt.timedelta(hours=3, minutes=1))[0], "3 hours later Trial Reels are tried again")
post._post_cfg = keep_pc

ig_audio.cfg = lambda: {"enabled": True, "series": ["movie-updates"]}
d, ig = Drive(), MusicIG()
with contextlib.ExitStack() as st:
    cid, tr = post.create(ig, "x.mp4", dict(song, trial=False), d, st)
check(tr is None and ig.urls and ig.urls[0][0] == "VOICE" and ig.urls[0][1]["audio_id"] == "777",
      "a normal reel (over the cap) still gets the update's song from Instagram")
ig_audio.cfg = keep_cfg

post._post_cfg = keep_post_cfg
sys.exit(1 if failed else 0)
