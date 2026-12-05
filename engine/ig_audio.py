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
            "artist": art, "ms": dur, "trending": _first(x, "is_trending", "trending"), "type": x.get("audio_type"),
            "user": x.get("ig_username"), "page": x.get("on_platform_audio_preview_link")}


def search(ig, query=None, audio_type="music", limit=20):
    """Instagram's licensed music (GET /ig_audio); with no words, what is trending now."""
    from .instagram import TRIAL_VERSION
    params = {"audio_type": audio_type, "user_id": ig.user_id}
    if query:
        params["search_query"] = query
    j = ig.get_v(cfg().get("api_version") or TRIAL_VERSION, "ig_audio", **params)
    rows = (j.get("data") or j.get("audio")) if isinstance(j, dict) else j   # Meta answers under "audio" (30 Nov)
    out = [norm(x) for x in (rows or []) if isinstance(x, dict)]
    return [t for t in out if t["id"]][:limit]


def diagnose(ig):
    """What Instagram answers, raw and short (no token), for the log: why a list can come back empty."""
    from .instagram import TRIAL_VERSION
    out = {"route": ig.route}
    try:
        me = ig.get("me", fields="id,username,account_type" if ig.route == "instagram_login" else "id,name")
        out["account_type"] = me.get("account_type")
    except Exception as e:
        out["account_type"] = f"? {str(e)[:80]}"
    for w in cfg().get("probe_words", ["Tamil", "Anirudh", "Kuthu", "Tamil mass BGM", "Kollywood"]):
        try:
            out[f"search '{w}'"] = [f"{t.get('title')} · {t.get('artist')}"[:60] for t in search(ig, w, limit=8)]
        except Exception as e:
            out[f"search '{w}'"] = f"error: {str(e)[:120]}"
    for label, params in (("music trending", {"audio_type": "music"}), ("music 'Monica'", {"audio_type": "music", "search_query": "Monica"}),
                          ("original sound", {"audio_type": "original_sound"}), ("no type", {})):
        try:
            j = ig.get_v(cfg().get("api_version") or TRIAL_VERSION, "ig_audio", user_id=ig.user_id, **params)
            rows = (j.get("data") or j.get("audio")) if isinstance(j, dict) else j   # Meta answers under "audio" (30 Nov)
            out[label] = {"keys": sorted(j)[:8] if isinstance(j, dict) else type(j).__name__, "rows": len(rows or []),
                          "first": json.dumps((rows or [None])[0], ensure_ascii=False)[:500],
                          "titles": [str(_first(x, "title", "song_name", "name", "display_title"))[:40] for x in (rows or [])[:10] if isinstance(x, dict)]}
        except Exception as e:
            out[label] = f"error: {str(e)[:200]}"
    return out


def refresh():
    from .instagram import Instagram
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    res = {"updated": now, "ok": False, "note": "Instagram's own licensed music (engine/ig_audio.py). Plans pick by mood: "
           "\"ig_audio\": {\"id\", \"title\", \"why\"}. Posted with the reel, never baked into the file.", "trending": [], "songs": []}
    try:
        ig = Instagram()
        res["route"] = ig.route
        res["diagnose"] = diagnose(ig)
        print("Instagram music check:", json.dumps(res["diagnose"], ensure_ascii=False))
        res["trending"] = search(ig, limit=int(cfg().get("trending_max", 25)))
        try:
            listed = (load_yaml(niche_dir() / "knowledge" / "trending_songs.yaml") or {}).get("songs") or []
        except Exception:
            listed = []
        for s in listed[: int(cfg().get("songs_max", 12))]:
            words = " ".join(str(s.get(k) or "") for k in ("song", "film")).strip()
            try:
                got = pick(ig, str(s.get("song") or ""), str(s.get("film") or ""))
                hit = [got] if got else []
            except Exception as e:
                hit, s = [], dict(s, error=str(e)[:120])
            res["songs"].append({"song": s.get("song"), "film": s.get("film"), "why": s.get("why"), "search": words,
                                 **({"id": hit[0]["id"], "title": hit[0]["title"], "artist": hit[0]["artist"] or hit[0].get("user")} if hit else {"found": False})})
        try:
            res["beds"] = beds(ig)
        except Exception as e:
            print("beds not read:", str(e)[:160], file=sys.stderr)
        try:
            candidates(ig)
        except Exception as e:
            print("song candidates not read:", str(e)[:160], file=sys.stderr)
        res["ok"] = True
    except Exception as e:
        res["error"] = str(e)[:300]
        print("Instagram's music could not be read (reels keep our own music):", res["error"], file=sys.stderr)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Instagram music: ok={res['ok']}, {len(res['trending'])} trending, "
          f"{sum(1 for s in res['songs'] if s.get('id'))}/{len(res['songs'])} listed songs found")
    return res


def candidates(ig, top=3):
    """Songs for Harish to hear (Workshop, 3 Dec: "I need to hear exactly what you would attach, a cover can be bad"):
    for every song in knowledge/song_candidates.yaml, the top Instagram audios by match score, each with its link.
    Written to data/music/song_candidates.json; nothing is attached or approved here."""
    try:
        listed = (load_yaml(niche_dir() / "knowledge" / "song_candidates.yaml") or {}).get("songs") or []
    except Exception:
        listed = []
    if not listed:
        return []
    out = []
    for s in listed:
        song, film = str(s.get("song") or ""), str(s.get("film") or "")
        min_s, versions = int(s.get("min_seconds") or 0), bool(s.get("versions"))
        try:
            rows = find_tamil(ig, song, film)
            for q in s.get("queries") or []:             # extra searches (Harish, 3 Dec: DJ remixes, instrumentals are fine)
                for kind in ("original_sound", "music"):
                    for t in search(ig, q, audio_type=kind, limit=8):
                        if t["id"] not in {r["id"] for r in rows}:
                            rows.append(dict(t, query=q))
        except Exception as e:
            rows = []
            print(f"  {song}: error {str(e)[:120]}")
        sc = lambda t: score(t, song, film) + (4 if versions and any(w in str(t.get("title") or "").lower() for w in VERSION_OK)
                                                and not any(w in str(t.get("title") or "").lower() for w in NEVER_OK) else 0)
        rows = sorted([t for t in rows if (t.get("ms") or 0) >= min_s * 1000], key=lambda t: (-sc(t), -(t.get("ms") or 0)))
        out.append({"song": song, "film": film, "moods": s.get("moods") or [], "options": [
            {"id": t["id"], "title": t.get("title"), "by": t.get("user") or t.get("artist"), "type": t.get("type"),
             "seconds": (t.get("ms") or 0) // 1000, "score": sc(t),
             "link": f"https://www.instagram.com/reels/audio/{t['id']}/"} for t in rows[:top]]})
        print(f"  {song} ({film}): {len(rows)} found, top: " + " | ".join(f"{o['title']} @{o['by']}" for o in out[-1]["options"]))
    p = ROOT / "data" / "music" / "song_candidates.json"
    p.write_text(json.dumps({"updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "songs": out},
                            ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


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
    liked = {str(v) for v in cfg().get("approved") or []}
    if only():                                    # Harish, 2 Dec: only the songs he approved, each for the moods it fits
        moods = moods_of()
        names = {str(r.get("id")): r for r in log_rows() if r.get("id")}
        names.update({str(s.get("id")): s for s in d.get("songs", []) if s.get("id")})
        secs = {str(k): v for k, v in (cfg().get("seconds") or {}).items()}
        L = [f"- id {i} · {(names.get(i) or {}).get('song') or 'approved song'} ({(names.get(i) or {}).get('film') or ''}) · fits: "
             f"{', '.join(moods.get(i) or []) or 'no mood set: do not use'}"
             + (f" · {secs[i]} s (a music-only reel no longer than this)" if i in secs else "") for i in sorted(liked)]
        L.append("- Write \"ig_audio\": {\"id\": \"<id>\", \"song\": \"<name>\", \"mood\": \"<the reel's mood>\"}; the mood must be one the song fits. "
                 "No approved song fits the reel, or it already plays today: {\"none\": \"why\"} (the reel keeps our own music). "
                 "Never any other song, not even a famous one: Instagram's uploads of film songs are often spoofs.")
        wait = [f"{x.get('song')}" for x in to_hear()]
        if wait:
            L.append("- Waiting for Harish's yes, never used until then: " + ", ".join(wait) + ".")
        L.append(f"- Suggest (Refresh run, up to {cfg().get('suggest_per_day', 3)} a day): new hit songs for Harish to hear, added to "
                 f"{cfg().get('song_log') or 'the song log'} as rows with status to_hear (date, Instagram id from the list above, song, "
                 "film, the moods it fits joined by |, note). Only the official upload of a real hit, never a spoof or a cover, never "
                 "one already in the log. Moods no approved song fits yet come first: "
                 + (", ".join(uncovered_moods()) or "none") + ".")
        return L
    L = [f"- {s['song']} ({s.get('film') or ''}) · on Instagram as '{s.get('title')}' · {s.get('why') or ''}"
         + (" · HARISH LIKES IT" if str(s["id"]) in liked else "")
         for s in d.get("songs", []) if s.get("id") and str(s["id"]) not in blocked()]
    return L[:limit] or ["- The list is empty: name one with \"search\"."]


def only():
    """Harish, 2 Dec: only songs he heard and approved go on a reel (music.ig_audio.approved_only)."""
    return bool(cfg().get("approved_only"))


def moods_of():
    """{song id: [moods it fits]} for the approved songs (music.ig_audio.moods)."""
    return {str(k): [str(m) for m in v or []] for k, v in (cfg().get("moods") or {}).items()}


def for_series(sid):
    """Instagram's songs go on the series listed in music.ig_audio.series (Harish, 30 Nov: updates only; a breakdown's cuts
    follow our own track's beats, which an attached song cannot)."""
    ser = cfg().get("series", ["movie-updates"])
    return ser == "all" or sid in (ser or [])


def speaks(r):
    """True when the reel has our voice (a made reel's "voiced", or its plan's voice.on)."""
    if "voiced" in r:
        return bool(r.get("voiced"))
    return bool((r.get("voice") or {}).get("on")) if isinstance(r.get("voice"), dict) else False


def instrumental():
    """Songs with no singing: music.ig_audio.instrumental, plus the beds the Engine found (Harish, 5 Dec)."""
    ids = {str(v) for v in cfg().get("instrumental") or []}
    try:
        ids |= {str(b.get("id")) for b in json.loads(OUT.read_text(encoding="utf-8")).get("beds") or []} if bed_cfg().get("auto") else set()
    except (OSError, ValueError):
        pass
    return ids


def sung_under_voice(r, aid):
    """Harish, 5 Dec: a song with singing under our voiceover (Monica on the Rajini update) clashes with the words."""
    return bool(cfg().get("voiced_instrumental_only")) and speaks(r) and str(aid or "") not in instrumental()


INSTR = ("instrumental", "bgm", "flute", "piano", "violin", "guitar", "sax", "nadaswaram", "veena", "beat", "theme", "music only",
         "background score", "keyboard", "drum")
VOCAL = ("sings", "singing", "sung", "vocal", "lyric", "female version", "male version", "ft.", "feat", "rap ", "karaoke", "spoof",
         "parody", "comedy", "funny", "meme", "troll", "slowed", "reverb", "mashup", "telugu", "hindi", "malayalam", "kannada")


def bed_cfg():
    return cfg().get("beds") or {}


def is_bed(t, song=None):
    """An instrumental take with no singing: names an instrument or "instrumental"/"bgm"/"beat", and (for a cover) the song.
    "Monica (Coolie)": the film must be named too, so a pianist called Monica is not taken for the song."""
    title = " " + str(t.get("title") or "").lower() + " " + str(t.get("artist") or "").lower() + " "
    if song and "(" in str(song):
        name, film = str(song).split("(", 1)
        if _key(film.rstrip(")")) not in _key(title) + _key(t.get("user")):
            return False
        song = name.strip()
    if any(w in title for w in VOCAL) or (t.get("ms") or 0) < int(bed_cfg().get("min_seconds", 15)) * 1000:
        return False
    if not any(w in title for w in INSTR):
        return False
    return not song or _key(song) in _key(title) or _key(song) in _key(t.get("user"))


def beds(ig):
    """Harish, 5 Dec: under our voice a catchy beat with no singing, loud enough. Every day: instrumental covers of the Tamil
    hits (music.ig_audio.beds.songs, plus the trending list) and, for updates, Instagram's own instrumental beats. Saved in
    ig_trending.json "beds"; a blocked id is never kept."""
    B = bed_cfg()
    if not B.get("auto"):
        return []
    songs = [str(s) for s in B.get("songs") or []]
    try:
        songs += [str(x.get("song") or "") for x in (load_yaml(niche_dir() / "knowledge" / "trending_songs.yaml") or {}).get("songs") or []]
    except Exception:
        pass
    out, seen, bad = [], set(), blocked()
    for song in [s for s in dict.fromkeys(songs) if s]:
        name = song.split("(")[0].strip()
        for q in (f"{name} instrumental", f"{name} bgm", f"{name} flute", f"{name} piano", f"{name} violin"):
            for kind in ("original_sound", "music"):
                try:
                    rows = search(ig, q, audio_type=kind, limit=8)
                except Exception as e:
                    print(f"  bed '{q}': error {str(e)[:100]}")
                    rows = []
                for t in rows:
                    if t["id"] not in seen and t["id"] not in bad and is_bed(t, song):
                        seen.add(t["id"])
                        out.append({"id": t["id"], "title": t.get("title"), "by": t.get("user") or t.get("artist"), "song": name,
                                    "kind": "cover", "seconds": (t.get("ms") or 0) // 1000})
            if sum(1 for b in out if b["song"] == name) >= 3:
                break
    for q in B.get("beat_queries") or []:
        try:
            rows = search(ig, q, audio_type="music", limit=8)
        except Exception as e:
            print(f"  beat '{q}': error {str(e)[:100]}")
            rows = []
        for t in rows:
            if t["id"] not in seen and t["id"] not in bad and is_bed(t):
                seen.add(t["id"])
                out.append({"id": t["id"], "title": t.get("title"), "by": t.get("user") or t.get("artist"), "song": "",
                            "kind": "beat", "seconds": (t.get("ms") or 0) // 1000, "trending": bool(t.get("trending"))})
    out = out[: int(B.get("max", 40))]
    print(f"Beds under the voice: {sum(1 for b in out if b['kind'] == 'cover')} Tamil covers, {sum(1 for b in out if b['kind'] == 'beat')} beats")
    return out


def bed_for(r):
    """The no-singing bed for a reel that speaks: a cover of its own song first, then any Tamil cover, then (updates) a beat.
    Chosen by the reel id, so the same reel always gets the same bed (CLAUDE.md rule 2). None: our own free music plays."""
    import hashlib
    try:
        found = [b for b in json.loads(OUT.read_text(encoding="utf-8")).get("beds") or [] if str(b.get("id")) not in blocked()]
    except (OSError, ValueError):
        return None
    if not found or not bed_cfg().get("auto"):
        return None
    a = r.get("ig_audio") if isinstance(r.get("ig_audio"), dict) else {}
    want = _key(a.get("song") or "")
    rid = str(r.get("reel_id") or r.get("id") or "")
    h = lambda b: hashlib.sha1(f"{rid}|{b['id']}".encode()).hexdigest()
    beats_ok = r.get("series") in (bed_cfg().get("beat_series") or [])
    for pool in ([b for b in found if b.get("kind") == "cover" and want and _key(b.get("song")) == want],
                 [b for b in found if b.get("kind") == "cover"],
                 [b for b in found if b.get("kind") == "beat" and beats_ok]):
        if pool:
            b = sorted(pool, key=h)[0]
            return {"id": str(b["id"]), "title": b.get("title"), "bed": b.get("kind"), "mood": a.get("mood")}
    return None


def choice(r):
    """The plan's pick for this reel, or None."""
    if not enabled() or not for_series(r.get("series")):
        return None
    a = r.get("ig_audio")
    if isinstance(a, str):
        a = {"search": a}
    if isinstance(a, dict) and a.get("none") and not (cfg().get("voiced_instrumental_only") and speaks(r)):
        return None                               # the plan chose no song: the reel keeps our own music
    if cfg().get("voiced_instrumental_only") and speaks(r) and not (isinstance(a, dict) and str(a.get("id") or "") in instrumental()):
        return bed_for(r)                         # Harish, 5 Dec: never a sung song under our voice; a catchy instrumental bed instead
    if isinstance(a, dict) and (a.get("id") or a.get("search") or a.get("song")):
        return a
    if only():                                    # Harish, 2 Dec: a song only when the plan picked an approved one that fits
        return None
    return {"backup": True} if cfg().get("backup", False) else None     # Harish, 1 Dec: every reel gets a credited song


def backup(r, avoid=()):
    """A song Instagram already took (data/music/ig_trending.json "songs": Tamil film songs found on Instagram with their ids),
    for a reel whose own pick is missing or not on Instagram (Harish, 1 Dec: "auto, with a backup song"). Chosen by the
    reel id, so the same reel always gets the same song (CLAUDE.md rule 2). None when the list is empty."""
    import hashlib
    try:
        d = json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    skip = {str(v) for v in avoid} | blocked()
    pool = [x for x in d.get("songs") or [] if x.get("id") and str(x["id"]) not in skip and not sung_under_voice(r, x["id"])]
    if only():                                    # Harish, 2 Dec: approved songs only, and only one that fits the reel's mood
        ok, mood = {str(v) for v in cfg().get("approved") or []}, str((r.get("ig_audio") or {}).get("mood") or "") \
            if isinstance(r.get("ig_audio"), dict) else ""
        pool = [x for x in pool if str(x["id"]) in ok and mood and mood in moods_of().get(str(x["id"]), [])]
    if not pool:
        return None
    rid = str(r.get("reel_id") or r.get("id") or "")
    liked = {str(v) for v in cfg().get("approved") or []}      # Harish's approved songs first (1 Dec)
    return sorted(pool, key=lambda x: (str(x["id"]) not in liked, hashlib.sha1(f"{rid}|{x['id']}".encode()).hexdigest()))[0]


def blocked():
    """Songs Harish heard and did not want (music.ig_audio.blocked), never attached."""
    return {str(v) for v in cfg().get("blocked") or []}


MOODS = ["mass", "hype", "rivalry", "celebration", "romance", "feel_good", "soft", "tense", "sad", "emotional", "comedy", "nostalgia",
         "fun", "dance", "villain", "action"]   # 3 Dec: the moods of Harish's new songs


def log_rows():
    """The song log (music.ig_audio.song_log; Harish, 2 Dec: "suggest more songs, let me approve, keep a log"): every song
    suggested, approved or blocked, with the date and why. The Refresh run adds suggestions (status to_hear); only a
    Workshop session moves a song to approved or blocked, in config and here, after Harish says so."""
    import csv
    p = ROOT / str(cfg().get("song_log") or "niches/tamil-cinema/knowledge/song_log.csv")
    try:
        with p.open(encoding="utf-8", newline="") as f:
            return [r for r in csv.DictReader(f) if r.get("id")]
    except OSError:
        return []


def to_hear():
    """Songs waiting for Harish's yes: config to_hear plus the log's suggestions, never an approved or blocked one."""
    done = {str(v) for v in cfg().get("approved") or []} | blocked()
    out, seen = [], set()
    for x in list(cfg().get("to_hear") or []) + [dict(r, moods=[m for m in (r.get("moods") or "").split("|") if m])
                                                  for r in log_rows() if (r.get("status") or "").strip() == "to_hear"]:
        i = str(x.get("id") or "").strip()
        if i and i not in done and i not in seen:
            seen.add(i)
            out.append({"id": i, "song": x.get("song"), "film": x.get("film"), "moods": x.get("moods") or []})
    return out


def uncovered_moods():
    """Moods no approved song fits yet: suggestions start there, so the songs stay varied."""
    have = {m for v in moods_of().values() for m in v}
    return [m for m in MOODS if m not in have]


def configuration(ig, r):
    """Instagram's audio_configuration for this reel, or None (no pick, or the song was not found)."""
    a = choice(r)
    if not a:
        return None
    aid, why = a.get("id"), None
    if aid and str(aid) in blocked():
        aid, why = None, f"song {aid} is on Harish's blocked list"
    if only():                                    # Harish, 2 Dec: never a song he did not approve (no title match, no search)
        if aid and str(aid) not in {str(v) for v in cfg().get("approved") or []} | instrumental():   # beds: no singing, found by code
            aid, why = None, f"song {aid} is not on Harish's approved list"
        a = {k: v for k, v in a.items() if k not in ("song", "search")} if not aid else a
    try:
        if not aid and a.get("song") and not only():   # a trending Tamil song: the film's own song among Instagram's audio (30 Nov)
            hit = pick(ig, a["song"], a.get("film") or "")
            if not hit:
                raise LookupError(f"'{a['song']}' ({a.get('film')}) is not on Instagram as the film's own song")
            if str(hit["id"]) in blocked():
                raise LookupError(f"'{a['song']}' on Instagram is a blocked upload")
            aid = hit["id"]
            a["picked"] = f"{hit.get('title')} (@{hit.get('user') or hit.get('artist')})"
        if not aid and a.get("search"):
            hit = search(ig, a["search"], limit=1)
            if not hit:
                raise LookupError(f"no song for '{a['search']}' in Instagram's library")
            aid = hit[0]["id"]
    except Exception as e:
        why = str(e)[:160]
    if not aid:                                   # the backup song (Harish, 1 Dec)
        b = backup(r) if cfg().get("backup", False) else None
        if not b:
            raise LookupError(why or "no song picked and no backup song on the list")
        aid = b["id"]
        a["picked"] = f"backup: {b.get('title') or b.get('song')}" + (f" (the plan's song: {why})" if why else "")
        print(f"[{r.get('reel_id')}] Instagram's song: {a['picked']}")
    c = cfg()
    voiced = bool(r.get("voiced", True))
    vol = c.get("voiced" if voiced else "music_only") or {}
    return {"audio_id": str(aid), "audio_volume": int(vol.get("audio_volume", 55 if voiced else 100)),
            "video_volume": int(vol.get("video_volume", 100 if voiced else 40))}


def _song_film(r):
    """(song, film) of the film song this update was planned with (data/music/trending.json), or None."""
    keys = [k.strip() for k in str(r.get("music") or "").split("→")]
    try:
        tracks = json.loads((ROOT / "data" / "music" / "trending.json").read_text(encoding="utf-8")).get("tracks", [])
    except (OSError, ValueError):
        tracks = []
    for t in tracks:
        if t.get("key") in keys:
            name, _, rest = str(t.get("title") or "").partition(" (")
            return name, str(t.get("film") or rest.rstrip(")"))
    a = r.get("ig_audio") or {}
    return (a["song"], a.get("film") or "") if isinstance(a, dict) and a.get("song") else None


def _song_words(r):
    """The words that find this reel's song in Instagram's library: the plan's pick, else the film song it was made with."""
    a = choice(dict(r, series=r.get("series") or "movie-updates")) or {}
    if a.get("search") or a.get("title"):
        return a.get("search") or a.get("title")
    keys = [k.strip() for k in str(r.get("music") or "").split("→")]
    songs = {t["key"]: t for t in json.loads((ROOT / "data" / "music" / "trending.json").read_text(encoding="utf-8")).get("tracks", [])} \
        if (ROOT / "data" / "music" / "trending.json").exists() else {}
    for k in keys:
        if k in songs:
            t = songs[k]
            return " ".join(str(x) for x in (str(t.get("title") or "").split(" (")[0], t.get("film")) if x and "single" not in str(x))
    return None


def _key(t):
    import re
    return re.sub(r"[^a-z0-9]", "", str(t or "").lower())


def _song_list():
    """The trending Tamil songs to look for: the Weekly run's list, then the songs downloaded for the library."""
    out, seen = [], set()
    try:
        for x in (load_yaml(niche_dir() / "knowledge" / "trending_songs.yaml") or {}).get("songs") or []:
            out.append((str(x.get("song") or ""), str(x.get("film") or "")))
    except Exception:
        pass
    try:
        for t in json.loads((ROOT / "data" / "music" / "trending.json").read_text(encoding="utf-8")).get("tracks", []):
            name, _, rest = str(t.get("title") or "").partition(" (")
            out.append((name, str(t.get("film") or rest.rstrip(")"))))
    except Exception:
        pass
    return [(a, b) for a, b in out if a and not (_key(a) in seen or seen.add(_key(a)))]


def find_tamil(ig, song, film, limit=8):
    """Instagram audio for one Tamil song: original sounds first (how trending Tamil audio spreads: a page's reel with the
    song, reused with "Use audio"), then Instagram's music. A hit names the song in its title."""
    found = []
    for kind in ("original_sound", "music"):
        for q in (f"{song} {film}".strip(), song):
            try:
                rows = search(ig, q, audio_type=kind, limit=limit)
            except Exception as e:
                rows = []
                print(f"  {kind} '{q}': error {str(e)[:120]}")
            for t in rows:
                if t["id"] not in {f["id"] for f in found}:
                    found.append(dict(t, query=q, match=_key(song) in _key(t.get("title")) or _key(song) in _key(t.get("user"))))
    return sorted(found, key=lambda t: -score(t, song, film))


NOT_THE_SONG = ("spoof", "parody", "comedy", "funny", "meme", "troll", "fun version", "cover", "remix", "mix", "version", "reimagined", "re-imagined", "harmonium", "piano", "flute", "violin", "guitar",
                "template", "karaoke", "instrumental", "slowed", "reverb", "lofi", "phonk", "mashup", "sings", "singing", "by ", " x ",
                "ft.", "feat", "telugu", "hindi", "malayalam", "kannada", "dj ")


# a remix or an instrumental is fine when Harish says so (3 Dec); a spoof, karaoke or another language never is
VERSION_OK = ("remix", "instrumental", "bgm", "dj", "mix", "flute", "piano", "violin", "guitar", "version", "theme", "beat")
NEVER_OK = ("spoof", "parody", "comedy", "funny", "meme", "troll", "karaoke", "telugu", "hindi", "malayalam", "kannada",
            "slowed", "reverb", "mashup", " x ", "cover")


def score(t, song, film):
    """How surely an Instagram audio is the film's own song, not a cover or a mash-up: names the song, names the film,
    says "from", is long enough to hold the hook. Higher is better; below music.ig_audio.min_score (4) is not used."""
    title = " " + str(t.get("title") or "").lower() + " "
    s = 0
    if _key(song) and _key(song) in _key(title):
        s += 3
    f = _key(str(film or "").split("(")[0])
    if f and f in _key(title):
        s += 2
    if "from" in title:
        s += 1
    if any(w in title for w in NOT_THE_SONG):
        s -= 4
    if (t.get("ms") or 0) >= 20000:
        s += 1
    if t.get("type") == "music":
        s += 1
    return s


def pick(ig, song, film):
    """The best Instagram audio for this trending Tamil song, or None."""
    rows = find_tamil(ig, song, film)
    return next((t for t in rows if score(t, song, film) >= int(cfg().get("min_score", 4))), None)


def _quiet_copy(drive, r):
    """The reel with its audio replaced by silence, in Drive rehearsal/ig-music-try. Returns (Drive id, local files)."""
    import shutil
    import subprocess
    rid = r["reel_id"]
    src = drive.download(r["drive_reel"], str(ROOT / "engine" / ".cache" / f"{rid}.mp4"))
    quiet = str(ROOT / "engine" / ".cache" / f"{rid}.quiet.mp4")
    ff = shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()
    subprocess.run([ff, "-y", "-v", "error", "-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", quiet], check=True)
    return drive.upload(quiet, "rehearsal/ig-music-try", name=f"{rid}.quiet.mp4")["id"], (src, quiet)


def probe(extra_ids=""):
    """Publishes NOTHING. For each trending Tamil song: what Instagram's audio search offers (original sounds and music),
    then for the best matches an unpublished Trial Reel container with that audio attached, read back with Instagram's own
    copyright check. The containers expire by themselves. extra_ids: audio ids from instagram.com/reels/audio/<id> pages."""
    import contextlib
    import os
    from . import post
    from .day import Day
    from .drive import Drive
    from .instagram import Instagram
    ig, drive = Instagram(), Drive()
    print(f"route {ig.route}")
    best = []
    for song, film in _song_list()[:14]:
        rows = find_tamil(ig, song, film)
        print(f"\n{song} ({film}): {len(rows)} results")
        for t in rows[:6]:
            print(f"  {score(t, song, film):3} {t['type']:14} {str(t['title'])[:40]:40} @{t.get('user') or t.get('artist')}  "
                  f"{(t.get('ms') or 0) // 1000}s  id {t['id']}")
        good = [t for t in rows if score(t, song, film) >= int(cfg().get("min_score", 4))]
        print("  picked: " + (str(good[0]["title"]) if good else "none good enough"))
        best += [dict(t, song=song) for t in good[:1]]
    best += [{"id": x.strip(), "song": "given id", "title": "given id", "type": "?"} for x in extra_ids.split(",") if x.strip()]
    pool = [x for x in Day(drive).reels() if x.get("drive_reel") and x.get("series") == "movie-updates"]
    if not (best and pool):
        print("\nNothing to attach (no song found, or no made update today to test with).")
        return
    r = pool[-1]
    fid, local = _quiet_copy(drive, r)
    print(f"\nAttach test on {r['reel_id']} (silent copy), NOT published:")
    try:
        for t in best[:8]:
            au = {"audio_id": t["id"], "audio_volume": 100, "video_volume": 1}
            try:
                with contextlib.ExitStack() as st:
                    cid = post.create_from_link(ig, drive, dict(r, drive_reel=fid, caption="test (never published)"), "SS_PERFORMANCE", st, audio=au)
                    cr = ig.copyright_status(cid) or {}
                    for _ in range(8):
                        if str(cr.get("status", "")).lower() != "in_progress":
                            break
                        __import__("time").sleep(8)
                        cr = ig.copyright_status(cid) or {}
                print(f"  ACCEPTED {t['song']}: '{t['title']}' ({t['type']}, id {t['id']}) copyright check: {json.dumps(cr)[:200]}")
            except Exception as e:
                print(f"  refused  {t['song']}: '{t['title']}' ({t['type']}, id {t['id']}): {str(e)[:200]}")
    finally:
        try:
            drive.trash(fid)
        except Exception:
            pass
        for f in local:
            if os.path.exists(f):
                os.remove(f)


def try_post(want="", words=""):
    """Harish, 30 Nov: "see if an existing update can post to trial with the trending Tamil Instagram song". One made update
    goes up as a Trial Reel with its baked song replaced by silence and the song attached from Instagram's library instead.
    The day's record is updated, so the reel never posts twice. Respects the master switch (asleep: nothing)."""
    import os
    import subprocess
    import shutil
    from . import post, status
    from .control import Control
    from .day import Bank, Day
    from .drive import Drive
    from .instagram import Instagram, InstagramError
    drive = Drive()
    if Control(drive).mode == "sleep":
        print("Asleep: nothing posted.")
        return False
    day = Day(drive)
    pool = [x for x in day.reels() if x.get("drive_reel") and str(x.get("series")) == "movie-updates"]
    r = next((x for x in pool if x["reel_id"] == want), None) if want else None
    r = r or next((x for x in reversed(pool) if x.get("state") in ("ready", "held", "rehearsed", "failed")), None) or (pool[-1] if pool else None)
    if not r:
        print("No made update today to try with.")
        return False
    rid, ig = r["reel_id"], Instagram()
    sf = (words, "") if words else _song_film(r)
    song = pick(ig, *sf) if sf and sf[0] else None
    if not song:
        print(f"{sf} is not on Instagram as the film's own song; nothing posted.")
        return False
    words = " ".join(sf)
    print(f"{rid}: trying it as a Trial Reel with Instagram's song '{song['title']}' by {song.get('artist')} (id {song['id']}, from '{words}')")
    src = drive.download(r["drive_reel"], str(ROOT / "engine" / ".cache" / f"{rid}.mp4"))
    quiet = str(ROOT / "engine" / ".cache" / f"{rid}.quiet.mp4")
    ff = shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()
    subprocess.run([ff, "-y", "-v", "error", "-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", quiet], check=True)
    fid = drive.upload(quiet, "rehearsal/ig-music-try", name=f"{rid}.quiet.mp4")["id"]
    au = {"audio_id": song["id"], "audio_volume": 100, "video_volume": 1}
    tr = post.trial_of(dict(r, trial=None)) or "SS_PERFORMANCE"
    import contextlib
    try:
        with contextlib.ExitStack() as st:
            cid = post.create_from_link(ig, drive, dict(r, drive_reel=fid), tr, st, audio=au)
            print("copyright check:", ig.copyright_status(cid))
            try:
                got = ig.publish(cid, trial=True)
            except InstagramError as e:
                got = post.publish_trial(ig, None, r, cid, tr, e, st)
            mid, info = got if got else (None, {})
    except Exception as e:
        print(f"{rid}: Instagram did not take it with the song: {str(e)[:300]}")
        return False
    finally:
        try:
            drive.trash(fid)
        except Exception:
            pass
        for f in (src, quiet):
            if os.path.exists(f):
                os.remove(f)
    when = status.now().isoformat(timespec="seconds")
    day.upsert(rid, state="posted", media_id=mid, permalink=info.get("permalink"), posted_at=when, trial_used=True,
               ig_song=f"{song['title']} ({song['id']})", reason=None if r.get("state") != "posted" else "Posted again as a test with Instagram's song.")
    day.save()
    post._append_line(drive, "status", "posted.jsonl", {"reel_id": rid, "media_id": mid, "series": r.get("series"), "posted_at": when,
                                                         "permalink": info.get("permalink"), "music": r.get("music"), "trial": True,
                                                         "ig_song": song["id"], "test": "ig-music-try"})
    print(f"Posted {rid} as a Trial Reel with '{song['title']}': {info.get('permalink')}")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--search")
    ap.add_argument("--try", dest="try_", nargs="?", const="", default=None, help="post one made update as a Trial Reel with Instagram's song")
    ap.add_argument("--song", default="", help="with --try: the song's words (default: the film song the reel was made with)")
    ap.add_argument("--probe", nargs="?", const="", default=None, help="publishes nothing: find each trending Tamil song and test attaching it")
    a = ap.parse_args()
    if a.probe is not None:
        probe(a.probe)
        return
    if a.try_ is not None:
        sys.exit(0 if try_post(a.try_.strip(), a.song.strip()) else 1)
    if a.search:
        from .instagram import Instagram
        for t in search(Instagram(), a.search):
            print(json.dumps(t, ensure_ascii=False))
    else:
        refresh()


if __name__ == "__main__":
    main()
