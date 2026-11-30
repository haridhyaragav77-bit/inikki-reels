"""Instagram's own music on a reel, the way a reel posted by hand gets it (Harish, 30 Nov; AGENT.md 5.4).

A song baked into the video file is matched by Instagram's copyright check and the reel gets the "unoriginal" label. A song
from Instagram's licensed library, attached when the reel is uploaded (Meta's Instagram Audio API, 2026), is what the app
adds when a person posts by hand: licensed, shown as the reel's audio, and it can ride the song's trend.

  refresh: Instagram's trending music now, plus each song the Weekly run listed (niches/<niche>/knowledge/trending_songs.yaml)
           found in Instagram's library, written to data/music/ig_trending.json for the brief. The Plan run picks one per reel
           by mood (plan field "ig_audio": {"id", "title", "why"}, or {"search": "words"} that the Post run looks up).
  Post:    the reel goes up as a Trial Reel from its voice-only copy (no music of ours), with the picked song attached.
           Refused (the token's login type, a track not licensed here, any error): the same reel with our own music, as before.

Unknowns kept soft: Meta documents no start second for the song (Instagram plays its own highlight), and the Audio API may
need the Facebook-Login kind of token. Every call fails soft; the result of the last check is in ig_trending.json ("ok", "error").
    python -m engine.ig_audio --refresh        (needs IG_ACCESS_TOKEN, IG_USER_ID; posts nothing)
    python -m engine.ig_audio --search "words"
"""
import argparse
import datetime as dt
import json
import sys

from .settings import ENGINE, ROOT, load_yaml, niche_dir

OUT = ROOT / "data" / "music" / "ig_trending.json"


def cfg():
    return (ENGINE.get("music") or {}).get("ig_audio") or {}


def enabled():
    return bool(cfg().get("enabled", False))


def _first(x, *keys):
    for k in keys:
        v = x.get(k)
        if v not in (None, "", [], {}):
            return v
    return None


def norm(x):
    """One track from Meta's answer, field names read loosely (Meta's response fields are not fixed in its docs)."""
    art = _first(x, "artist", "display_artist", "artist_name", "owner_name", "owner")
    if isinstance(art, dict):
        art = _first(art, "name", "username")
    dur = _first(x, "duration_in_ms", "duration_ms", "duration")
    return {"id": str(_first(x, "id", "audio_id", "audio_asset_id") or ""), "title": _first(x, "title", "song_name", "name", "display_title"),
            "artist": art, "ms": dur, "trending": _first(x, "is_trending", "trending")}


def search(ig, query=None, audio_type="music", limit=20):
    """Instagram's licensed music (GET /ig_audio); with no words, what is trending now."""
    from .instagram import TRIAL_VERSION
    params = {"audio_type": audio_type, "user_id": ig.user_id}
    if query:
        params["search_query"] = query
    j = ig.get_v(cfg().get("api_version") or TRIAL_VERSION, "ig_audio", **params)
    rows = j.get("data") if isinstance(j, dict) else j
    out = [norm(x) for x in (rows or []) if isinstance(x, dict)]
    return [t for t in out if t["id"]][:limit]


def refresh():
    from .instagram import Instagram
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    res = {"updated": now, "ok": False, "note": "Instagram's own licensed music (engine/ig_audio.py). Plans pick by mood: "
           "\"ig_audio\": {\"id\", \"title\", \"why\"}. Posted with the reel, never baked into the file.", "trending": [], "songs": []}
    try:
        ig = Instagram()
        res["route"] = ig.route
        res["trending"] = search(ig, limit=int(cfg().get("trending_max", 25)))
        try:
            listed = (load_yaml(niche_dir() / "knowledge" / "trending_songs.yaml") or {}).get("songs") or []
        except Exception:
            listed = []
        for s in listed[: int(cfg().get("songs_max", 12))]:
            words = " ".join(str(s.get(k) or "") for k in ("song", "film")).strip()
            try:
                hit = search(ig, words, limit=1)
            except Exception as e:
                hit, s = [], dict(s, error=str(e)[:120])
            res["songs"].append({"song": s.get("song"), "film": s.get("film"), "why": s.get("why"), "search": words,
                                 **({"id": hit[0]["id"], "title": hit[0]["title"], "artist": hit[0]["artist"]} if hit else {"found": False})})
        res["ok"] = True
    except Exception as e:
        res["error"] = str(e)[:300]
        print("Instagram's music could not be read (reels keep our own music):", res["error"], file=sys.stderr)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Instagram music: ok={res['ok']}, {len(res['trending'])} trending, "
          f"{sum(1 for s in res['songs'] if s.get('id'))}/{len(res['songs'])} listed songs found")
    return res


def brief_lines(limit=15):
    """For the Plan run: the songs it may attach, with their Instagram ids."""
    if not enabled():
        return []
    try:
        d = json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ["- No list yet: name a song with \"ig_audio\": {\"search\": \"<song> <film>\"}; the Post run finds it."]
    if not d.get("ok"):
        return [f"- Instagram's music could not be read on {d.get('updated')} ({str(d.get('error'))[:120]}). "
                "Still name one (\"search\"): if it is refused at posting, the reel keeps its own music."]
    L = [f"- {s['song']} ({s.get('film') or ''}) · id {s['id']} · {s.get('why') or ''}" for s in d.get("songs", []) if s.get("id")]
    L += [f"- {t.get('title')} · {t.get('artist') or ''} · id {t['id']} · trending on Instagram" for t in d.get("trending", [])]
    return L[:limit] or ["- The list is empty: name one with \"search\"."]


def choice(r):
    """The plan's pick for this reel, or None."""
    if not enabled():
        return None
    a = r.get("ig_audio")
    if isinstance(a, str):
        a = {"search": a}
    return a if isinstance(a, dict) and (a.get("id") or a.get("search")) else None


def configuration(ig, r):
    """Instagram's audio_configuration for this reel, or None (no pick, or the song was not found)."""
    a = choice(r)
    if not a:
        return None
    aid = a.get("id")
    if not aid:
        hit = search(ig, a["search"], limit=1)
        if not hit:
            raise LookupError(f"no song for '{a['search']}' in Instagram's library")
        aid = hit[0]["id"]
    c = cfg()
    voiced = bool(r.get("voiced", True))
    vol = c.get("voiced" if voiced else "music_only") or {}
    return {"audio_id": str(aid), "audio_volume": int(vol.get("audio_volume", 25 if voiced else 100)),
            "video_volume": int(vol.get("video_volume", 100 if voiced else 40))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--search")
    a = ap.parse_args()
    if a.search:
        from .instagram import Instagram
        for t in search(Instagram(), a.search):
            print(json.dumps(t, ensure_ascii=False))
    else:
        refresh()


if __name__ == "__main__":
    main()
