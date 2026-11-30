"""No two breakdowns that feel the same (30 Nov audit): music of the last 7 days, the hero visual in a row, a look-alike scene,
the closing line, the angle of the day; refused while planning and only noted at Make. Plus the Drive library list and the
brief's lines. Run: python -m tests.test_variety   (no keys, no Drive)"""
import copy
import json
import sys
import tempfile
from pathlib import Path

from engine import brief, music_index, plancheck as PC

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


CARD = {"id": "film-breakdown", "hero_kinds": ["scene", "board", "climb", "track", "layers", "detail"],
        "angles": ["screenplay", "behind_the_scenes", "true_story"],
        "breakdown_variety": {"since": "2026-12-01", "window": 4, "music_days": 7, "hero_repeat_max": 2, "scene_overlap_max": 0.6,
                              "end_formulas": ["comment-la sollunga"], "end_formula_max": 1, "angle_per_day": True}}


def plan(rid, tracks=("a1",), hero="scene", icons=("person", "building"), ground="city", end="Unga favourite edhu? Comment-la sollunga.", angle="true_story"):
    screens = [{"kind": "title"}]
    screens.append({"kind": hero, "ground": ground, "props": [{"icon": i} for i in icons]} if hero == "scene" else {"kind": hero})
    screens.append({"kind": "end", "voice_tg": end})
    return {"id": rid, "series": "film-breakdown", "voice": {"on": True}, "lead": {"angle": angle},
            "music": {"sections": [{"track": t} for t in tracks]}, "screens": screens}


def run(p, history, pool):
    PC.series_plans = lambda sid, rid, days=None, n=None: [d for d in history if d["id"][:10] <= rid[:10] and d["id"] != rid
                                                           and (days is None or (days == 0 and d["id"][:10] == rid[:10]) or days > 0)][:n]
    PC.music_pool = lambda songs=True: pool
    E, W = [], []
    PC.check_breakdown_variety(p, CARD, p["id"], E, W)
    return E, W


def main():
    PC.mirror = lambda: {}
    pool = {k: "tension" for k in ("a1", "a2", "a3", "b1", "b2", "b3", "b4", "b5", "b6", "b7")}
    hist = [plan("2026-11-30-breakdown-x", tracks=("a1", "a2"), end="Idhu thaan. Comment-la sollunga.", angle="screenplay"),
            plan("2026-11-29-breakdown-y", tracks=("a3",), icons=("person", "cloud"), ground="floor", end="Yaarukku anuppuveenga?")]
    fresh = plan("2026-12-01-breakdown-new", tracks=("b1",), hero="board", end="Neenga gavanicheengala?", angle="behind_the_scenes")
    E, W = run(fresh, hist, pool)
    check(not E, "a breakdown with fresh music, another hero, its own ending and its own angle passes" + (f" ({E[:1]})" if E else ""))
    E, _ = run(plan("2026-12-01-breakdown-new", tracks=("a1",), hero="board", end="Pudhusaa?"), hist, pool)
    check(any("'a1' played in" in e and "b1" in e for e in E), "a track that played in the series this week is refused, with fresh ones named")
    E, _ = run(plan("2026-12-01-breakdown-new", tracks=("b1",), icons=("person", "flag"), end="Pudhusaa?"), hist, pool)
    check(any("hero visual was a 'scene' in the last 2" in e for e in E), "a third 'scene' hero in a row is refused")
    E, _ = run(plan("2026-12-01-breakdown-new", tracks=("b1",), hero="scene", icons=("person", "building"), end="Pudhusaa?"),
               hist[:1] + [plan("2026-11-29-breakdown-y", hero="detail")], pool)
    check(any("looks like the one in 2026-11-30-breakdown-x" in e for e in E), "a scene with the same ground and pictures as a recent one is refused")
    E, _ = run(plan("2026-12-01-breakdown-new", tracks=("b1",), hero="board"), hist, pool)
    check(any("comment-la sollunga" in e for e in E), "a closing formula used in the last breakdowns is refused")
    twin = plan("2026-12-01-breakdown-other", tracks=("b2",), hero="detail", end="Sari dhaana?", angle="true_story")
    E, _ = run(plan("2026-12-01-breakdown-new", tracks=("b1",), hero="board", end="Pudhusaa?", angle="true_story"), [twin] + hist, pool)
    check(any("already takes the 'true_story' angle today" in e for e in E), "two breakdowns of one day with the same angle: refused")
    PC.AT_MAKE = True
    E, W = run(plan("2026-12-01-breakdown-new", tracks=("a1",), icons=("person", "building")), hist, pool)
    PC.AT_MAKE = False
    check(not E and any("played in" in w for w in W), "at Make the same plan is only noted, never held")
    E, W = run(plan("2026-12-01-breakdown-new", tracks=("a1",), hero="board", end="Pudhusaa?"), hist, {"a1": "x", "a2": "x"})
    check(not E and any("played in" in w for w in W), "with too few fresh tracks the music rule only warns (fail soft)")
    E, _ = run(plan("2026-11-30-breakdown-old", tracks=("a1",)), hist, pool)
    check(not E, "plans before the rule's start date are not held")

    # the Drive library list: strongest tracks of each mood, keys a plan can name, songs and retired tracks left out
    tracks = [{"id": f"id{k}", "name": f"Track {k}-MassTamilan.io.mp3", "seconds": 120, "moods": {m: (k % 7 == i) * 0.9 + 0.01 * k
               for i, m in enumerate(music_index.MOODS)}, "best": [music_index.MOODS[k % 7]], "f": {"hook_s": 12.5}} for k in range(30)]
    tracks += [{"id": "song", "name": "song - song_x - X.mp3", "seconds": 200, "moods": {m: 1 for m in music_index.MOODS}},
               {"id": "old", "name": "Old.mp3", "seconds": 100, "retired": True, "moods": {m: 1 for m in music_index.MOODS}}]
    tmp = Path(tempfile.mkdtemp())
    real_root = music_index.__dict__.get("ROOT")
    import engine.settings as S
    keep_root, S.ROOT = S.ROOT, tmp
    try:
        out = music_index.library(tracks, per_mood=3)
    finally:
        S.ROOT = keep_root
    keys = [x["key"] for x in out]
    check(len(out) == 21 and all(k.startswith("lib_track_") for k in keys) and len(set(keys)) == len(keys), "the library list: 3 per mood, unique keys")
    check(not any(x["file"].startswith(("song", "Old")) for x in out) and out[0]["hook_at"] == 12.5 and "masstamilan" not in out[0]["title"].lower(),
          "songs and retired tracks are left out; the hook second and a clean title are kept")
    check(all("drive_id" not in x for x in out), "the public list names files, never their Drive numbers")

    # the Make job finds a track by its file name in the music folder (no Drive numbers in the repository)
    from engine import drive as D

    class FakeDrive:
        got = []

        def music_folder(self):
            return "M"

        def find_child(self, parent, name, mime=None):
            return None

        def children(self, fid):
            return [{"name": "The Story.mp3", "id": "abc"}]

        def download(self, fid, out):
            self.got.append(fid)
            open(out, "wb").write(b"x")
    keep_cache, keep_idx = D.MUSIC_CACHE, D.music_index
    D.MUSIC_CACHE = str(tmp / "cache")
    D.music_index = lambda: {"the_story": {"file": "The Story.mp3"}, "gone": {"file": "Nope.mp3"}}
    try:
        got, missing = D.sync_music(FakeDrive(), ["the_story", "gone"])
    finally:
        D.MUSIC_CACHE, D.music_index = keep_cache, keep_idx
    check(got == ["the_story"] and missing == ["gone"] and FakeDrive.got == ["abc"], "a track is fetched by its file name; a missing one is named, not fatal")
    lib_key = json.loads(Path("data/music/library.json").read_text(encoding="utf-8"))["tracks"][0]["key"]
    check(lib_key in PC._music_keys(), "the plan check accepts a library track (30 Nov: it refused every one)")
    pub = json.loads(Path("engine/music_index.json").read_text(encoding="utf-8"))
    check("folder_id" not in pub and all("drive_id" not in v and v.get("file") for v in pub["tracks"].values()), "engine/music_index.json holds names only")
    check((tmp / "data" / "music" / "library.json").exists(), "the list is saved as data/music/library.json")
    del real_root

    # the brief's lines
    PC.series_plans = lambda sid, rid, days=None, n=None: hist[:n] if n else hist
    lines = brief.variety_lately(dict(CARD, id="film-breakdown"), "2026-12-01")
    text = "\n".join(lines)
    check("refused): a1, a2, a3" in text and "Fresh music" in text, "the brief names the music of the last days and fresh tracks")
    check("Hero visual: the last 2 breakdowns were 'scene'" in text and "comment-la sollunga" in text, "the brief names the hero in a row and the closing line")
    src = Path("engine/make.py").read_text(encoding="utf-8")
    check("plancheck.AT_MAKE = True" in src, "the Make job checks plans in its never-hold mode")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
