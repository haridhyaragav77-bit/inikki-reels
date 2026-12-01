"""Our own music only (Harish, 30 Nov; AGENT.md 5.4). Film songs from the trending list got Instagram's copyright matches
and the "unoriginal content" label, so with config `music.own_only` a reel plays our own background-music library: the
approved tracks (engine/music_index.json) and the Drive library's strongest tracks (data/music/library.json).

A plan that still names a trending song (a bank plan made before the switch, or a slip) is not refused at Make: the song
is swapped for a library track of the same mood, started on its strongest part (`hook_at`), so the music still opens on
its loudest, catchiest moment and the cuts still land on its beats (engine/render/audio.py reads the beats of whatever
plays). The pick is seeded by the reel id: the same plan always gets the same track (CLAUDE.md rule 2)."""
import hashlib
import json

from .settings import ENGINE, ROOT


def own_only():
    return bool((ENGINE.get("music") or {}).get("own_only", False))


def _tracks(name):
    try:
        return json.loads((ROOT / "data" / "music" / name).read_text(encoding="utf-8")).get("tracks", [])
    except (OSError, ValueError):
        return []


def trending_keys():
    return {t["key"] for t in _tracks("trending.json") if t.get("key")}


def _approved():
    try:
        return json.loads((ROOT / "engine" / "music_index.json").read_text(encoding="utf-8"))["tracks"]
    except (OSError, ValueError, KeyError):
        return {}


def stand_in(key, rid, avoid=()):
    """A library track for trending song `key`: same mood first, then any library track; (track key, from second)."""
    song = next((t for t in _tracks("trending.json") if t.get("key") == key), {})
    moods = set(song.get("best") or [])
    lib = [t for t in _tracks("library.json") if t.get("key") and t["key"] not in avoid]
    same = [t for t in lib if moods & set(t.get("best") or [])]
    for pool in (same, lib):
        if pool:
            t = sorted(pool, key=lambda t: hashlib.sha1(f"{rid}|{key}|{t['key']}".encode()).hexdigest())[0]
            return t["key"], float(t.get("hook_at") or 0)
    keys = sorted((k for k in _approved() if k not in avoid), key=lambda k: hashlib.sha1(f"{rid}|{key}|{k}".encode()).hexdigest())
    return (keys[0], 0.0) if keys else (None, 0.0)


def swap(plan):
    """Replace every trending song in the plan's music with our own track (in place). Returns [(old, new)]."""
    if not own_only():
        return licensed(plan)
    songs = trending_keys()
    secs = (plan.get("music") or {}).get("sections") or []
    rid = plan.get("reel_id") or plan.get("id") or ""
    used = {s.get("track") for s in secs}
    out = []
    first = next((s.get("track") for s in secs if s.get("track") in songs), None)
    if first and not plan.get("ig_audio"):
        try:                                    # the planned song goes on the post from Instagram itself (engine/ig_audio.py)
            from . import ig_audio
            if ig_audio.enabled() and ig_audio.for_series(plan.get("series")):
                t = next(x for x in _tracks("trending.json") if x.get("key") == first)
                name, _, rest = str(t.get("title") or "").partition(" (")
                plan["ig_audio"] = {"song": name, "film": str(t.get("film") or rest.rstrip(")")), "from_plan": first}
        except Exception:
            pass
    for sec in secs:
        old = sec.get("track")
        if old in songs:
            new, frm = stand_in(old, rid, used)
            if new:
                sec["track"], sec["from"] = new, frm
                used.add(new)
                out.append((old, new))
    return out + licensed(plan)


# Licensed music only (Harish, 1 Dec; AGENT.md 5.4). The 30 Nov "own" library turned out to be film background scores
# (file names from a film-music download site), and Instagram matched them ("May contain Sai Abhyankkar · OG Aadhiyaman")
# and flagged the page as not original. With `music.licensed_only` a track plays only when it is marked free to use: a
# file in Drive `music/<free_folder>/` (tagged licence "free" by the music job), or a music_index.json entry with
# `"licence": "free"`. Anything else is never mixed into a reel; the reel gets Instagram's own song at upload instead,
# or no music (a voiced reel) and is held when it would be silent (a music-only reel).
def licensed_only():
    return bool((ENGINE.get("music") or {}).get("licensed_only", False))


def free_keys():
    keys = {t["key"] for t in _tracks("library.json") if t.get("key") and t.get("licence") == "free"}
    keys |= {k for k, t in _approved().items() if isinstance(t, dict) and t.get("licence") == "free"}
    return keys


def allowed(key):
    """True when this track may be mixed into a reel."""
    return bool(key) and (not licensed_only() or key in free_keys())


def free_stand_in(key, rid, avoid=()):
    """A free track instead of `key` (same mood first), chosen by the reel id; (track key, from second) or (None, 0)."""
    lib = [t for t in _tracks("library.json") if t.get("key") in free_keys() and t["key"] not in avoid]
    lib += [{"key": k, "best": [], "mood": t.get("mood"), "hook_at": 0} for k, t in _approved().items()      # our own tracks (1 Dec)
            if isinstance(t, dict) and t.get("licence") == "free" and k not in avoid]
    old = next((t for t in _tracks("library.json") + _tracks("trending.json") if t.get("key") == key), {})
    moods = set(old.get("best") or [])
    same = [t for t in lib if moods & set(t.get("best") or [])]
    for pool in (same, lib):
        if pool:
            t = sorted(pool, key=lambda t: hashlib.sha1(f"{rid}|{key}|{t['key']}".encode()).hexdigest())[0]
            return t["key"], float(t.get("hook_at") or 0)
    return None, 0.0


def licensed(plan):
    """Replace or drop every track that is not free to use (in place). Returns [(old, new or None)]."""
    if not licensed_only():
        return []
    secs = (plan.get("music") or {}).get("sections") or []
    rid = plan.get("reel_id") or plan.get("id") or ""
    used = {s.get("track") for s in secs if allowed(s.get("track"))}
    out = []
    for sec in secs:
        old = sec.get("track")
        if old and not allowed(old):
            new, frm = free_stand_in(old, rid, used)
            sec["track"], sec["from"] = new, frm
            if new:
                used.add(new)
            out.append((old, new))
    return out
