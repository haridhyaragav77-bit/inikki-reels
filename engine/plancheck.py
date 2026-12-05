"""Plan check (AGENT.md 5.10 "the standard", skill plan-reel). A plan that fails is not made.

    python -m engine.plancheck plans/2026-11-14/*.json

Says in plain words what is wrong. Errors stop the reel; notes do not.
Plans in the approved looks (Stage, Bulletin, Poster Wall, Verdict, Flash; templates/README.md) get check_look;
plans in the older looks (Cinematic, Diorama) get the earlier checks below it."""
import json
import re
import sys

import yaml

from .settings import ENGINE, ROOT, load_yaml, niche_dir

TAMIL = re.compile(r"[஀-௿]")
LATIN = re.compile(r"[A-Za-z]")
TEMPLATES = ("card", "cinematic", "diorama")
VISUALS = ("clip", "image", "meme", "split", "stack", "none", "mascot")


def form(template):
    with open(ROOT / "templates" / template / "plan_form.json", encoding="utf-8") as f:
        return json.load(f)


def _words(t):
    return len(re.sub(r"[*{}]", "", str(t or "")).split())


# ---------------------------------------------------------------- the approved looks (AGENT.md 6.6)
LOOK_KINDS = {
    "stage": {"title", "pins", "technique", "loop", "cards", "moral", "standoff", "timeline", "meter", "versus", "web",
              "detail", "chain", "quote", "source", "board", "climb", "track", "layers", "scene", "end"},
    "bulletin": {"title", "number", "bars", "ladder", "match", "fight", "tug", "race", "rocket", "speedo", "levelup", "end"},
    "poster-wall": {"title", "film", "recap"},
    "verdict": {"title", "stamp", "scale", "critics", "who", "stars", "end"},
    "flash": {"title", "date", "team", "fact", "end"},
}
# the playful scenes of the bulletin look (Harish, 1-2 Dec): every update has one, a different one each time
FUN_SCENES = ("match", "fight", "tug", "race", "rocket", "speedo", "levelup")
LAST_KIND = {"poster-wall": "recap"}          # every other look ends on "end"
SPEAKS = {"stage", "verdict", "flash", "poster-wall"}   # looks that carry a voice: TURN SOUND ON + Tamil and Tanglish subtitles (4 Dec: the subtitle band)
TRANSITIONS = {"whip", "push", "zoom", "flash", "glitch", "wipe", "cut"}
SOUNDS = {"whoosh", "impact", "stamp", "tick", "pop", "glitch", "riser"}
DATED_ID = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$")
# the scene builder (AGENT.md 5.8, templates/stage/template.js `scene`): what a plan may name. The selftest keeps the icon list
# equal to the template's drawings.
SCENE_ICONS = {"camera", "film", "clapper", "mic", "spotlight", "screen", "person", "runner", "crowd", "car", "racecar", "bike", "train",
               "coach", "plane", "boat", "bridge", "building", "house", "tree", "mountain", "sun", "moon", "star", "cloud", "rain", "fire",
               "bomb", "blast", "gun", "knife", "phone", "clock", "hourglass", "heart", "eye", "crown", "key", "lock", "door", "book",
               "letter", "note", "trophy", "flag", "skull", "mask", "throne", "ball", "ticket", "question", "exclaim", "check", "cross",
               "arrow", "target", "pin", "dot"}
SCENE_ACTS = {"fall", "shake", "blast", "light", "spin", "grow", "fade", "pulse", "swap"}
SCENE_GROUNDS = {"floor", "road", "rail", "water", "city", "sky", "map", "grid", "none"}
SCENE_ENTER = {"pop", "drop", "slide", "rise", "fade"}
SCENE_COLORS = {"accent", "second", "white", "red"}
SCENE_LINKS = {"line", "string", "beam", "arrow"}


def mirror():
    """The Control Room's settings as the last brief copied them (data/control/overrides.yaml). The plan check reads them so a
    series changed on the page is checked as it now is, both here and in the Brain's session (which has no Drive)."""
    p = ROOT / "data" / "control" / "overrides.yaml"
    try:
        return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.exists() else {}
    except Exception:
        return {}


def series_of(plan):
    """A series card as it stands: its file (or, for a series just added on the page, its Control Room card) with the
    Control Room's changes on top (AGENT.md 6.1)."""
    sid = str(plan.get("series") or "")
    p = niche_dir() / "series" / sid / "series.yaml"
    o = mirror()
    base = (load_yaml(p.relative_to(ROOT)) or {}) if sid and p.exists() else dict((o.get("new_series") or {}).get(sid) or {})
    extra = {k: v for k, v in ((o.get("series") or {}).get(sid) or {}).items() if k not in ("notes", "paused")}
    if extra:
        from .control import deep_merge
        base = deep_merge(base, extra)
    return base


def _label_words(t):
    return len([w for w in str(t or "").split() if re.search(r"\w", w)])


def _music_keys():
    """Every track key the Engine can fetch: the approved list, the Drive library list (30 Nov) and the trending songs."""
    with open(ROOT / "engine" / "music_index.json", encoding="utf-8") as f:
        keys = set(json.load(f)["tracks"])
    try:
        keys |= {t["key"] for t in json.loads((ROOT / "data" / "music" / "library.json").read_text(encoding="utf-8")).get("tracks", [])}
    except (OSError, ValueError, KeyError):
        pass
    return keys | _trending_keys()


def _trending_keys():
    """This month's trending songs from the laptop run (data/music/trending.json, AGENT.md 5.4)."""
    try:
        return {t["key"] for t in json.loads((ROOT / "data" / "music" / "trending.json").read_text(encoding="utf-8")).get("tracks", [])}
    except (OSError, ValueError, KeyError):
        return set()


def _recommended_before(reel_id, also=None):
    """Films other reels have already recommended (knowledge/recommended_log.csv)."""
    import csv
    p = niche_dir() / "knowledge" / "recommended_log.csv"
    if not p.exists():
        return set()
    with open(p, encoding="utf-8") as f:
        return {r["film"].strip().lower() for r in csv.DictReader(f) if r.get("reel_id") not in (reel_id, also)}


def _walk(v, key):
    """Every value stored under `key` anywhere inside v."""
    if isinstance(v, dict):
        for k, x in v.items():
            if k == key:
                yield x
            yield from _walk(x, key)
    elif isinstance(v, list):
        for x in v:
            yield from _walk(x, key)


def recent_plans(template, rid, n=3):
    """The last `n` plans in the same look before this one (by their dated id), for the no-repeat rule (AGENT.md 5.8)."""
    out = []
    for p in (ROOT / "plans").glob("*/*.json"):
        if p.parent.name in ("reference", "samples") or p.name == "respect.json":      # samples are never posted
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        i = d.get("id") or d.get("reel_id") or ""
        if d.get("template") == template and DATED_ID.match(i) and i != rid and i[:10] <= rid[:10]:
            out.append(d)
    out.sort(key=lambda d: (d.get("id") or d.get("reel_id")), reverse=True)
    return out[:n]


def shape(plan):
    """A reel's build: its screens between the title and the end, in order."""
    return [s.get("kind") for s in (plan.get("screens") or [])[1:-1]]


def check_unique(plan, series, tpl, rid, E, W):
    """Every breakdown has its own design (AGENT.md 5.8): a design kit and a build the last reels did not use.
    Counts from the date in the series card (`unique_design.since`), so older plans are not held by a newer rule."""
    u = series.get("unique_design") or {}
    if not u or not DATED_ID.match(rid) or rid[:10] < str(u.get("since", "")):
        return
    if not ((mirror().get("settings") or {}).get("unique_designs") or {}).get("enabled", True):
        return                                          # switched off in the Control Room (Setup)
    kits, last = list(u.get("kits") or []), recent_plans(tpl, rid, int(u.get("window", 3)))
    d = plan.get("design")
    used = [x.get("design") for x in last if x.get("design")]
    free = [k for k in kits if k not in used]
    if not d or d not in kits:
        E.append(f"Name this reel's design kit in \"design\". Not used lately: {', '.join(free or kits)}.")
    elif d in used:
        E.append(f"The design kit '{d}' was used in the last {len(last)} breakdowns. Pick another: {', '.join(free)}.")
    mine = shape(plan)
    for x in last[:int(u.get("shape_window", 2))]:
        if shape(x) == mine:
            E.append(f"This reel is built from the same screens in the same order as {x.get('id')} ({' → '.join(mine)}). "
                     f"Change the build: other graphics that fit this film's idea ({', '.join(sorted(LOOK_KINDS[tpl] - {'title', 'end'}))}).")
            break
    if last and not (set(mine) - set(shape(last[0]))):
        W.append(f"Every graphic in this reel was also in the last one ({last[0].get('id')}). One fresh graphic keeps the page from looking the same.")


AT_MAKE = False   # set by the Make job: what is already planned is never held for variety, only noted (check_breakdown_variety)


def series_plans(series_id, rid, days=None, n=None):
    """This series' dated plans before or beside this one (same day included), newest first: by days back, or the last n."""
    import datetime as _dt
    out = []
    try:
        day = _dt.date.fromisoformat(rid[:10])
    except ValueError:
        return out
    for p in (ROOT / "plans").glob("*/*.json"):                # the bank counts too: those reels post later
        if p.parent.name in ("reference", "samples"):
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        i = str(d.get("id") or d.get("reel_id") or "")
        if d.get("series") != series_id or i == rid or not DATED_ID.match(i) or i[:10] > rid[:10]:
            continue
        if days is not None and (day - _dt.date.fromisoformat(i[:10])).days > int(days):
            continue
        out.append(d)
    out.sort(key=lambda d: str(d.get("id") or d.get("reel_id")), reverse=True)
    return out[:n] if n else out


def hero_of(plan, heroes):
    return next((s.get("kind") for s in plan.get("screens") or [] if s.get("kind") in heroes), None)


def scene_marks(screen):
    """What a scene looks like at a glance: its ground and the pictures on it."""
    return {"ground:" + str(screen.get("ground") or "none")} | {str(pr.get("icon")) for pr in screen.get("props") or [] if pr.get("icon")}


def music_pool(songs=True):
    """Every track a plan may name: engine/music_index.json, the Drive library list and (songs=True) the trending songs,
    {key: mood words}. Songs have singing: not under a voice."""
    pool = {}
    lists = [(ROOT / "engine" / "music_index.json", None), (ROOT / "data" / "music" / "library.json", "best")]
    for path, field in lists + ([(ROOT / "data" / "music" / "trending.json", "best")] if songs else []):
        try:
            body = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        items = body.get("tracks") or {}
        for k, v in (items.items() if isinstance(items, dict) else ((x.get("key"), x) for x in items)):
            if k and not v.get("retired"):
                pool[k] = " ".join(v.get(field) or []) if field else str(v.get("mood") or "")
    return pool


def check_breakdown_variety(plan, series, rid, E, W):
    """No two breakdowns that feel the same (30 Nov audit; Harish: "breakdowns and motion graphics feel repetitive";
    AGENT.md 5.4 and 5.8): the music of the last days, the hero visual, a scene's pictures, the closing formula and the
    angle of the day. Settings: the series card's `breakdown_variety`. Refused while planning; at Make only noted, so a
    planned reel is never held for variety."""
    v = series.get("breakdown_variety") or {}
    if not v or not DATED_ID.match(rid) or rid[:10] < str(v.get("since", "9999")):
        return
    if not ((mirror().get("settings") or {}).get("unique_designs") or {}).get("enabled", True):
        return                                          # switched off in the Control Room (Setup), with the design kits
    out = W if AT_MAKE else E
    sid, screens = plan.get("series"), plan.get("screens") or []
    last = series_plans(sid, rid, n=int(v.get("window", 4)))
    # music: a track is not reused in this series within music_days (AGENT.md 5.4)
    days = v.get("music_days")
    if days:
        used = {}
        for d in series_plans(sid, rid, days=int(days)):
            for sec in (d.get("music") or {}).get("sections") or []:
                used.setdefault(sec.get("track"), d.get("id"))
        pool = music_pool(songs=not (plan.get("voice") or {}).get("on"))
        mine = [sec.get("track") for sec in (plan.get("music") or {}).get("sections") or [] if sec.get("track")]
        free = [k for k in pool if k not in used and k not in mine]
        for tr in dict.fromkeys(mine):
            if tr in used:
                moods = set(pool.get(tr, "").replace(",", " ").split())
                alike = [k for k in free if moods & set(pool[k].replace(",", " ").split())][:6] or free[:6]
                (out if len(free) >= 6 else W).append(
                    f"The track '{tr}' played in {used[tr]}; a track comes back in this series after {days} days (AGENT.md 5.4). "
                    f"Fresh tracks of a similar mood: {', '.join(alike)} (the brief lists more; data/music/library.json).")
    # the hero visual: the same kind at most hero_repeat_max breakdowns in a row
    heroes, cap = series.get("hero_kinds") or [], int(v.get("hero_repeat_max", 0) or 0)
    me = hero_of(plan, heroes)
    if me and cap and len(last) >= cap and all(hero_of(d, heroes) == me for d in last[:cap]):
        others = ", ".join(h for h in heroes if h != me)
        out.append(f"The hero visual was a '{me}' in the last {cap} breakdowns ({', '.join(str(d.get('id')) for d in last[:cap])}). "
                   f"Draw this film's idea as one of: {others} (AGENT.md 5.8).")
    # a scene that looks like a recent one: the same ground and mostly the same pictures
    lim = float(v.get("scene_overlap_max", 0) or 0)
    if lim:
        theirs = [(d.get("id"), scene_marks(s)) for d in last for s in d.get("screens") or [] if s.get("kind") == "scene"]
        for k, s in enumerate(screens):
            if s.get("kind") != "scene":
                continue
            m = scene_marks(s)
            for oid, o in theirs:
                if len(m | o) and len(m & o) / len(m | o) >= lim:
                    out.append(f"Screen {k}'s scene looks like the one in {oid} (the same {', '.join(sorted(x.replace('ground:', 'ground ') for x in m & o))}). "
                               "Draw this film's own picture: other props, another ground, or another hero kind (AGENT.md 5.8).")
                    break
    # the closing formula: each one at most end_formula_max times in the last `window` breakdowns
    forms, most = [str(f).lower() for f in v.get("end_formulas") or []], int(v.get("end_formula_max", 1) or 1)
    def end_text(d):
        e = [s for s in d.get("screens") or [] if s.get("kind") == "end"]
        return " ".join(str(e[0].get(x) or "") for x in ("voice_tg", "voice", "sub", "cta")).lower() if e else ""
    mine_end = end_text(plan)
    for f in forms:
        if f and f in mine_end:
            n = sum(1 for d in last if f in end_text(d))
            if n >= most:
                out.append(f"The ending '{f}' was in {n} of the last {len(last)} breakdowns. End on this film's own question in fresh words "
                           "(the loop still runs into the hook).")
    # the angle of the day: two breakdowns of one day take different angles
    if v.get("angle_per_day") and (plan.get("lead") or {}).get("angle"):
        ang = plan["lead"]["angle"]
        twin = [d.get("id") for d in series_plans(sid, rid, days=0) if (d.get("lead") or {}).get("angle") == ang]
        if twin:
            out.append(f"{twin[0]} already takes the '{ang}' angle today. Give this breakdown another angle ({', '.join(series.get('angles') or [])}).")


def films_lately(date, days, series_id="movie-updates", skip_id=""):
    """Films the series covered in the last `days` days (and today), from the plans on disk: {film key: [reel ids]}."""
    import datetime as _dt
    out = {}
    try:
        d0 = _dt.date.fromisoformat(date)
    except ValueError:
        return out
    for k in range(days + 1):
        folder = ROOT / "plans" / (d0 - _dt.timedelta(days=k)).isoformat()
        for f in sorted(folder.glob("*.json")) if folder.exists() else []:
            try:
                p = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            rid = str(p.get("id") or p.get("reel_id") or f.stem)
            if p.get("series") != series_id or rid == skip_id:
                continue
            key = film_key((p.get("lead") or {}).get("film")) or rid.split("update-", 1)[-1]
            out.setdefault(key, []).append(rid)
    return out


def film_key(name):
    return re.sub(r"[^a-z0-9]+", "-", str(name or "").lower()).strip("-")


def check_variety(plan, series):
    """Movie updates (Harish, 19 Nov): the same film at most once in `variety.film_days` days, unless real new news."""
    v = series.get("variety")
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if not v or rid[:10] < "2026-11-20":
        return []
    lead = plan.get("lead") or {}
    film = film_key(lead.get("film"))
    if not film:
        return ["Name the film in lead.film, so the page does not repeat one film (variety rule)."]
    seen = films_lately(rid[:10], int(v.get("film_days", 3)), plan.get("series"), rid)
    hits = [r for k, rs in seen.items() for r in rs if k == film or k.startswith(film + "-")]
    if hits and not str(lead.get("new_event") or "").strip():
        return [f"{lead.get('film')} was already covered lately ({', '.join(hits[:3])}). Pick another film, or write the real new news in lead.new_event."]
    return []


def source_of(text):
    """Which studied source a plan names in lead.inspired_by: a name from the niche competitors list, 'own', or None."""
    t = str(text or "").lower()
    if not t.strip():
        return None
    if "own idea" in t or t.strip() == "own":
        return "own"
    from .settings import niche
    for c in sorted((niche().get("competitors") or []), key=lambda c: -len(str(c.get("name", "")))):
        n = str(c.get("name", "")).lower().split(" (")[0]
        if n and n in t:
            return n
    return "other"


def check_rotation(plan, series):
    """Breakdowns rotate their sources (Harish, 19 Nov): not the same source as another breakdown of today or yesterday."""
    days = series.get("source_rotation")
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if days is None or rid[:10] < "2026-11-20" or plan.get("booked"):
        return []
    src = source_of((plan.get("lead") or {}).get("inspired_by"))
    if not src:
        return ["Name the source in lead.inspired_by: a name from the niche competitors list (or 'own idea'), so sources rotate (AGENT.md 10.3)."]
    if src in ("own", "other"):
        return []
    import datetime as _dt
    d0 = _dt.date.fromisoformat(rid[:10])
    for k in range(int(days) + 1):
        folder = ROOT / "plans" / (d0 - _dt.timedelta(days=k)).isoformat()
        for f in sorted(folder.glob("*.json")) if folder.exists() else []:
            try:
                p = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            if p.get("series") == plan.get("series") and str(p.get("id") or f.stem) != rid and source_of((p.get("lead") or {}).get("inspired_by")) == src:
                return [f"{p.get('id') or f.stem} already draws on {src}; pick another source for this breakdown (rotation, AGENT.md 10.3)."]
    return []


def check_spine(plan, series, screens):
    """The spine (AGENT.md 5.7): hook, lead, body, loop, body, loop, body, cta. Each screen names its beat; a beat may take
    more than one screen in a row. Only for series that have a spine, and only for plans made from 20 Nov on."""
    sp = series.get("spine")
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if not sp or rid[:10] < "2026-11-20":
        return []
    E, beats = [], [s.get("beat") for s in screens]
    if any(b is None for b in beats):
        return [f"Every screen names its beat ({', '.join(dict.fromkeys(sp))}); screens without one: "
                f"{', '.join(str(n) for n, b in enumerate(beats, 1) if b is None)} (AGENT.md 5.7)."]
    run = [b for k, b in enumerate(beats) if k == 0 or b != beats[k - 1]]
    if run != sp:
        E.append(f"The beats run {' > '.join(run)}; the spine is {' > '.join(sp)} (AGENT.md 5.7).")
    if beats[0] != "hook" or screens[0].get("kind") != "title":
        E.append("The hook is the title screen.")
    hw = len(str(screens[0].get("voice") or "").split())
    if hw > 12:
        E.append(f"The hook line has {hw} words; 6 to 10 land in 3 seconds.")
    for n, s in enumerate(screens, 1):
        w = len(str(s.get("voice") or "").split())
        if s.get("beat") == "loop" and w > 9:
            E.append(f"Screen {n} (open loop) has {w} words; a loop is a 1-3 s tease (9 words at most).")
        if w > 22:
            E.append(f"Screen {n} has {w} words; 8 to 18 a screen keeps the pace (split it).")
    return E


def check_new_graphics(plan, screens):
    """detail, chain, quote, source and the PART n/of badge: what each needs to draw (templates/README.md)."""
    E = []
    pt = plan.get("part")
    if pt is not None and not (isinstance(pt, list) and len(pt) == 2 and all(isinstance(x, int) for x in pt) and 1 <= pt[0] <= pt[1] <= 3):
        E.append("'part' is a film week's place, [n, of] with of at most 3, e.g. [1, 3] (AGENT.md 5.7).")
    from collections import Counter
    for k, c in Counter(s.get("kind") for s in screens).items():
        if plan.get("template") == "stage" and k not in ("title", "end") and c > 2:
            E.append(f"The '{k}' graphic is used {c} times; at most twice (once, plus one callback). Pick or build an illustration for this idea (AGENT.md 5.8).")
    for n, s in enumerate(screens, 1):
        k = s.get("kind")
        if k == "detail":
            sp = s.get("spot") or {}
            if not s.get("image"):
                E.append(f"Screen {n} (detail): needs the still with the detail in 'image'.")
            if not all(isinstance(sp.get(a), (int, float)) and 0 <= sp[a] <= 1 for a in ("x", "y")):
                E.append(f"Screen {n} (detail): 'spot' is where the detail is in the frame, {{x, y}} from 0 to 1.")
            c = s.get("count")
            if c is not None and not (isinstance(c, list) and len(c) == 2 and 1 <= c[0] <= c[1] <= 5):
                E.append(f"Screen {n} (detail): 'count' is [n, of], e.g. [1, 3].")
            if s.get("label") and _label_words(s["label"]) > 3:
                E.append(f"Screen {n} (detail): the label '{s['label']}' has more than 3 words (AGENT.md 5.8).")
        elif k == "chain":
            st = s.get("steps") or []
            if not 3 <= len(st) <= 5 or not all(isinstance(x, dict) and x.get("label") for x in st):
                E.append(f"Screen {n} (chain): 3 to 5 'steps', each {{label, cue}}; the last one is the payoff.")
            for x in st:
                if isinstance(x, dict) and _label_words(x.get("label")) > 3:
                    E.append(f"Screen {n} (chain): the step '{x.get('label')}' has more than 3 words (AGENT.md 5.8).")
        elif k == "quote":
            if not s.get("name") or not s.get("source"):
                E.append(f"Screen {n} (quote): needs 'name' (who said it) and 'source' (where: interview and year), AGENT.md 5.7.")
            if s.get("phrase") and _label_words(s["phrase"]) > 6:
                E.append(f"Screen {n} (quote): the key phrase has more than 6 words; the rest belongs in the voice.")
        elif k == "source":
            L, R = s.get("left") or {}, s.get("right") or {}
            if not (L.get("title") and R.get("title") and 2 <= len(L.get("beats") or []) <= 4 and 2 <= len(R.get("beats") or []) <= 4):
                E.append(f"Screen {n} (source): 'left' and 'right' each need a 'title' and 2 to 4 'beats' of {{label, cue}}.")
            nb = max(len(L.get("beats") or []), len(R.get("beats") or []))
            for x in s.get("links") or []:
                if not (isinstance(x, dict) and isinstance(x.get("from"), int) and isinstance(x.get("to"), int)
                        and x["from"] < len(L.get("beats") or []) and x["to"] < len(R.get("beats") or [])):
                    E.append(f"Screen {n} (source): each link is {{from: left beat number, to: right beat number, cue}}, counted from 0 (beats: {nb}).")
                    break
        elif k == "scene":
            E += check_scene(s, n)
    return E


def check_scene(s, n):
    """The scene builder (AGENT.md 5.8): props that exist, inside the box, acting on words the voice says."""
    E, voice = [], str(s.get("voice") or "")
    inbox = lambda v: isinstance(v, (int, float)) and -0.05 <= v <= 1.05
    props = s.get("props") or []
    if not 1 <= len(props) <= 8:
        E.append(f"Screen {n} (scene): 1 to 8 'props', each {{icon, x, y}} (templates/README.md).")
    if s.get("ground") is not None and s["ground"] not in SCENE_GROUNDS:
        E.append(f"Screen {n} (scene): ground '{s['ground']}' does not exist. Use one of: {', '.join(sorted(SCENE_GROUNDS))}.")
    ids = set()
    for k, p in enumerate(props, 1):
        if not isinstance(p, dict):
            E.append(f"Screen {n} (scene): prop {k} is not a {{icon, x, y}} object.")
            continue
        if p.get("id"):
            ids.add(p["id"])
        if p.get("icon") not in SCENE_ICONS:
            E.append(f"Screen {n} (scene): prop {k} icon '{p.get('icon')}' is not drawn yet. Use one of: {', '.join(sorted(SCENE_ICONS))}.")
        if not (inbox(p.get("x", .5)) and inbox(p.get("y", .5))):
            E.append(f"Screen {n} (scene): prop {k} 'x' and 'y' are places in the box, from 0 to 1.")
        if p.get("size") is not None and not (isinstance(p["size"], (int, float)) and 0.3 <= p["size"] <= 2.5):
            E.append(f"Screen {n} (scene): prop {k} 'size' runs from 0.3 to 2.5 (1 is a 160 px icon).")
        if p.get("count") is not None and not (isinstance(p["count"], int) and 1 <= p["count"] <= 8):
            E.append(f"Screen {n} (scene): prop {k} 'count' is 1 to 8 copies in a row.")
        if p.get("enter") is not None and p["enter"] not in SCENE_ENTER:
            E.append(f"Screen {n} (scene): prop {k} enters by {', '.join(sorted(SCENE_ENTER))}.")
        if p.get("color") is not None and p["color"] not in SCENE_COLORS:
            E.append(f"Screen {n} (scene): prop {k} colour is one of {', '.join(sorted(SCENE_COLORS))} (the reel's design kit sets the shades).")
        if p.get("label") and _label_words(p["label"]) > 3:
            E.append(f"Screen {n} (scene): the label '{p['label']}' has more than 3 words (AGENT.md 5.8).")
        if "path" in p:
            pa = p["path"]
            if not (isinstance(pa, list) and 2 <= len(pa) <= 8 and all(isinstance(q, list) and len(q) == 2 and inbox(q[0]) and inbox(q[1]) for q in pa)):
                E.append(f"Screen {n} (scene): prop {k} 'path' is 2 to 8 points [x, y] in the box, from 0 to 1.")
        for a in p.get("acts") or []:
            if not isinstance(a, dict) or a.get("do") not in SCENE_ACTS:
                E.append(f"Screen {n} (scene): prop {k} acts by {', '.join(sorted(SCENE_ACTS))}, each {{do, cue}}.")
            elif a["do"] == "swap" and a.get("icon") not in SCENE_ICONS:
                E.append(f"Screen {n} (scene): prop {k} 'swap' needs the new 'icon', one that is drawn.")
        for key in ("move_cue", "label_cue"):
            c = p.get(key)
            if isinstance(c, dict) and c.get("word") and c["word"] not in voice:
                E.append(f"Screen {n} (scene): prop {k} waits for the word '{c['word']}', which the voice line does not say.")
    for l in s.get("links") or []:
        if not isinstance(l, dict) or l.get("from") not in ids or l.get("to") not in ids:
            E.append(f"Screen {n} (scene): a link joins two props by their 'id' ({', '.join(sorted(ids)) or 'no ids yet'}).")
        elif l.get("style") is not None and l["style"] not in SCENE_LINKS:
            E.append(f"Screen {n} (scene): a link's style is one of {', '.join(sorted(SCENE_LINKS))}.")
        elif l.get("label") and _label_words(l["label"]) > 3:
            E.append(f"Screen {n} (scene): the link label '{l['label']}' has more than 3 words.")
    fo = s.get("focus")
    if fo is not None and not (isinstance(fo, dict) and (fo.get("on") in ids or (isinstance(fo.get("on"), list) and len(fo["on"]) == 2))
                               and 1 <= float(fo.get("to", 1.3)) <= 1.8):
        E.append(f"Screen {n} (scene): 'focus' is {{on: a prop id or [x, y], to: 1.1 to 1.8, cue}}.")
    c = s.get("counter")
    if c is not None:
        if not (isinstance(c, dict) and isinstance(c.get("to"), (int, float))):
            E.append(f"Screen {n} (scene): 'counter' is {{from, to, unit, cue}} with numbers.")
        elif "₹" in str(c.get("unit", "")) and not re.search(r"(?i)\b(cr|crore|lakh|l)\b", str(c.get("unit", ""))):
            E.append(f"Screen {n} (scene): the ₹ sign is only for money in crore or lakh (AGENT.md 5.7).")
    sc = s.get("slam_cue")
    if isinstance(sc, dict) and sc.get("word") and sc["word"] not in voice:
        E.append(f"Screen {n} (scene): the slam waits for the word '{sc['word']}', which the voice line does not say.")
    return E


def check_point(plan, series, screens):
    """One clear point, facts line by line, no formula phrases (Harish, 22 Nov; AGENT.md 5.7). Replaces the spine for plans
    from the date in the series card (`one_point.since`), so older plans are not held by a newer rule."""
    op = series.get("one_point") or {}
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if not op or rid[:10] < str(op.get("since", "9999")):
        return []
    E, lead = [], plan.get("lead") or {}
    point = str(lead.get("point") or "").strip()
    if not point:
        E.append("Write the reel's one point first, in 'lead.point': one sentence, what the viewer knows after watching (AGENT.md 5.7).")
    else:
        if len(point.split()) > int(op.get("point_words", 25)):
            E.append(f"'lead.point' has {len(point.split())} words; say the point in one sentence of {op.get('point_words', 25)} words or fewer. If it does not fit, the topic is not ready.")
        if len([x for x in re.split(r"[.!?](?:\s|$)", point) if x.strip()]) > 1:
            E.append("'lead.point' is more than one sentence. One point, one sentence.")
    srcs = lead.get("sources") or []
    if len(srcs) < int(op.get("min_sources", 2)):
        E.append(f"A breakdown checks its facts in at least {op.get('min_sources', 2)} sources; 'lead.sources' lists {len(srcs)}.")
    for k, sc in enumerate(screens, 1):
        if sc.get("kind") == "end":
            continue
        v = sc.get("src")
        ok = v == "analysis" or (isinstance(v, int) and 0 <= v < len(srcs)) or \
            (isinstance(v, list) and v and all(isinstance(x, int) and 0 <= x < len(srcs) for x in v))
        if not ok:
            E.append(f"Screen {k}: name where its fact comes from in 'src' (the number of the link in lead.sources, counted from 0, "
                     "or \"analysis\" for our own reasoning that adds no new fact). A claim without a source is cut.")
    text = json.dumps(screens, ensure_ascii=False).lower()
    for ph in series.get("avoid_phrases") or []:
        if str(ph).lower() in text:
            E.append(f"'{ph}' is a formula phrase (series card avoid_phrases). Tell this film's point in its own words (AGENT.md 5.7).")
    hero = series.get("hero_kinds") or []
    if hero and not any(sc.get("kind") in hero for sc in screens):
        E.append(f"Every breakdown has one hero visual drawn for its film: a 'scene' (the scene builder), or {', '.join(h for h in hero if h != 'scene')} "
                 "when one shows the thing itself (AGENT.md 5.8).")
    return E


def critics_cfg():
    try:
        return load_yaml((niche_dir() / "knowledge" / "critics.yaml").relative_to(ROOT)) or {}
    except Exception:
        return {}


def trusted_match(name, cfg):
    """The trusted reviewer a plan's name or outlet stands for (critics.yaml `match`), or None."""
    n = re.sub(r"[^a-z ]+", " ", str(name or "").lower()).strip()
    for c in cfg.get("trusted") or []:
        keys = [str(c.get("name", "")).lower()] + [str(m).lower() for m in c.get("match") or []]
        if any(k and (k == n or re.search(r"\b" + re.escape(k) + r"\b", n)) for k in keys):
            return c.get("name")
    return None


def rating_score(rating, cfg):
    """The combined score out of 5, worked out by code (AGENT.md 10.5): own stars as given, a verbal word by the fixed scale."""
    scale, vals = cfg.get("verbal_scale") or {}, []
    for c in rating.get("critics") or []:
        if isinstance(c.get("stars"), (int, float)) and 0 <= c["stars"] <= 5:
            vals.append(float(c["stars"]))
        elif c.get("verbal") in scale:
            vals.append(float(scale[c["verbal"]]))
    return (round(sum(vals) / len(vals) + 1e-9, 1), len(vals)) if vals else (None, 0)


def verdict_for(score, cfg):
    for v in sorted(cfg.get("verdicts") or [], key=lambda v: -float(v.get("min", 0))):
        if score >= float(v.get("min", 0)):
            return v
    return {}


def check_rating(plan, series, screens):
    """Quick and Trusted Reviews (Harish, 22 Nov; AGENT.md 10.5): the rating block, the score and the answer by code."""
    kind = series.get("rating")
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if not kind or rid[:10] < "2026-11-23":
        return []
    cfg, E = critics_cfg(), []
    rt = plan.get("rating") or {}
    crit = rt.get("critics") or []
    srcs = (plan.get("lead") or {}).get("sources") or []
    scale = cfg.get("verbal_scale") or {}
    if not crit:
        return ["A review carries a 'rating' block: critics [{name, outlet, stars (0-5) or verbal (" + ", ".join(scale) + "), quote, src}] (AGENT.md 10.5)."]
    names = []
    for k, c in enumerate(crit, 1):
        if not c.get("name") or not c.get("outlet"):
            E.append(f"Rating critic {k}: give the 'name' and the 'outlet'.")
        if not (isinstance(c.get("stars"), (int, float)) and 0 <= c["stars"] <= 5) and c.get("verbal") not in scale:
            E.append(f"Rating critic {k} ({c.get('name')}): give their own 'stars' (0-5) or a 'verbal' word: {', '.join(scale)}.")
        if not (isinstance(c.get("src"), int) and 0 <= c["src"] < len(srcs)):
            E.append(f"Rating critic {k} ({c.get('name')}): 'src' is the number of the link to their review in lead.sources (from 0).")
        if c.get("quote") and _label_words(c["quote"]) > 8:
            E.append(f"Rating critic {k}: the quote has more than 8 words.")
        names.append(trusted_match(c.get("name"), cfg) or trusted_match(c.get("outlet"), cfg))
    if kind == "trusted":
        bad = [c.get("name") for c, n in zip(crit, names) if not n]
        if bad:
            E.append(f"A Trusted Review uses only the trusted reviewers (knowledge/critics.yaml); not on the list: {', '.join(map(str, bad))}.")
        got = len({n for n in names if n})
        if got < int(cfg.get("min_trusted", 3)):
            E.append(f"A Trusted Review needs at least {cfg.get('min_trusted', 3)} trusted reviewers; this one has {got}. Wait until more are in.")
    elif len(crit) < int(cfg.get("min_quick", 2)):
        E.append(f"A Quick Review needs at least {cfg.get('min_quick', 2)} named reviews for its early rating; this one has {len(crit)}.")
    score, n = rating_score(rt, cfg)
    if score is None:
        return E
    v = verdict_for(score, cfg)
    if rt.get("score") != score:
        E.append(f"The combined score works out to {score} (the average of {n} reviews); put \"score\": {score} in 'rating' and on the stars screen.")
    if rt.get("verdict") != v.get("word"):
        E.append(f"A score of {score} means {v.get('word')} ({v.get('line')}); put \"verdict\": \"{v.get('word')}\" in 'rating' and on the stars screen.")
    st = [x for x in screens if x.get("kind") == "stars"]
    if not st:
        E.append("Add the 'stars' screen right after the title: the score out of 5 and the answer (templates/README.md, Verdict).")
    else:
        x = st[0]
        if x.get("score") != score or x.get("verdict") != v.get("word") or x.get("line") != v.get("line"):
            E.append(f"The stars screen shows score {x.get('score')} / {x.get('verdict')} / {x.get('line')}; it must be {score} / {v.get('word')} / {v.get('line')}.")
        if screens.index(x) > 1:
            E.append("The stars screen comes right after the title: the answer first.")
    return E


def cooling(series, rid, tpl="stage"):
    """Stock graphics still cooling down (series card graphics_cooldown, AGENT.md 5.8): {kind: the plan that used it}."""
    cd = series.get("graphics_cooldown") or {}
    if not cd:
        return {}
    last = recent_plans(tpl, rid, max(int(v) for v in cd.values()))
    out = {}
    for kind, n in cd.items():
        for d in last[:int(n)]:
            if kind in [x.get("kind") for x in d.get("screens") or []]:
                out[kind] = d.get("id") or d.get("reel_id")
                break
    return out


def check_cooldown(plan, series, screens):
    op = series.get("one_point") or {}
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if not op or rid[:10] < str(op.get("since", "9999")) or not DATED_ID.match(rid):
        return []
    if not ((mirror().get("settings") or {}).get("unique_designs") or {}).get("enabled", True):
        return []
    used, E = cooling(series, rid, plan.get("template") or series.get("template") or "stage"), []
    cd = series.get("graphics_cooldown") or {}
    for kind in dict.fromkeys(sc.get("kind") for sc in screens):
        if kind in used and AT_MAKE:                    # decided while planning; a planned reel is never held for it (30 Nov)
            print(f"note: the '{kind}' graphic was still cooling down ({used[kind]})", file=sys.stderr)
        elif kind in used:
            E.append(f"The '{kind}' graphic is cooling down: {used[kind]} used it, and it may come back after {cd[kind]} other breakdown"
                     f"{'s' if int(cd[kind]) != 1 else ''} (AGENT.md 5.8). Show this idea with a scene drawn for this film instead.")
    return E


MONEY_UNIT = re.compile(r"(?i)^\s*(cr|crore|crores|l|lakh|lakhs|k|m|mn|b|bn)\b\+?")
MONEY_WORDS = re.compile(r"(?i)(₹|\brs\.?\s?\d|\brupees?\b|\bcrores?\b|\bcr\b|\blakhs?\b|box office|collections?\b|\bgross\b|\bnet\b|budget|salary|"
                         r"remuneration|\bprice|ticket|\bearn|\brights\b|\bdeal\b|worldwide|overseas|opening|business|கோடி|வசூல்|லட்சம்|பட்ஜெட்|சம்பளம்)")
RUPEE_NOT_MONEY = re.compile(r"(?i)₹\s*[\d.,]+\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|days?\b|films?\b|movies?\b|screens?\b|years?\b|yrs?\b|"
                             r"mins?\b|minutes|hours?\b|hrs?\b|shows?\b|theatres?\b|%|x\b|times\b|languages?\b|views\b|million views|likes\b|songs?\b|"
                             r"weeks?\b|th\b|st\b|nd\b|rd\b|நாள்|படங்கள்)")
MONEY_SINCE = "2026-11-30"


def _strings(o, skip=("image", "src", "posters", "track", "in", "kind", "fetch")):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in skip:
                yield from _strings(v, skip)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v, skip)


def check_money(plan, tpl, rid):
    """The ₹ sign only for money (Harish, 19 and 29 Nov; AGENT.md 5.3): never on a date, a day count or a film count; a money
    unit only on a money fact; from 30 Nov every number, bars and ladder screen names its unit."""
    E = []
    lead = plan.get("lead") or {}
    lead_text = " ".join(str(lead.get(k) or "") for k in ("topic", "point", "new_event", "film"))
    for n, s in enumerate(plan.get("screens") or [], 1):
        for t in _strings(s):
            m = RUPEE_NOT_MONEY.search(t)
            if m:
                E.append(f"Screen {n}: '{m.group(0).strip()}' puts the ₹ sign on something that is not money (a date, a day or a count). "
                         "The ₹ is only for money (AGENT.md 5.3).")
        if tpl == "bulletin" and s.get("kind") in ("race", "rocket", "speedo") and rid[:10] >= "2026-12-02":
            parts = [s] + [x for x in (s.get("lanes") or s.get("stops") or []) if isinstance(x, dict)]
            for x in parts:
                u = x.get("unit", s.get("unit"))
                if u is not None and MONEY_UNIT.match(str(u)) and x.get("money", s.get("money")) is None:
                    E.append(f"Screen {n} ({s['kind']}): the unit '{u}' could be rupees or a count; say money: true for rupees, "
                             "money: false for views, likes or tickets (otherwise views show a ₹).")
                    break
            if any(x.get("money", s.get("money")) is True for x in parts) and not MONEY_WORDS.search(" ".join(_strings(s)) + " " + lead_text):
                E.append(f"Screen {n} ({s['kind']}): it shows ₹, but nothing on the screen or in the lead says this is money.")
        if tpl != "bulletin" or s.get("kind") not in ("number", "bars", "ladder"):
            continue
        units = [b.get("unit", s.get("unit")) for b in s.get("items") or []] if s.get("kind") == "bars" else [s.get("unit")]
        if rid[:10] >= MONEY_SINCE and any(u is None for u in units):
            E.append(f"Screen {n} ({s['kind']}): name the unit in 'unit' (\" CR\", \" L\" for money; \" DAYS\", \" SCREENS\", \" FILMS\", \"%\" for the rest). "
                     "Without it the screen shows ₹ … CR (Harish, 29 Nov).")
        money = [s.get("money") if s.get("money") is not None else bool(MONEY_UNIT.match(" CR" if u is None else str(u))) for u in units]
        context = " ".join(_strings(s)) + " " + lead_text
        if any(money) and not MONEY_WORDS.search(context):
            E.append(f"Screen {n} ({s['kind']}): it shows ₹ and a money unit, but nothing on the screen or in the lead says this is money "
                     "(box office, gross, budget, salary, price, rights...). Give a count its own unit, e.g. \" DAYS\", or say what the money is.")
    return E


SOURCE_LINE = re.compile(r"\b(figures?|sources?|data|via|according to|reported by|per)\b\s*[:·-]?", re.I)


def check_originality(plan, tpl, screens, rid, voiced):
    """Instagram's test: remove our part and is the reel still the same? Then it is not original and the whole account loses
    reach. So: our angle, our own screens or voice, a film still only as a small tile for a moment, sources named.
    Settings in config/engine.yaml `originality`. Returns (errors, notes); outside strict_series every error becomes a note."""
    O = ENGINE.get("originality") or {}
    if not O or plan.get("reference") or rid[:10] < str(O.get("since", "2026-12-01")):
        return [], []
    sid = str(plan.get("series") or "")
    E = []
    ours = plan.get("backdrop") == "ours"
    if tpl == "bulletin":
        if sid in (O.get("own_backdrop_series") or []) and not ours:
            E.append("Original content: this look must draw its own background (\"backdrop\": \"ours\"). A full-screen still or "
                     "poster with our text on top reads as someone else's picture to Instagram (AGENT.md 5.10 #11).")
        data = sum(1 for s in screens if s.get("kind") in ("number", "bars", "ladder") + FUN_SCENES)
        if data < int(O.get("data_screens_min", 2)):
            E.append(f"Original content: only {data} number, bars, ladder or playful-scene screens; at least {O.get('data_screens_min', 2)} "
                     "of our own charts carry the reel (AGENT.md 5.10 #11).")
        if ours:
            mx, shown = float(O.get("still_max_s", 3)), 0
            for n, s in enumerate(screens, 1):
                if s.get("kind") == "end" or not s.get("image"):
                    continue
                t = float(s.get("still_s", 2.4))
                if t > 0:
                    shown += 1
                if t > mx:
                    E.append(f"Screen {n}: the film still shows {t:g} s; at most {mx:g} s, as a small tile (AGENT.md 5.10 #11).")
            if shown > int(O.get("still_screens_max", 2)):
                E.append(f"Original content: the film still shows on {shown} screens; at most {O.get('still_screens_max', 2)}. "
                         "Set 'still_s': 0 on the others (AGENT.md 5.10 #11).")
    if not voiced and not ours and not E:
        E.append("Original content: no voice and no background of our own, so the pictures are someone else's with our text on "
                 "top. Add our voice or draw our own screens (AGENT.md 5.10 #11).")
    if sid in (O.get("angle_series") or []):
        lead = plan.get("lead") or {}
        angle = str(lead.get("analysis") or lead.get("angle") or "")
        if _words(angle) < int(O.get("angle_min_words", 8)):
            E.append("Original content: write our angle in 'lead.analysis' (a comparison, record, pattern or why the news did not "
                     "say, in our words). Repeating the news is not original (AGENT.md 5.10 #11).")
        if O.get("sources_in_caption", True):
            pk = plan.get("package") or {}
            cap = pk.get("caption") or (plan.get("caption") or {}).get("text") or ""
            cap = " ".join(cap) if isinstance(cap, list) else str(cap)
            if not SOURCE_LINE.search(cap):
                E.append("Original content: name the sources in the caption, e.g. 'Figures: Koimoi, Sacnilk, 1 Dec' (AGENT.md 5.10 #11).")
    if sid in (O.get("strict_series") or []):
        return E, []
    return [], [e + " (A note for now: this series is not yet held for it.)" for e in E]


def _slot(p):
    pk = p.get("package") or {}
    return str(pk.get("slot") or (p.get("caption") or {}).get("slot") or p.get("slot") or "99:99")


def _tags(p):
    pk = p.get("package") or {}
    t = pk.get("hashtags") or (p.get("caption") or {}).get("hashtags") or []
    return [str(x).strip().lower() for x in (t if isinstance(t, list) else str(t).split())]


def day_plans(rid, days=1):
    """Plans of this day and the `days` before it (not samples or references), in posting order: (date, slot)."""
    import datetime as _dt
    try:
        d0 = _dt.date.fromisoformat(rid[:10])
    except ValueError:
        return []
    out = []
    for k in range(days + 1):
        folder = ROOT / "plans" / (d0 - _dt.timedelta(days=k)).isoformat()
        for f in sorted(folder.glob("*.json")) if folder.exists() else []:
            try:
                p = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            if p.get("reference") or p.get("reserve") or p.get("dropped"):
                continue
            out.append(p)
    return sorted(out, key=lambda p: (str(p.get("id") or p.get("reel_id") or "")[:10], _slot(p)))


def _before(plan, rid, plans):
    """The plans that post before this one (by date and slot)."""
    me = (rid[:10], _slot(plan))
    return [p for p in plans if (str(p.get("id") or p.get("reel_id") or ""))[:10] + "|" + _slot(p) < me[0] + "|" + me[1]
            and (p.get("id") or p.get("reel_id")) != rid]


def check_hashtags(plan, rid):
    """Harish, 1 Dec: different, topic-specific tags on every post; #fyp and the like at most one, never on two posts in a row."""
    H = ENGINE.get("hashtags") or {}
    tags = _tags(plan)
    if not H or not tags or rid[:10] < str(H.get("since", "2026-12-01")):
        return []
    E, generic = [], {str(g).lower() for g in H.get("generic") or []}
    if len(tags) > int(H.get("max", 5)):
        E.append(f"Hashtags: {len(tags)} tags; at most {H.get('max', 5)} (more reads as spam).")
    gen = [t for t in tags if t in generic]
    topic = [t for t in tags if t not in generic]
    if len(gen) > int(H.get("generic_max", 1)):
        E.append(f"Hashtags: {', '.join(gen)} are all generic; at most {H.get('generic_max', 1)} of #fyp, #viral, #reels and the like.")
    if len(topic) < int(H.get("min_topic", 2)):
        E.append(f"Hashtags: at least {H.get('min_topic', 2)} tags about this reel (the film, the star, the director, the topic).")
    before = _before(plan, rid, day_plans(rid))
    if before:
        prev = _tags(before[-1])
        if H.get("generic_not_twice_in_a_row", True) and gen and any(t in generic for t in prev):
            E.append(f"Hashtags: the post before ({before[-1].get('id')}) already has a generic tag; leave {', '.join(gen)} off this one "
                     "(Harish, 1 Dec: never two in a row).")
        shared = [t for t in tags if t in prev]
        if len(shared) > int(H.get("shared_with_previous_max", 2)):
            E.append(f"Hashtags: {len(shared)} tags are the same as the post before ({', '.join(shared)}); at most "
                     f"{H.get('shared_with_previous_max', 2)}. Use this reel's own film, star and topic.")
    return E


def song_moods():
    """Harish's approved songs and the moods each fits (music.ig_audio.moods), {id: [moods]}."""
    c = ((ENGINE.get("music") or {}).get("ig_audio") or {})
    moods = {str(k): [str(m) for m in v or []] for k, v in (c.get("moods") or {}).items()}
    return {str(i): moods.get(str(i), []) for i in c.get("approved") or []}


def check_song(plan, rid):
    """Instagram's song: never one Harish blocked, and one song on at most one reel a day. From 2 Dec (Harish: a spoof
    again, and songs that do not fit): only a song he approved (music.ig_audio.approved, by its Instagram id), and the
    plan names the reel's mood (ig_audio.mood), which must be one the song fits; or no song: {"none": "why"}."""
    a = plan.get("ig_audio")
    c = ((ENGINE.get("music") or {}).get("ig_audio") or {})
    E = []
    if c.get("approved_only") and rid[:10] >= str(c.get("approved_since", "2026-12-02")) and not plan.get("dropped") \
            and (c.get("series") == "all" or plan.get("series") in (c.get("series") or [])):
        ok = song_moods()
        names = "; ".join(f"{i} ({', '.join(m) or 'no mood set'})" for i, m in ok.items()) or "none yet"
        if a is None or (isinstance(a, dict) and not (a.get("id") or a.get("none"))) or not isinstance(a, dict):
            E.append("Song: name an approved song by its id with the reel's mood, \"ig_audio\": {\"id\": \"<id>\", \"mood\": \"<mood>\"}, "
                     f"or {{\"none\": \"why\"}} when none fits. Approved: {names} (Harish, 2 Dec: never a spoof, only hits that fit).")
        elif a.get("id"):
            aid = str(a["id"])
            if aid not in ok:
                E.append(f"Song: {a.get('song') or aid} is not on Harish's approved list (an Instagram upload can be a spoof). "
                         f"Use one of: {names}, or {{\"none\": \"why\"}}.")
            elif not a.get("mood") or str(a.get("mood")) not in ok[aid]:
                E.append(f"Song: say the reel's mood in ig_audio.mood; {a.get('song') or aid} fits {', '.join(ok[aid]) or 'nothing yet'} "
                         "(Harish, 2 Dec: the song must fit the mood). If the reel's mood is not one of these, use another song or none.")
            else:                                  # Harish, 2 Dec: "keep adding diversity to the songs you pick"
                mood, me = str(a.get("mood")), plan.get("id") or plan.get("reel_id")
                used = {str((p.get("ig_audio") or {}).get("id")) for p in day_plans(rid, days=1)
                        if isinstance(p.get("ig_audio"), dict) and (p.get("id") or p.get("reel_id")) != me}
                other = [i for i, m in ok.items() if i != aid and mood in m and i not in used]
                if aid in used and other:
                    E.append(f"Song: {a.get('song') or aid} already played today or yesterday; for variety take {other[0]}, which also "
                             f"fits {mood} (Harish, 2 Dec: keep the songs diverse).")
    if not isinstance(a, dict) or not (a.get("id") or a.get("song")):
        return E
    if c.get("voiced_instrumental_only") and (plan.get("voice") or {}).get("on") \
            and str(a.get("id") or "") not in {str(v) for v in c.get("instrumental") or []}:
        E.append(f"Song: {a.get('song') or a.get('id')} has singing, and this reel speaks: the words clash (Harish, 5 Dec: Monica under "
                 "the Rajini voiceover). A reel with our voice takes only an instrumental song ("
                 + ", ".join(str(v) for v in c.get("instrumental") or []) + ") or {\"none\": \"our voice leads\"}; our own free music plays.")
    if a.get("id") and str(a["id"]) in {str(v) for v in c.get("blocked") or []}:
        E.append(f"Song: '{a.get('song') or a['id']}' is on Harish's blocked list (a spoof or a song he did not want). Pick another.")
    if c.get("one_per_day", True):
        key = str(a.get("id") or "").strip() or _key_song(a.get("song"))
        for p in day_plans(rid, days=0):
            b = p.get("ig_audio")
            if (p.get("id") or p.get("reel_id")) == rid or not isinstance(b, dict):
                continue
            if key and key in (str(b.get("id") or "").strip(), _key_song(b.get("song"))):
                E.append(f"Song: '{a.get('song') or key}' already plays on {p.get('id')} today; one song on one reel a day.")
                break
    return E


def _key_song(x):
    return re.sub(r"[^a-z0-9]+", "", str(x or "").lower())


_NOT_READ = {"voice", "voice_tg", "voice_drop", "kind", "in", "in_d", "image", "color", "bg", "fx", "fy", "zoom", "unit", "sfx", "bg_word", "still_label",
             "glow", "family", "win", "type", "money", "backdrop", "still_s", "y", "size", "vs_y", "vs_size", "dur", "at",
             "land", "x", "w", "h", "edge", "stay", "show", "still_face"}


def _words(x, key=None):
    if key in _NOT_READ:
        return 0
    if isinstance(x, str):
        return sum(1 for w in x.split() if any(c.isalnum() for c in w))   # emoji, ₹ and · are not words
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return 1
    if isinstance(x, list):
        return sum(_words(v) for v in x)
    if isinstance(x, dict):
        return sum(_words(v, k) for k, v in x.items())
    return 0


def check_pacing(plan, tpl, screens, rid):
    """Harish, 1 Dec: the reel went by too fast to read. Each screen gets lead-in time plus time to read its words
    (config/engine.yaml `pacing`); a match gets a few seconds per round and time for the result."""
    P = ENGINE.get("pacing") or {}
    if not P or rid[:10] < str(P.get("since", "2026-12-01")) or tpl not in (P.get("templates") or []):
        return []
    wps, lead, floor = float(P.get("words_per_s", 3.5)), float(P.get("lead_s", 1.2)), float(P.get("min_screen_s", 2.5))
    per, tail = float(P.get("match_round_s", 2.6)), float(P.get("match_tail_s", 2.5))
    E = []
    for n, s in enumerate(screens, 1):
        dur = s.get("dur")
        if dur is None:
            continue
        kind, mins = s.get("kind"), P.get("scene_min_s") or {}
        if kind in ("match", "fight", "tug"):
            need = per * max(1, len(s.get("rounds") or [])) + tail
        elif kind == "rocket":
            need = max(floor, float(P.get("rocket_lead_s", 2.6)) + float(P.get("rocket_stop_s", 1.4)) * len(s.get("stops") or []),
                       lead + _words(s) / wps)
        else:
            need = max(floor, float(mins.get(kind, 0)), lead + _words(s) / wps)
        if float(dur) + .05 < need:
            E.append(f"Screen {n} ({s.get('kind')}): {dur} s is too fast to read; give it at least {need:.1f} s (reading pace).")
    return E


_EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2194-\u21FF]")


def check_hook(plan, screens, rid):
    """Harish, 1 Dec, for Movie Updates from 2 Dec: the hook carries an emoji (🔥 for the stars, etc.), a versus angle
    opens on the two faces and a huge VS (title.vs), and every update names its Instagram song (ig_audio)."""
    H = ENGINE.get("hook_rules") or {}
    if not H or plan.get("dropped") or (plan.get("reserve") and not H.get("reserves", True)) \
            or rid[:10] < str(H.get("since", "2026-12-02")) or plan.get("series") not in (H.get("series") or []):
        return []
    E = []
    t = screens[0] if screens else {}
    text = " ".join(str(l.get("text", "")) for l in (t.get("lines") or []))
    if H.get("emoji") and not _EMOJI.search(text):
        E.append("Hook: put one emoji on the title lines (e.g. 🔥 for a star, 💘 for a romance) (Harish, 1 Dec).")
    if rid[:10] >= str(H.get("crazy_since", "2026-12-02")):
        hype = [str(w).upper() for w in H.get("hype_words") or []]
        up = re.sub(r"\s+", " ", text.upper())
        if hype and not any(re.search(r"(?<![A-Z0-9])" + re.escape(w) + r"(?![A-Z0-9])", up) for w in hype):
            E.append("Hook: make the title crazy, like TAMIL SONG WAR 🔥 or BOX OFFICE BEAST: use one of " + ", ".join(hype[:14])
                     + "... (Harish, 2 Dec).")
        b = t.get("burst")
        if H.get("burst") and plan.get("experiment") != "poster-voice" and not (b and (isinstance(b, str) or (isinstance(b, dict) and b.get("emoji")))):
            E.append("Hook: emojis pop all around the title (title.burst, e.g. \"🔥🔥💥\" or {\"emoji\": [\"🔥\", \"💥\"], \"n\": 7}) "
                     "(Harish, 2 Dec: multiple fire signs appear).")
    if H.get("versus_needs_vs") and (plan.get("lead") or {}).get("angle_type") == "versus" and not t.get("vs"):
        E.append("Hook: a versus angle opens on the two faces and a huge VS (title.vs with left and right) (Harish, 1 Dec).")
    if H.get("song") and not plan.get("ig_audio"):
        E.append("Song: name the Instagram song in ig_audio, a hit that fits the mood (Harish, 1 Dec).")
    return E


def check_fun_scene(plan, tpl, screens, rid):
    """Harish, 2 Dec: every update gets its own viral scene, like the tennis match. One playful scene drawn by us
    (fun_scenes.kinds: match, fight, tug, race, rocket, speedo, levelup), a different one from the day's other updates and
    from the last few updates. Reserves need one too. Once planned, a repeat is only noted (never held at Make)."""
    F = ENGINE.get("fun_scenes") or {}
    if not F or tpl != "bulletin" or plan.get("dropped") or plan.get("reference") \
            or rid[:10] < str(F.get("since", "2026-12-02")) or plan.get("series") not in (F.get("series") or []):
        return [], []
    E, W = [], []
    kinds = [str(k) for k in F.get("kinds") or FUN_SCENES]
    mine = [s.get("kind") for s in screens if s.get("kind") in kinds]
    if not mine:
        E.append("Scene: every update turns its numbers into one playful scene people stop for, like the tennis match "
                 f"(Harish, 2 Dec): one of {', '.join(kinds)}, the one that fits the story (templates/README.md).")
        return E, W
    out = W if (AT_MAKE or plan.get("reserve")) else E
    me = plan.get("id") or plan.get("reel_id")
    same = [p for p in day_plans(rid, days=2) if p.get("series") == plan.get("series") and (p.get("id") or p.get("reel_id")) != me]
    today = {s.get("kind"): p.get("id") for p in same if str(p.get("id") or "")[:10] == rid[:10] for s in p.get("screens") or []}
    for k in mine:
        if F.get("unique_per_day", True) and k in today:
            out.append(f"Scene: the {k} is already on {today[k]} today. Each update gets its own scene (Harish, 2 Dec); "
                       f"take another: {', '.join(x for x in kinds if x not in today)}.")
            return E, W
    last = _before(plan, rid, same)[-int(F.get("not_in_last", 3)):]
    for k in mine:
        hit = [p.get("id") for p in last if k in {s.get("kind") for s in p.get("screens") or []}]
        if hit:
            out.append(f"Scene: the {k} was on {hit[-1]}, one of the last {F.get('not_in_last', 3)} updates. Take another, so no two "
                       "updates in a row look alike (Harish, 2 Dec).")
            break
    return E, W


_SCREEN_TEXT = ("text", "lines", "question", "sub", "cta", "note", "kicker", "heading", "result", "tag", "label", "echo",
                "shout", "slam_text", "phrase", "recap", "save", "unlocks", "name")


def _texts(x, key=None):
    """Every piece of words a viewer reads in a plan part (screens, caption, first comment), not the spoken lines."""
    if isinstance(x, str):
        return [x] if key in _SCREEN_TEXT or key is None else []
    if isinstance(x, list):
        return [t for v in x for t in _texts(v, key)]
    if isinstance(x, dict):
        return [t for k, v in x.items() for t in _texts(v, k)]
    return []


def heard_lines(s):
    """A screen's spoken line as it is heard: the Tamil and Tanglish words minus "voice_drop" (an ask cut out of an older
    take, engine/render/audio.py drop_words; Harish, 3 Dec)."""
    ta, tg = str(s.get("voice") or "").split(), str(s.get("voice_tg") or "").split()
    gone = set()
    for d in s.get("voice_drop") or []:
        P = str((d or {}).get("ta") or "").split()
        a = next((a for a in range(len(ta) - len(P) + 1) if P and ta[a:a + len(P)] == P), None)
        if a is not None:
            gone |= set(range(a, a + len(P)))
    return [" ".join(w for k, w in enumerate(x) if k not in gone) for x in (ta, tg)]


def check_stay_green(plan, tpl, screens, rid):
    """Harish, 3 Dec: Instagram stopped recommending the page for unoriginal content (the 08:30 update: YouTube's thumbnail,
    which is the official poster, and "TAG YOUR FRIDAY GANG"). From config stay_green.since, for every series:
    no YouTube thumbnail as a picture (only frames from inside the video: maxres1/2/3, or official stills); no ask on screen,
    in the caption or in the first comment (Meta never recommends engagement bait; a plain question is fine); a movie
    update opens on the face badge (title hook "badge", or a VS of two badges); an Instagram song covers a music-only reel."""
    G = ENGINE.get("stay_green") or {}
    if not G or plan.get("reference") or plan.get("dropped") or rid[:10] < str(G.get("since", "9999")):
        return []
    E = []
    test = poster_test(plan, rid, G)          # Harish, 5 Dec (AGENT.md 5.10 #16): one named update tests a poster with our voice
    if isinstance(test, str):
        return [test]
    bad = {str(f) for f in G.get("thumbnail_frames") or []}
    for k, a in (plan.get("assets") or {}).items():
        fr = str(((a or {}).get("fetch") or {}).get("frame") or "")
        src = str((a or {}).get("src") or "")
        if fr in bad or any(src.endswith(f"_{b}.jpg") for b in bad):
            E.append(f"Pictures: '{k}' is YouTube's thumbnail ({fr or src.rsplit('_', 1)[-1]}): that is the official poster, the art "
                     "Instagram matches most (Harish, 3 Dec). Use a frame from inside the video (maxres1, maxres2, maxres3) or an official still.")
    pats = [re.compile(x, re.I) for x in G.get("asks") or []]
    pk = plan.get("package") or {}
    for where, texts in (("on screen", _texts(screens)), ("in the caption", _texts(pk.get("caption"))),
                         ("in the first comment", _texts(pk.get("first_comment"))),
                         ("in the voice", [t for x in screens if isinstance(x, dict) for t in heard_lines(x) if t])):
        for t in texts:
            hit = next((m.group(0) for p in pats for m in [p.search(t)] if m), None)
            if hit:
                E.append(f"No asks: \"{t}\" {where} asks people to act (\"{hit}\"). Meta never shows a reel that asks for tags, sends, "
                         "comments, follows or votes to non-followers (Harish, 3 Dec). Ask a plain question, or state a fact "
                         "(the end card's \"note\", e.g. \"IN CINEMAS 4 DEC\").")
                break
    for n, x in enumerate(screens):
        for d in (x.get("voice_drop") or []) if isinstance(x, dict) else []:
            P, W = str((d or {}).get("ta") or "").split(), str(x.get("voice") or "").split()
            if not P or not any(W[a:a + len(P)] == P for a in range(len(W) - len(P) + 1)):
                E.append(f"Screen {n}: voice_drop '{(d or {}).get('ta')}' is not word for word in its Tamil voice line, so it cannot be cut out.")
    if plan.get("series") in (G.get("own_series") or []) and rid[:10] >= str(G.get("own_since", "9999")):
        E += check_own_update(plan, screens)
    if plan.get("series") in ((G.get("speaks") or {}).get("series") or []) and rid[:10] >= str((G.get("speaks") or {}).get("since", "9999")):
        E += check_speaks(plan, screens)
    if plan.get("series") in ((G.get("faces") or {}).get("series") or []) and rid[:10] >= str((G.get("faces") or {}).get("since", "9999")):
        E += [] if test else check_faces(plan, screens)
    if rid[:10] >= str((G.get("faces") or {}).get("since", "9999")) and not test:
        for k, a in (plan.get("assets") or {}).items():
            if a and not (a.get("fetch") or {}).get("commons") and is_poster(k, a):
                E.append(f"Pictures: '{k}' is a poster. Posters are what Instagram matches first (Harish, 4 Dec): never on any reel.")
        for n, x in enumerate(screens, 1):
            if isinstance(x, dict) and (x.get("poster") or x.get("posters")) and plan.get("template") != "poster-wall":
                E.append(f"Screen {n}: no poster (Harish, 4 Dec); lead with a frame from inside the trailer or our own type.")
    if plan.get("series") in (G.get("badge_series") or []) and screens and not test:
        t = screens[0]
        if t.get("kind") == "title" and not t.get("vs") and t.get("hook") != "badge":
            E.append("Hook: a movie update opens on the face badge: the title has \"hook\": \"badge\", the film's face from a trailer "
                     "frame (\"image\", \"still_face\" 0.6), \"film_name\", our own \"number\" as the hero and 1-2 \"lines\" "
                     "(plans/reference/update-badge.json). Never a big poster card (Harish, 3 Dec).")
    a = plan.get("ig_audio")
    secs = (((ENGINE.get("music") or {}).get("ig_audio") or {}).get("seconds") or {})
    voiced = bool((plan.get("voice") or {}).get("on"))
    if isinstance(a, dict) and a.get("id") and not voiced and str(a["id"]) in secs:
        long = sum(float(x.get("dur") or 0) for x in screens)
        if long and float(secs[str(a["id"])]) < long - 0.5:
            E.append(f"Song: {a.get('song') or a['id']} lasts {secs[str(a['id'])]} s, the reel {long:.0f} s; a music-only reel needs a "
                     "song that covers it (Harish, 3 Dec: too short). Take a longer approved song of the same mood.")
    return E


def poster_test(plan, rid, G):
    """Harish, 5 Dec (AGENT.md 5.10 #16): does our voice alone make a poster reel our own? Only the reels named in
    config stay_green.poster_test.reels may show the film's poster (a "wiki_poster" picture), and only with the voice on
    every screen. Returns True for a named test reel, an error for a plan that asks for the test without being named,
    else False."""
    T = G.get("poster_test") or {}
    asks = plan.get("experiment") == "poster-voice"
    if rid in (T.get("reels") or []):
        return True if asks else False
    return "Experiment: the poster test is only for the reel named in config stay_green.poster_test (Harish, 5 Dec)." if asks else False


def check_own_update(plan, screens):
    """Harish, 4 Dec (AGENT.md 5.10 #14): Instagram stopped recommending the whole account; the three flagged reels were
    movie updates led by a face from the official trailer, with no voice. So a movie update speaks our take on every screen
    (check_speaks) and leads with our own finding: a number we measured or worked out that no source states. Its pictures
    follow check_faces (5.10 #15)."""
    E = []
    f = str((plan.get("lead") or {}).get("finding") or "").strip()
    facts = " ".join(str(x) for x in (plan.get("lead") or {}).get("facts") or [])
    if not f or not re.search(r"\d", f):
        E.append("Our finding: lead.finding is one sentence with a number we measured or worked out ourselves (a gain, a speed, "
                 "a gap, a rank), which no source states. The title and the first voice line lead with it (Harish, 4 Dec).")
    elif f in facts:
        E.append("Our finding: lead.finding repeats a source's fact word for word; work out something of our own from the facts.")
    return E


def check_speaks(plan, screens):
    """Harish, 4 Dec (AGENT.md 5.10 #15): every reel speaks: our take in the free Microsoft voice on every screen, Tamil
    "voice" and Tanglish "voice_tg", with subtitles in their own band. Narration is what makes a reel our own work."""
    E = []
    for n, s in enumerate(screens, 1):
        if isinstance(s, dict) and (not str(s.get("voice") or "").strip() or not str(s.get("voice_tg") or "").strip()):
            E.append(f"Screen {n}: no voice line. Every screen speaks our take: Tamil \"voice\" and Tanglish \"voice_tg\" "
                     "(Harish, 4 Dec: narration makes it our own work).")
    v = plan.get("voice") if isinstance(plan.get("voice"), dict) else {}
    if not v.get("on"):
        E.append("Voice: this reel speaks (\"voice\": {\"on\": true, \"provider\": \"microsoft\", \"voice\": \"ta-IN-ValluvarNeural\"}).")
    elif str(v.get("provider") or "") != "microsoft":
        E.append("Voice: use the free Microsoft voice (\"provider\": \"microsoft\"), so it costs no ElevenLabs credits.")
    if plan.get("subtitles") is False:
        E.append("Voice: the subtitles stay on (remove \"subtitles\": false).")
    return E


POSTER = re.compile(r"poster|first[_-]?look|title[_-]?card", re.I)
VIDEO_FRAME = re.compile(r"_maxres[123]\.jpg$|\.(mp4|mov|webm)$", re.I)


def is_poster(key, a):
    return bool(POSTER.search(str(key)) or POSTER.search(str((a or {}).get("src") or "")))


def check_faces(plan, screens):
    """Harish, 4 Dec (AGENT.md 5.10 #15): posters and the lead actors' faces from the trailer are what Instagram flags on
    updates and reviews. Every picture is either the actor's face from a free Wikimedia Commons photo ("fetch":
    {"commons": "File:..."}, the Engine checks the licence and refuses press photos at Make), credited in the caption, or a
    frame or clip from inside a trailer that shows no lead actor ("shows": "scene": a place, a crowd, an object, an action
    shot). The reel shows the actor's face, unless lead.no_free_face says why no free photo exists."""
    E, faces = [], 0
    cap = " ".join(str(x) for x in ((plan.get("package") or {}).get("caption") or []))
    for k, a in (plan.get("assets") or {}).items():
        a = a or {}
        f = a.get("fetch") or {}
        if f.get("commons"):
            faces += 1
            if not re.match(r"(File|person):\S", str(f["commons"])) or set(f) - {"commons"}:
                E.append(f"Pictures: '{k}' names its free photo as \"fetch\": {{\"commons\": \"person:<the actor's English Wikipedia "
                         "page>\"}} (the Engine finds the page's photo and checks its licence) or {\"commons\": \"File:...\"}, and nothing else.")
            fb = a.get("fallback")
            if fb == "none" and plan.get("template") != "bulletin":
                E.append(f"Pictures: '{k}' may fall back to \"none\" only on an update (the badge then shows the name alone).")
            elif fb and fb != "none" and (fb == k or fb not in (plan.get("assets") or {})):
                E.append(f"Pictures: '{k}' falls back to '{fb}', which is not another picture of this plan.")
            if not str(a.get("credit") or "").strip():
                E.append(f"Pictures: '{k}' needs its \"credit\" (\"Photo: <author>, <licence>, Wikimedia Commons\").")
            elif str(a["credit"]).strip() not in cap:
                E.append(f"Pictures: the caption must carry the photo credit word for word: {a['credit']}")
            continue
        if is_poster(k, a):
            continue                              # refused for every series by check_stay_green
        video = bool(VIDEO_FRAME.search(str(a.get("src") or ""))) or str(f.get("frame") or "") in ("maxres1", "maxres2", "maxres3") \
            or bool(a.get("clip") or f.get("clip"))
        if not video:
            E.append(f"Pictures: '{k}' is not from inside a trailer. Updates and reviews show the actor's face only from a free "
                     "Commons photo, and otherwise frames from inside the trailer (maxres1/2/3 or a clip), never an official still.")
        elif a.get("shows") != "scene":
            E.append(f"Pictures: '{k}' is a trailer frame; it may show places, crowds, objects or action, never a lead actor's face "
                     "(Harish, 4 Dec). Check the frame and mark it \"shows\": \"scene\", or use the actor's Commons photo.")
    if not faces and not str((plan.get("lead") or {}).get("no_free_face") or "").strip():
        E.append("Pictures: show the actor's face from a free Wikimedia Commons photo (title \"image\"), or say in "
                 "lead.no_free_face why none exists (Harish, 4 Dec).")
    return E


def check_cover(plan, screens, rid):
    """Harish, 2 Dec: the thumbnails were weak, the actors too small, and poster words were cut at the card's edges.
    A movie update's title picture (the cover) is cropped to the stars' faces with no poster word inside (its asset's
    "crop", chosen by looking at the picture), or it is a trailer frame with a clear face zoomed onto the faces
    ("still_face" on the title). Returns (errors, notes); at Make it only notes (a planned reel is never held for this)."""
    C = ENGINE.get("cover_rules") or {}
    if not C or plan.get("dropped") or rid[:10] < str(C.get("since", "2026-12-03")) \
            or plan.get("series") not in (C.get("series") or []) or plan.get("experiment") == "poster-voice":
        return [], []
    t = screens[0] if screens else {}
    if t.get("kind") != "title" or t.get("vs") or not t.get("image"):
        return [], []
    out = []
    a = (plan.get("assets") or {}).get(t.get("image")) or {}
    crop, face = a.get("crop"), t.get("still_face")
    if crop:
        try:
            x, y, w, h = (float(v) for v in crop)
            ok = min(x, y) >= 0 and x + w <= 1.001 and y + h <= 1.001 and min(w, h) >= float(C.get("min_crop", 0.3))
        except (TypeError, ValueError):
            ok = False
        if not ok:
            out.append(f"Cover: the title picture's crop {crop} must be [x, y, w, h] inside the picture (0..1), each side at "
                       f"least {C.get('min_crop', 0.3)} of it, or the stars come out blurred.")
    elif face:
        if not 0.3 <= float(face) <= 0.7:
            out.append("Cover: \"still_face\" is the share of the card the faces fill: 0.3 to 0.7 (0.45 is a good close-up).")
    else:
        out.append("Cover: the stars' faces must be big and no poster word cut at the card's edges (Harish, 2 Dec). Look at "
                   "the title picture and give its asset a \"crop\" [x, y, w, h] around the stars' faces with no poster word "
                   "inside (the card shows about the middle three quarters, so a word near an edge gets cut), or use a trailer "
                   "frame with a clear face and set \"still_face\": 0.45 on the title.")
    return ([], out) if AT_MAKE else (out, [])


def check_scoreboard(screens, rid="9999"):
    """Harish, 1 Dec: the reel goes by fast, so a scoreboard is big and simple. Short names, short round labels,
    short numbers, at most 3 rounds; the template draws them large (a running tally and one round at a time)."""
    E = []
    for n, s in enumerate(screens, 1):
        if s.get("kind") not in ("match", "fight", "tug"):
            continue
        rounds = s.get("rounds") or []
        if not 1 <= len(rounds) <= 3:
            E.append(f"Screen {n}: a {s.get('kind')} has 1 to 3 rounds, so the scoreboard stays simple.")
        for side in ("left", "right"):
            nm = str((s.get(side) or {}).get("name") or "")
            if not nm or len(nm) > 10:
                E.append(f"Screen {n}: the {side} name '{nm}' must be 1-10 characters so it reads big.")
        for r in rounds:
            if len(str(r.get("label") or "")) > 16:
                E.append(f"Screen {n}: round label '{r.get('label')}' is over 16 characters; keep it short and big.")
            money = rid[:10] >= "2026-12-02" and (bool(r.get("money")) or bool(re.search(r"₹|\bCR\b|\bcrore", str(r.get("label") or ""), re.I)))
            for side in ("left", "right"):
                v = str(r.get(side) or "")
                if money:   # Harish, 1 Dec: money on a scoreboard reads as money: ₹ in front, CR after
                    if not re.fullmatch(r"₹\s?[\d.,]+\s?(CR|L|K)", v):
                        E.append(f"Screen {n}: round '{r.get('label')}' is money, so write '{v}' like ₹139 CR (₹ in front, CR after).")
                    elif len(v) > 10:
                        E.append(f"Screen {n}: round value '{v}' is too long; round it (e.g. ₹139 CR).")
                elif len(v) > 6:
                    E.append(f"Screen {n}: round value '{v}' is over 6 characters; round it.")
            if r.get("win") not in ("left", "right"):
                E.append(f"Screen {n}: every round names its winner (win: left or right).")
    return E


def check_angle_and_build(plan, tpl, rid):
    """Harish, 1 Dec: the same kind of angle not over and over, and the motion graphics not the same build each time."""
    A = ENGINE.get("angles") or {}
    if not A or rid[:10] < str(A.get("since", "2026-12-01")) or plan.get("series") not in (A.get("series") or []):
        return []
    E = []
    types = list(A.get("types") or [])
    at = str((plan.get("lead") or {}).get("angle_type") or "")
    if at not in types:
        E.append(f"Name the angle in lead.angle_type, one of: {', '.join(types)} (Harish, 1 Dec: angles must vary).")
    same_day = [p for p in day_plans(rid, days=0) if p.get("series") == plan.get("series") and (p.get("id") or p.get("reel_id")) != rid]
    if at and sum(1 for p in same_day if (p.get("lead") or {}).get("angle_type") == at) >= int(A.get("max_per_day", 2)):
        E.append(f"The '{at}' angle is already on {A.get('max_per_day', 2)} updates today. Take another angle.")
    if tpl == "bulletin":
        prev = [p for p in _before(plan, rid, day_plans(rid)) if p.get("series") == plan.get("series") and p.get("template") == "bulletin"]
        mine = [s.get("kind") for s in plan.get("screens") or []]
        for p in prev[-int(A.get("build_window", 2)):]:
            if [s.get("kind") for s in p.get("screens") or []] == mine:
                E.append(f"The screens ({' → '.join(mine)}) are the same build as {p.get('id')}. Change the order or the charts "
                         "(Harish, 1 Dec: the motion graphics must not repeat).")
                break
    return E


def check_first_source(fs):
    """lead.first_source = {"by": <an official channel or account in sources.yaml first_sources / trailers>, "link": <its upload>}."""
    if not isinstance(fs, dict) or not fs.get("by") or not fs.get("link"):
        return "'lead.first_source' is {\"by\": <official channel or account>, \"link\": <the upload's link>}."
    try:
        src = yaml.safe_load((niche_dir() / "knowledge" / "sources.yaml").read_text(encoding="utf-8")) or {}
    except Exception:
        src = {}
    names = {str(c.get("name", "")).lower() for c in ((src.get("first_sources") or {}).get("youtube") or []) + (src.get("youtube_channels") or [])}
    accts = {str(a).lower().lstrip("@") for a in ((src.get("trailers") or {}).get("instagram_accounts") or [])}
    by = str(fs["by"]).strip().lower()
    if by not in names and by.lstrip("@") not in accts:
        return (f"'lead.first_source.by' is '{fs['by']}', which is not an official channel or account in sources.yaml (first_sources.youtube, "
                "trailers.instagram_accounts). Only the official upload is its own proof; otherwise list 2 trusted sources.")
    if not re.match(r"https://(www\.|m\.)?(youtube\.com|youtu\.be|instagram\.com)/", str(fs["link"])):
        return "'lead.first_source.link' must be the YouTube or Instagram link of the official upload."
    return None


def check_look(plan, series):
    """A plan in an approved look, against the standard for every reel (AGENT.md 5.10). Returns (errors, notes)."""
    E, W = [], []
    sid = plan.get("series")
    tpl = plan.get("template") or series.get("template")
    rid = plan.get("id") or plan.get("reel_id") or ""
    if not series:
        E.append(f"Series '{sid}' has no settings card in this niche.")
    if not DATED_ID.match(rid):
        E.append("The plan's 'id' must start with its date, e.g. 2026-11-14-breakdown-kaithi.")
    if series.get("template") and series["template"] != tpl:
        E.append(f"Series '{sid}' has its own look, '{series['template']}'; this plan asks for '{tpl}' (AGENT.md 6.6).")
    screens = plan.get("screens") or []
    if not screens:
        return E + ["The plan has no screens."], W
    kinds = [s.get("kind") for s in screens]
    for n, k in enumerate(kinds, 1):
        if k not in LOOK_KINDS[tpl]:
            E.append(f"Screen {n}: '{k}' is not a screen of the {tpl} look. Use one of: {', '.join(sorted(LOOK_KINDS[tpl]))}.")
    if kinds[0] != "title":
        E.append("Screen 1 must be the title screen: the film and what the reel is, big and clear (AGENT.md 5.3).")
    if kinds[-1] != LAST_KIND.get(tpl, "end"):
        E.append(f"The last screen must be '{LAST_KIND.get(tpl, 'end')}': the send prompt with the page name (AGENT.md 5.3).")

    # value first: the worth-it test is answered before the script (AGENT.md 5.7)
    lead, worth = plan.get("lead") or {}, plan.get("worth_it") or {}
    if not lead.get("topic"):
        E.append("The plan has no 'lead.topic'.")
    if len([v for v in worth.values() if str(v).strip()]) < 2:
        E.append("Answer the worth-it test before the script, in 'worth_it' (AGENT.md 5.7).")
    need = int(series.get("proof_required") or 0)
    if sid == "movie-recommendations" and not lead.get("person"):
        need = 0                                            # proof of the list itself is only for "They recommend"
    fsrc = lead.get("first_source")
    if fsrc:                                                # the official upload is its own proof (AGENT.md 10.2, 29 Nov)
        err = check_first_source(fsrc)
        if err:
            E.append(err)
        else:
            need = min(need, 1)
            if fsrc.get("link") not in (lead.get("sources") or []):
                lead.setdefault("sources", []).append(fsrc.get("link"))
    if need and len(lead.get("sources") or []) < need:
        E.append(f"This series needs {need} trusted sources that agree; 'lead.sources' lists {len(lead.get('sources') or [])}.")

    # screens: how each arrives, sounds, length of each screen, pictures
    assets = plan.get("assets") or {}
    voiced = bool((plan.get("voice") or {}).get("on"))
    for n, s in enumerate(screens, 1):
        if s.get("in") and s["in"] not in TRANSITIONS:
            E.append(f"Screen {n}: transition '{s['in']}' does not exist. Use one of: {', '.join(sorted(TRANSITIONS))}.")
        for fx in s.get("sfx") or []:
            if isinstance(fx, dict) and fx.get("type") not in SOUNDS:
                W.append(f"Screen {n}: sound '{fx.get('type')}' does not exist and is skipped.")
        if not s.get("voice") and not s.get("dur"):
            E.append(f"Screen {n} has no voice line and no 'dur' (seconds), so its length is unknown.")
        if s.get("voice") and not voiced:
            E.append(f"Screen {n} has a voice line, but the reel's voice is off.")
        for key in ("image", "posters"):
            for v in _walk(s, key):
                for name in (v if isinstance(v, list) else [v]):
                    if isinstance(name, str) and name not in assets:
                        E.append(f"Screen {n} uses the picture '{name}', which is not in 'assets'.")
        for v in _walk(s, "text") if s.get("kind") == "pins" else []:
            if _label_words(v) > 3:
                W.append(f"Screen {n}: the label '{v}' has more than 3 words (AGENT.md 5.8).")
        for cue in _walk(s, "cue"):
            if isinstance(cue, dict) and cue.get("word") and cue["word"] not in str(s.get("voice") or ""):
                E.append(f"Screen {n}: a graphic waits for the word '{cue['word']}', which the voice line does not say.")
        for cue in (s.get("cues") or {}).values() if isinstance(s.get("cues"), dict) else []:
            if isinstance(cue, dict) and cue.get("word") and cue["word"] not in str(s.get("voice") or ""):
                E.append(f"Screen {n}: a graphic waits for the word '{cue['word']}', which the voice line does not say.")

    # the ₹ sign only for money (AGENT.md 5.3, Harish 29 Nov)
    E += check_money(plan, tpl, rid)

    # hashtags, songs, angles and builds that do not repeat (Harish, 1 Dec; AGENT.md 5.5, 5.7)
    if not plan.get("reference"):
        E += check_hashtags(plan, rid)
        E += check_song(plan, rid)
        E += check_angle_and_build(plan, tpl, rid)

    # a scoreboard reads at a glance (Harish, 1 Dec: big, simple, legible)
    E += check_scoreboard(screens, rid)
    # reading pace: every screen stays up long enough to read (Harish, 1 Dec: too fast, align with reading)
    E += check_pacing(plan, tpl, screens, rid)
    # the hook rules (Harish, 1 Dec): emoji on the hook, VS opener for a versus angle, a credited song
    E += check_hook(plan, screens, rid)
    E += check_stay_green(plan, tpl, screens, rid)
    # every update its own viral scene (Harish, 2 Dec: like the tennis match, a different one each time)
    fe, fw = check_fun_scene(plan, tpl, screens, rid)
    E += fe
    W += fw
    # the cover (Harish, 2 Dec): the stars' faces big, no poster word cut at the card's edges
    ce, cw = check_cover(plan, screens, rid)
    E += ce
    W += cw

    # Instagram's original-content rule (Harish, 1 Dec; AGENT.md 5.10 #11)
    oe, ow = check_originality(plan, tpl, screens, rid, voiced)
    E += oe
    W += ow

    # the breakdown graphics added on 19 Nov (AGENT.md 5.8) and the film-week badge (5.7)
    E += check_new_graphics(plan, screens)
    E += check_spine(plan, series, screens)
    E += check_point(plan, series, screens)
    if not plan.get("reference"):                    # a reference plan is an example, not a reel in the day's sequence
        try:                                         # never the same breakdown film again (Harish, 29 Nov; engine/history.py)
            from . import history
            r = history.repeat_of(plan)
            if r:
                where = {"bank": "is waiting in the bank", "reference": "is a reference reel"}.get(r["where"], f"posted {r['posted'] or r['date']}")
                E.append(f"{r['film']} already has a breakdown ({r['id']}, {where}). Never the same film twice: pick a film not in the brief's "
                         "\"already done\" line (a declared part 2/3 within a week is the only exception, lead.part).")
        except Exception as e:
            W.append(f"The repeat check was skipped: {str(e)[:80]}")
        E += check_cooldown(plan, series, screens)
        E += check_variety(plan, series)
        E += check_rotation(plan, series)

    # voice: sound-on prompt and subtitles come with it (AGENT.md 5.3)
    if voiced:
        if tpl == "bulletin" and plan.get("backdrop") == "ours":
            pass                                  # our own backdrop leaves the subtitles their band (1 Dec 2026)
        elif tpl not in SPEAKS:
            E.append(f"The {tpl} look has no subtitles yet, so this reel must be music-only: set voice.on to false "
                     "(AGENT.md 5.3; the bulletin look speaks with \"backdrop\": \"ours\").")
        if plan.get("subtitles") is False:
            E.append("Voiced reels carry Tamil + Tanglish subtitles: remove 'subtitles: false' (AGENT.md 5.3).")
        for n, s in enumerate(screens, 1):
            ta, tg = str(s.get("voice") or ""), str(s.get("voice_tg") or "")
            if not ta:
                continue
            if not TAMIL.search(ta):
                E.append(f"Screen {n}: the voice line is not in Tamil script.")
            if not tg:
                E.append(f"Screen {n}: the voice line has no Tanglish line ('voice_tg') for the subtitles.")
            elif TAMIL.search(tg):
                E.append(f"Screen {n}: the Tanglish line has Tamil letters in it. Write it in English letters.")
            elif len(ta.split()) != len(tg.split()):
                E.append(f"Screen {n}: the Tanglish line has {len(tg.split())} words and the Tamil line {len(ta.split())}. "
                         "They must match word for word, or the subtitles drift.")

    # music: on frame 1, 1-3 parts that follow the story, from the library (AGENT.md 5.4)
    secs = (plan.get("music") or {}).get("sections") or []
    if not secs:
        E.append("The plan has no music. Music starts on frame 1 and follows the story (AGENT.md 5.4).")
    else:
        f0 = secs[0]
        if ("screen" in f0 and f0["screen"] != 0) or ("screen" not in f0 and float(f0.get("at", 0)) > 0):
            E.append("The music must start on frame 1: the first music part starts on screen 0.")
        if len(secs) > 3:
            W.append(f"{len(secs)} music parts; 1 to 3 that follow the story work best (AGENT.md 5.4).")
        keys, trend = _music_keys(), _trending_keys()
        tcfg = ((ENGINE.get("music") or {}).get("trending") or {})
        if voiced and not tcfg.get("voiced", False) and any(sec.get("track") in trend for sec in secs):
            E.append("Trending songs go on music-only reels (AGENT.md 5.4): if Instagram mutes a matched song, a voiced reel loses its voice "
                     "too. Use the library music for this one.")
        ig_on = ((ENGINE.get("music") or {}).get("ig_audio") or {})
        ig_here = ig_on.get("enabled") and (ig_on.get("series", ["movie-updates"]) == "all" or plan.get("series") in (ig_on.get("series") or []))
        if (ENGINE.get("music") or {}).get("own_only") and not ig_here and any(sec.get("track") in trend for sec in secs):
            (W if AT_MAKE else E).append("Film songs are off (Harish, 30 Nov: copyright matches and the unoriginal label): use our own "
                                         "library music (brief: Fresh music; data/music/library.json, from = hook_at). At Make it is swapped for one.")
        if (ENGINE.get("music") or {}).get("licensed_only"):     # Harish, 1 Dec: film scores got the page flagged
            from .own_music import allowed
            for sec in secs:
                if sec.get("track") and not allowed(sec.get("track")):
                    W.append(f"Music '{sec.get('track')}' is not marked free to use (film music got the page "
                                                 "flagged, 1 Dec). Name a free track from the brief, or none and pick an Instagram song "
                                                 "(\"ig_audio\"). At Make it is swapped for a free track or dropped.")
        ia = plan.get("ig_audio")
        if ia is not None and not (isinstance(ia, str) and ia.strip() or isinstance(ia, dict) and (ia.get("id") or ia.get("search") or ia.get("none"))):
            E.append("\"ig_audio\" needs an approved Instagram song id from the brief with the reel's mood, or {\"none\": \"why\"} (engine/ig_audio.py).")
        for sec in secs:
            if sec.get("track") not in keys:
                E.append(f"Music track '{sec.get('track')}' is not in engine/music_index.json, data/music/library.json or the trending list, so the Engine cannot fetch it.")
            if "screen" in sec and not 0 <= int(sec["screen"]) < len(screens):
                E.append(f"Music track '{sec.get('track')}' starts on screen {sec['screen']}, which does not exist.")

    # length: set by the content, inside the series range (AGENT.md 5.9). A series with length_free (breakdowns, Harish
    # 29 Nov) is never refused for its length: what would have been an error is only a note.
    n_len = len(E)
    lo, hi = series.get("length_s") or [10, 75]
    top = series.get("length_max_s", hi)
    pl = plan.get("length_s") or [lo, hi]
    st = series.get("strict_length")
    pmin = float((series.get("length_estimate") or {}).get("plan_min_s") or lo)
    if isinstance(st, dict) and rid[:10] >= str(st.get("since", "")) and pl[0] < pmin:
        E.append(f"The plan aims at {pl[0]}-{pl[1]} s; this series aims at {lo}-{hi} s, at least {pmin:g} s (Harish, 25 Nov). Set length_s to start at {lo}.")
    if pl[1] > top:
        E.append(f"The plan allows {pl[1]} s; this series allows {top} s at most.")
    if pl[1] > 45 and not plan.get("length_reason"):
        E.append("Over 45 seconds needs a reason in 'length_reason' (AGENT.md 5.9).")
    if not voiced:
        est = sum(float(s.get("dur") or 0) for s in screens)
        if est and not pl[0] - 1 <= est <= pl[1] + 1:
            W.append(f"The screens add up to about {est:.1f} s; the plan allows {pl[0]} to {pl[1]} s.")
    rate = float((series.get("length_estimate") or {}).get("sec_per_letter") or 0)
    if voiced and rate and isinstance(st, dict) and rid[:10] >= str(st.get("since", "")):
        letters = sum(len(str(s.get("voice") or "").replace(" ", "")) for s in screens)
        est = round(letters * rate)       # measured on posted reels (AGENT.md 5.9)
        aim = float((series.get("length_estimate") or {}).get("plan_min_s") or lo)   # the plan's own floor (a little under the target)
        if est < aim:
            E.append(f"The reel will run about {est} s (its voice has {letters} letters); this series aims at {lo}-{hi} s, and at least {aim:g} s "
                     f"(Harish, 25 Nov). Add about {round((aim - est) / rate) + 20} more letters of voice: one more real detail, the why or "
                     "the payoff (a new screen or fuller lines), never padding.")
        elif est > top + 3:
            W.append(f"The reel will run about {est} s (its voice has {letters} letters); this series allows {top} s at most. Tighten a line or two.")
    if series.get("length_free"):
        W += E[n_len:]
        del E[n_len:]

    # series rules that code can check
    if sid == "film-breakdown":
        if not lead.get("insight"):
            E.append("Value first: the plan has no 'lead.insight' (AGENT.md 5.7).")
        tech = [s for s in screens if s.get("kind") == "technique"]
        optional = rid[:10] >= str((series.get("one_point") or {}).get("since", "9999"))   # 22 Nov: no longer a fixed screen
        if not tech and not optional:
            E.append("Every breakdown pins a named technique (AGENT.md 5.7): add a 'technique' screen with its name and definition.")
        elif tech:
            t = tech[0]
            if not t.get("name"):
                E.append("The technique screen has no 'name' (for example FRAME STORY).")
            if not t.get("definition"):
                E.append("The technique screen has no 'definition'.")
            elif _label_words(t["definition"]) > 6:
                W.append(f"The definition '{t['definition']}' is long; 6 words or fewer read best.")
            if t.get("name") and str(t["name"]).lower() not in str(screens[-1].get("recap", "")).lower():
                E.append(f"The end card must recap the technique, e.g. \"recap\": \"TECHNIQUE: {t['name']}\".")
    if tpl == "stage":
        if not plan.get("reference"):
            check_unique(plan, series, tpl, rid, E, W)
            check_breakdown_variety(plan, series, rid, E, W)
        need = {"timeline": ("heading", "events"), "meter": ("heading", "levels"), "versus": ("left", "right"), "web": ("center", "nodes")}
        for n, s in enumerate(screens, 1):
            for f in need.get(s.get("kind"), ()):
                if not s.get(f):
                    E.append(f"Screen {n} ({s['kind']}): '{f}' is missing (templates/README.md).")
            if s.get("kind") == "web" and not 3 <= len(s.get("nodes") or []) <= 6:
                E.append(f"Screen {n} (web): 3 to 6 people or things around the centre.")
            if s.get("kind") == "timeline" and not 2 <= len(s.get("events") or []) <= 5:
                E.append(f"Screen {n} (timeline): 2 to 5 moments.")
    if tpl == "poster-wall":
        pace = series.get("pace") or {}
        since = str(pace.get("since", "9999"))
        t0 = screens[0]
        if rid[:10] >= since:
            if series.get("timely_titles", True) and not t0.get("kicker"):
                E.append("The title screen needs a 'kicker': 2-4 words that tie the list to today (the day, the hour, the season or a film in "
                         "the news), from the brief's Today lines, e.g. FRIDAY NIGHT WATCHLIST.")
            for n, s in enumerate(screens, 1):
                lim = pace.get("title_s") if s.get("kind") == "title" else pace.get("film_s") if s.get("kind") == "film" else pace.get("recap_s")
                if len([x for x in screens if x.get("kind") == "film"]) == 1 and s.get("kind") == "film":
                    lim = pace.get("single_film_s")
                if lim and float(s.get("dur", 0)) > float(lim):
                    E.append(f"Screen {n} ({s.get('kind')}) runs {s.get('dur')} s; this series moves fast: {lim} s at most.")
                if s.get("kind") == "film":
                    if not s.get("plot"):
                        E.append(f"{s.get('title') or 'Screen ' + str(n)}: no 'plot' (one sentence, no spoilers; it becomes the plot beat after the card).")
                    elif _label_words(s["plot"]) > 16:
                        E.append(f"{s.get('title')}: the plot has {_label_words(s['plot'])} words; 16 or fewer.")
                    for b in s.get("plot_beats") or []:
                        if _label_words(b) > 6:
                            E.append(f"{s.get('title')}: the plot beat '{b}' is long; 6 words or fewer.")
        films = [(n, s) for n, s in enumerate(screens, 1) if s.get("kind") == "film"]
        if len(films) not in (1, 3, 4, 5):
            W.append(f"{len(films)} films; a list is 3 to 5 (or one film you missed).")
        before = _recommended_before(rid, plan.get("remake_of"))     # a new version of a posted reel keeps its films
        for n, s in films:
            name = str(s.get("title") or f"screen {n}")
            r = s.get("rating")
            if not isinstance(r, (int, float)) or not 0 < r <= 5:
                E.append(f"{name}: no Letterboxd rating (a number out of 5).")
            if not s.get("proof"):
                E.append(f"{name}: no award, festival or famous fact ('proof').")
            if not s.get("watch"):
                E.append(f"{name}: no 'watch' (where to watch in India, checked on JustWatch on the day).")
            if not s.get("reason"):
                E.append(f"{name}: no reason to watch.")
            elif _label_words(s["reason"]) > 6:
                E.append(f"{name}: the reason has {_label_words(s['reason'])} words; 6 or fewer.")
            if name.lower() in before:
                E.append(f"{name} was recommended before (recommended_log.csv). Never recommend a film twice.")
    if tpl == "verdict":
        for c in (c for s in screens if s.get("kind") == "critics" for c in s.get("cards") or []):
            if not c.get("critic") or not c.get("outlet"):
                E.append("Every critic quote is named: give the critic and the outlet.")
        E += check_rating(plan, series, screens)

    vir = plan.get("virality") or {}
    if isinstance(vir.get("value"), (int, float)) and vir["value"] < 6:
        E.append("The Value score is under 6, so the reel fails whatever its total (AGENT.md 5.2).")

    # the post itself
    pk = plan.get("package") or {}
    if not pk.get("cover"):
        E.append("No cover title in 'package.cover' (it names the reel in Drive and on the grid).")
    if not pk.get("caption"):
        E.append("No caption in 'package.caption'.")
    tags = pk.get("hashtags") or []
    if not 3 <= len(tags) <= 5:
        W.append(f"The caption has {len(tags)} hashtags (3 to 5 is the rule).")
    if not (pk.get("slot") or plan.get("slot") or plan.get("post_at")):
        W.append("No slot: the reel will be made, but it has no posting time.")
    return E, W


def check(plan):
    """Returns (errors, warnings) as lists of plain sentences."""
    series = series_of(plan)
    if (plan.get("template") or series.get("template")) in LOOK_KINDS:
        return check_look(plan, series)
    E, W = [], []
    for k in ("reel_id", "series", "screens"):
        if not plan.get(k):
            E.append(f"The plan has no '{k}'.")
    if E:
        return E, W
    sdir = niche_dir() / "series" / str(plan["series"]) / "series.yaml"
    series = load_yaml(sdir.relative_to(ROOT)) if sdir.exists() else {}
    if not series:
        W.append(f"Series '{plan['series']}' has no settings card in this niche.")
    template = plan.get("template") or series.get("template") or "card"
    if template not in TEMPLATES:
        return [f"Template '{template}' does not exist. Use one of: {', '.join(TEMPLATES)}."], W
    F = form(template)
    screens = plan["screens"]
    images = plan.get("images") or []
    cap = plan.get("image_cap", series.get("image_cap_per_reel"))
    voiced = plan.get("voice", {}).get("on", True) if isinstance(plan.get("voice"), dict) else bool(series.get("voice"))

    def both(n, latin, tamil, what, need=True):
        """The two-subtitle rule: an English-letter line and a Tamil-script line."""
        if need and not latin:
            E.append(f"Screen {n}: the {what} has no Tanglish (English-letter) line.")
        if need and not tamil:
            E.append(f"Screen {n}: the {what} has no Tamil-script line.")
        if latin and TAMIL.search(latin):
            E.append(f"Screen {n}: the Tanglish {what} has Tamil letters in it. Write it in English letters.")
        if tamil and not TAMIL.search(tamil):
            E.append(f"Screen {n}: the Tamil {what} is not in Tamil script.")

    hooks = set(re.findall(r"^    (\w+)\(host", (ROOT / "templates" / "common" / "hooks.js").read_text(encoding="utf-8"), re.M))
    hook = plan.get("hook") or series.get("hook")
    if not hook:
        E.append("No visual hook for the first second. Give the plan a hook (rules/motion.md), or set one on the series card.")
    elif hook not in hooks:
        E.append(f"'{hook}' is not a visual hook. Use one of: {', '.join(sorted(hooks))}.")
    if "name_reveal" in (series.get("story_shape") or []) and not any((s.get("motion") or {}).get("type") == "reveal" for s in screens if isinstance(s.get("motion"), dict)):
        E.append("This story never says who it is. Add a reveal beat near the end (motion 'reveal': \"None other than …\").")

    if template == "card":
        names = set(F["motions"])
        for i, s in enumerate(screens):
            n = i + 1
            if not s.get("headline"):
                E.append(f"Screen {n}: no headline.")
            elif _words(s["headline"]) > 7:
                W.append(f"Screen {n}: the headline has {_words(s['headline'])} words (7 or fewer reads faster).")
            if s.get("headline") and not s.get("tamil"):
                E.append(f"Screen {n}: no Tamil line under the headline.")
            if s.get("tamil") and not TAMIL.search(s["tamil"]):
                E.append(f"Screen {n}: the Tamil line is not in Tamil script.")
            spoken = s.get("voice_line")
            if voiced and not spoken:
                E.append(f"Screen {n}: this series has voice, but the screen has no spoken line.")
            if spoken or s.get("caption"):
                both(n, s.get("caption"), s.get("caption_tamil") or spoken, "subtitle")
                if s.get("caption") and _words(s["caption"]) > 8:
                    W.append(f"Screen {n}: the Tanglish subtitle has {_words(s['caption'])} words (about 6 fits one row).")
            m = s.get("motion")
            ms = [m] if isinstance(m, (dict, str)) else (m or [])
            ms = [{"type": x} if isinstance(x, str) else x for x in ms]
            if not ms:
                E.append(f"Screen {n}: no motion graphic. Pick the one from rules/motion.md that shows what the line says.")
            for x in ms:
                if x.get("type") not in names:
                    E.append(f"Screen {n}: '{x.get('type')}' is not in the motion library (rules/motion.md).")
                else:
                    for need in F["motions"][x["type"]].get("needs", []):
                        if x.get(need) in (None, "", []):
                            E.append(f"Screen {n}: the '{x['type']}' graphic needs '{need}'.")
            if len(ms) > 2 or (len(ms) == 2 and "callout" not in [x.get("type") for x in ms]):
                E.append(f"Screen {n}: one motion graphic per screen (a callout may be added to one other).")
            v = s.get("visual")
            if v is None:
                E.append(f"Screen {n}: no picture. Give a clip, image or meme, or \"same\" to keep the one before.")
            elif v == "same" and i == 0:
                E.append("Screen 1: \"same\" has no picture before it.")
            elif isinstance(v, dict) and v.get("type") not in VISUALS:
                E.append(f"Screen {n}: picture type '{v.get('type')}' is not known.")
            if isinstance(v, dict) and v.get("type") == "meme" and series.get("meme_use") == "never":
                E.append(f"Screen {n}: this series does not use memes.")
            if isinstance(v, dict) and v.get("type") == "meme" and series.get("meme_use") == "ending_only" and i < len(screens) - 2:
                E.append(f"Screen {n}: memes are for the ending only in this series.")
        if not any(isinstance(s.get("motion"), dict) and s["motion"].get("type") == "cta" or s.get("cta") for s in screens[-2:]):
            W.append("The last screen has no send prompt (motion 'cta').")
        if voiced and screens and _words(screens[0].get("voice_line")) > 5:
            W.append("Screen 1: the first spoken line is long. The hook should land in about 1.5 seconds.")
        # only pictures that may be made by AI count against the cap; free-only pictures ("ai": false) do not (AGENT.md 5.11)
        n_img = sum(1 for s in screens if isinstance(s.get("visual"), dict) and s["visual"].get("type") == "image" and s["visual"].get("ai") is not False)

    elif template == "cinematic":
        names = set(F["motions"])
        for i, s in enumerate(screens):
            n = i + 1
            if "image" not in s and not s.get("visual"):
                E.append(f"Beat {n}: no picture number.")
            elif "image" in s and not (0 <= int(s["image"]) < len(images)):
                E.append(f"Beat {n}: picture {s['image']} is not in the list of images.")
            both(n, " ".join(x for x in (s.get("line"), s.get("headline")) if x), s.get("tamil"), "text")
            if s.get("headline") and _words(s["headline"]) > 5:
                W.append(f"Beat {n}: the gold headline has {_words(s['headline'])} words (5 or fewer hits harder).")
            m = s.get("motion") or "slam"
            m = {"type": m} if isinstance(m, str) else m
            if m.get("type") not in names:
                E.append(f"Beat {n}: '{m.get('type')}' is not a cinematic motion (rules/motion.md).")
            elif m["type"] == "count" and "{n}" not in str(s.get("headline")):
                E.append(f"Beat {n}: a counting number needs {{n}} in the headline where the number goes.")
            elif m["type"] == "stamp" and not (m.get("stamp") or m.get("text")):
                E.append(f"Beat {n}: the stamp needs its word.")
        per = {}
        for s in screens:
            per[s.get("image")] = per.get(s.get("image"), 0) + 1
        if any(v > 3 for v in per.values()):
            W.append("One picture carries more than 3 text beats. 2 is the house rule.")
        n_img = len(images)

    else:  # diorama
        kinds = [s.get("kind") for s in screens]
        want = F["kinds_in_order"]
        if kinds != want:
            E.append(f"The screens must be, in order: {', '.join(want)}. This plan has: {', '.join(str(k) for k in kinds)}.")
        for i, s in enumerate(screens):
            n = i + 1
            if "image" in s and not (0 <= int(s["image"]) < len(images)):
                E.append(f"Screen {n}: picture {s['image']} is not in the list of images.")
            both(n, s.get("caption"), s.get("caption_tamil"), "caption")
            if s.get("kind") == "clue":
                both(n, s.get("headline"), s.get("tamil"), "clue")
            if s.get("kind") == "reveal" and not (s.get("title") and s.get("year")):
                E.append(f"Screen {n}: the reveal needs the film title and the year.")
            if s.get("kind") == "countdown" and float(s.get("dur", 0)) < 3.5:
                E.append(f"Screen {n}: the countdown needs at least 3.5 seconds (ready, 3, 2, 1).")
        n_img = len(images)

    lo_hi = series.get("length_s") or []
    if len(lo_hi) == 2 and screens:
        rate = float((series.get("length_estimate") or {}).get("sec_per_letter") or 0)
        letters = sum(len(str(s.get("voice") or s.get("voice_line") or "").replace(" ", "")) for s in screens)
        if voiced and rate and letters:          # measured on posted reels (series file `length_estimate`, AGENT.md 5.9)
            est = round(letters * rate)
        elif template == "card" and voiced:      # measured on the runner: about 2.5 s per spoken screen, about 11.5 Tamil letters a second
            chars = sum(len(str(s.get("voice_line") or "").replace(" ", "")) for s in screens)
            est = round(0.5 * chars / 11.5 + 0.5 * 2.5 * len(screens))
        else:
            est = round(sum(float(s.get("dur") or 0) for s in screens))
        lo, hi = float(lo_hi[0]), float(lo_hi[1])
        strict = series.get("strict_length")
        rid = str(plan.get("id") or plan.get("reel_id") or "")
        if isinstance(strict, dict):             # strict from a day on (older plans and the golden set stay as they were)
            strict = rid[:10] >= str(strict.get("since", ""))
        L = E if strict else W
        if strict and rate and est and est < lo:     # Harish, 25 Nov: breakdowns never shorter than the series' minimum
            need = round((lo - est) / rate) + 20
            L.append(f"The reel will run about {est} s (its voice has {letters} letters); this series runs {lo:g}-{hi:g} s and never shorter. "
                     f"Add about {need} more letters of voice: one more real detail, the why or the payoff (a new screen or fuller lines), never padding.")
        elif est and est < lo * 0.9:
            L.append(f"The reel will run about {est} s; this series runs {lo:g}-{hi:g} s. Add about {max(1, round((lo - est) / 2.5))} "
                     "more spoken screens (each is about 2.5 s), or say more in each line.")
        elif est > hi * 1.15:
            L.append(f"The reel will run about {est} s; this series runs {lo:g}-{hi:g} s. Cut a screen or two.")
    if series.get("min_screens") and len(screens) < int(series["min_screens"]):
        E.append(f"This series needs at least {series['min_screens']} screens (the Kaithi model has 18); this plan has {len(screens)}.")
    if series.get("visuals") in ("clips", "official") and template == "card":
        official = series.get("visuals") == "official"       # updates: the film's clips, or its official stills
        def kinds(v):
            if not isinstance(v, dict):
                return []
            if v.get("type") in ("stack", "split"):
                return kinds(v.get("top") or v.get("left")) + kinds(v.get("bottom") or v.get("right"))
            return ["still" if v.get("type") == "image" and v.get("still") and v.get("ai") is False else v.get("type")]
        ok = ("clip", "meme", "still") if official else ("clip", "meme")
        bad = [i + 1 for i, s in enumerate(screens) if any(k not in ok for k in kinds(s.get("visual")))]
        if bad:
            E.append(f"Screens {', '.join(map(str, bad))}: this series uses only the film's " + ("trailer clips or official stills" if official else "trailer clips")
                     + " (AGENT.md 5.11), no other photos or AI pictures" + ("; a still is {type: image, still: {film, n}, ai: false}." if official else "."))
        moments = {(str(v.get("film", "")).lower(), v.get("start")) for s in screens for v in [s.get("visual")] if isinstance(v, dict) and v.get("type") == "clip"}
        moments |= {(str(v["still"].get("film", "")).lower(), f"still {v['still'].get('n')}") for s in screens for v in [s.get("visual")]
                    if isinstance(v, dict) and v.get("type") == "image" and isinstance(v.get("still"), dict)}
        if len(moments) < 3:
            E.append(f"Only {len(moments)} different " + ("film pictures" if official else "trailer moments")
                     + "; show at least 3" + ("." if official else ", one for each point (AGENT.md 5.10)."))
    if cap is not None and n_img > int(cap):
        E.append(f"The plan asks for {n_img} AI images; this series allows {cap} per reel.")
    for im in images:
        if not (im.get("prompt") or im.get("subject")):
            E.append("An image has no description.")
    cap_ = plan.get("caption") or {}
    tags = cap_.get("hashtags") or []
    if cap_ and not (3 <= len(tags) <= 5):
        W.append(f"The post caption has {len(tags)} hashtags (3 to 5 is the rule).")
    return E, W


def selftest():
    """The library named in three places must agree: the template code, the plan form, the rulebook."""
    js = (ROOT / "templates" / "card" / "motion.js").read_text(encoding="utf-8")
    in_code = set(re.findall(r"^    (\w+): \{", js, re.M))
    in_form = set(form("card")["motions"])
    rules = (ROOT / "rules" / "motion.md").read_text(encoding="utf-8")
    in_rules = set(re.findall(r"^\| `(\w+)`", rules, re.M))
    out = []
    st = (ROOT / "templates" / "stage" / "template.js").read_text(encoding="utf-8")
    i = st.find("const ICONS = {")
    drawn = set(re.findall(r"^      (\w+): g =>", st[i:st.find("const painter", i)], re.M)) if i >= 0 else set()
    if drawn != SCENE_ICONS:
        out.append(f"Scene icons differ between the Stage template and the plan check: {sorted(drawn ^ SCENE_ICONS)}")
    if in_code != in_form:
        out.append(f"Card motions differ between the template and the plan form: {sorted(in_code ^ in_form)}")
    if not in_form <= in_rules:
        out.append(f"Card motions missing from rules/motion.md: {sorted(in_form - in_rules)}")
    return out


def main():
    global AT_MAKE
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    AT_MAKE = "--made" in sys.argv          # plans already made or being made: variety is only noted (the Brain checks without it)
    bad = 0
    if "--selftest" in sys.argv:
        problems = selftest()
        print("library check:", "OK" if not problems else "; ".join(problems))
        bad += len(problems)
    for p in paths:
        with open(p, encoding="utf-8") as f:
            plan = json.load(f)
        E, W = check(plan)
        print(f"{p}: {'OK' if not E else 'NOT OK'}" + (f" ({len(W)} note{'s' if len(W) != 1 else ''})" if W else ""))
        for e in E:
            print("  fix:", e)
        for w in W:
            print("  note:", w)
        bad += len(E)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
