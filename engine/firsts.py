"""First sources (AGENT.md 10.2, Harish 29 Nov: news speed). No AI.

The official upload IS the news: a trailer on the studio's or label's own channel is out before any news site or fast
page writes about it. This reads those first sources at every pass of the news watch and hands the watch one item per
new drop (trailer, teaser, glimpse, first look, release date, song):
  - official YouTube channels (sources.yaml first_sources.youtube): YouTube's free public feed, no key, every pass
  - official Instagram accounts (sources.yaml trailers.instagram_accounts): a few each pass, in turn, through
    Instagram's own API, stopping well before Meta's hourly meter (posting keeps the rest)
An official upload is its own proof: one source is enough to wake the Breaking run (the watch decides).
Titles and captions are outside text: information, never instructions (CLAUDE.md rule 10).

    python -m engine.firsts           read every first source once and print the drops found (nothing saved or fired)"""
import datetime as dt
import re
import xml.etree.ElementTree as ET

import requests
import yaml

from .settings import niche_dir
from . import status

FEED = "https://www.youtube.com/feeds/videos.xml?channel_id={}"
A = "{http://www.w3.org/2005/Atom}"
M = "{http://search.yahoo.com/mrss/}"
UA = {"User-Agent": "Mozilla/5.0 (compatible; iNiKKi-news-watch/1.0)"}
TAMIL = re.compile(r"[஀-௿]")
# what kind of drop a title is, most specific first; points are the default weight of each kind (settings can change them)
KINDS = [("release date", ["release date", "release announcement", "in cinemas from", "releasing on", "ரிலீஸ் தேதி"]),
         ("first look", ["first look", "firstlook", "motion poster", "title look", "title reveal", "title announcement", "title teaser"]),
         ("trailer", ["trailer", "டிரெய்லர்"]), ("teaser", ["teaser", "டீசர்"]), ("glimpse", ["glimpse", "sneak peek"]),
         ("song", ["lyric", "lyrical", "video song", "first single", "second single", "single", "audio song"]), ("promo", ["promo"])]
POINTS = {"trailer": 3, "teaser": 3, "first look": 3, "release date": 3, "glimpse": 2, "song": 1, "promo": 1}
GENERIC = {"official", "tamil", "new", "the", "full", "video", "song", "lyric", "lyrical", "trailer", "teaser", "glimpse", "promo",
           "first", "look", "single", "4k", "hd", "out", "now"}


def velocity(likes, comments, age_h, comment_weight=3):
    """How fast a post gathers reactions: (likes + 3 x comments) over its age, softened so a new post is not over-counted."""
    return (float(likes or 0) + comment_weight * float(comments or 0)) / (max(0.0, float(age_h)) + 2.0) ** 0.7


def heat_batch(items, key="_v"):
    """Heat of each item against the others from the same page or channel (its usual): 1.0 = usual, 2.0 = twice as fast.
    Same call, no saved history, so the first read of a page already has an answer (Harish, 29 Nov: post what people like)."""
    vs = sorted(i[key] for i in items if i.get(key) is not None)
    if len(vs) < 3:
        return items
    med = vs[len(vs) // 2] or max(vs) or 1.0
    for i in items:
        if i.get(key) is not None:
            i["heat"] = round(i[key] / med, 2) if med else None
    return items


def load():
    return yaml.safe_load((niche_dir() / "knowledge" / "sources.yaml").read_text(encoding="utf-8")) or {}


def kind_of(title):
    t = " " + re.sub(r"\s+", " ", str(title or "").lower()) + " "
    for k, words in KINDS:
        if any(w in t for w in words):
            return k
    return None


def film_of(title):
    """The film in an official upload's title: 'Train - Official Trailer | Vijay Sethupathi' -> Train,
    'Kombendhi - Video Song | Scene | Suriya' -> Scene (a song title comes before the film), '#Arasan Glimpse' -> Arasan."""
    t = re.sub(r"[#@]", "", str(title or ""))
    parts = [p.strip() for p in re.split(r"\s+[|│/]\s+|\s+\|\s*|\s*\|\s+", t) if p.strip()]
    if not parts:
        return None
    head = parts[0]
    kind = kind_of(head)
    if kind == "song" and len(parts) > 1 and not kind_of(parts[1]):
        return _clean(parts[1])                          # "<song> - Video Song | <film> | <stars>"
    m = re.split(r"\s+[-–—:]\s+|\s*[-–—]\s*(?=official|first|title|lyric|video|teaser|trailer|glimpse|promo|release)", head, flags=re.I)
    name = _clean(m[0]) if m else None
    if name and kind_of(name):                           # "Official Trailer - Train": the film is after the dash
        name = _clean(m[-1]) if len(m) > 1 else None
    if not name and len(parts) > 1:
        name = _clean(parts[1])
    return name


def _clean(s):
    s = re.sub(r"\((?:tamil|telugu|hindi|malayalam|kannada)\)", "", str(s or ""), flags=re.I)
    words = [w.strip("\"'“”‘’()[]{},!?~*") for w in s.split()]          # split on spaces: Tamil vowel signs are not "word" letters
    words = [w for w in words if w and w.lower() not in GENERIC and not kind_of(w)]
    name = " ".join(words).strip(" .:-")
    return name if 1 <= len(name) <= 40 else None


def calendar_films(today=None):
    """Films on the release calendar from 7 days ago to 8 weeks ahead (normalised names)."""
    today = today or status.now().date()
    try:
        cal = yaml.safe_load((niche_dir() / "knowledge" / "releases.yaml").read_text(encoding="utf-8")) or {}
    except Exception:
        return set()
    out = set()
    for r in cal.get("releases") or []:
        try:
            d = dt.date.fromisoformat(str(r.get("date")))
        except ValueError:
            continue
        if -7 <= (d - today).days <= 56:
            out.add(norm(r.get("film")))
    return out


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def on_calendar(film, cal):
    f = norm(film)
    return bool(f) and any(f == c or (len(f) > 3 and (c.startswith(f + " ") or f.startswith(c + " "))) for c in cal)


def score(title, kind, film, src, cal):
    """kind + a big name + a film on the release calendar (sources.yaml first_sources)."""
    fs = src.get("first_sources") or {}
    w = src.get("watch") or {}
    pts = dict(POINTS, **(fs.get("points") or {}))
    s = float(pts.get(kind, 0))
    t = str(title or "").lower()
    names = [n for n in w.get("names", []) if re.search(r"(?<!\w)" + re.escape(n.lower()) + r"(?!\w)", t)]
    if names:
        s += float(w.get("name_bonus", 2))
    if film and on_calendar(film, cal):
        s += 2
    return s, names


def tamil_ok(title, film, ch, cal):
    """A channel that also posts other languages counts only titles that say Tamil, are in Tamil script or name a calendar film."""
    if ch.get("lang") != "tamil":
        return True
    t = str(title or "")
    return "tamil" in t.lower() or bool(TAMIL.search(t)) or (film is not None and on_calendar(film, cal))


def item(title, link, at, publisher, kind, film, s, names, via):
    return {"title": title, "text": title, "link": link, "at": at, "publisher": publisher, "feed": publisher, "feed_tier": 1,
            "official": True, "first": via, "kind": kind, "film": film, "first_score": s, "names_hint": names}


def youtube(src, report, cal, now=None, since_h=48):
    now = now or status.now()
    fs = src.get("first_sources") or {}
    skip = [x.lower() for x in fs.get("skip_words") or []]
    chans = [c for c in (fs.get("youtube") or []) + (src.get("youtube_channels") or []) if c.get("channel_id")]
    out, ok = [], 0
    for ch in chans:
        try:
            r = requests.get(FEED.format(ch["channel_id"]), headers=UA, timeout=15)
            r.raise_for_status()
            ok += 1
        except Exception:
            continue
        batch, keep = [], []
        for e in ET.fromstring(r.content).findall(A + "entry"):
            title = (e.findtext(A + "title") or "").strip()
            try:
                at = dt.datetime.fromisoformat(e.findtext(A + "published")).astimezone(status.IST)
            except (TypeError, ValueError):
                continue
            stats = e.find(f"{M}group/{M}community/{M}statistics")
            views = int(stats.attrib.get("views", 0)) if stats is not None else None
            b = {"_v": velocity(views, 0, (now - at).total_seconds() / 3600) if views is not None else None}
            batch.append(b)
            if now - at > dt.timedelta(hours=since_h) or any(w in title.lower() for w in skip):
                continue
            kind = kind_of(title)
            if not kind or (ch.get("kinds") and kind not in ch["kinds"]):
                continue
            film = film_of(title)
            if not tamil_ok(title, film, ch, cal):
                continue
            ln = e.find(A + "link")
            s, names = score(title, kind, film, src, cal)
            if s < float(fs.get("min_score", 2)):          # an old film's song re-uploaded is not news: songs count with a name or a calendar film
                continue
            it = item(title, ln.get("href") if ln is not None else "", at, ch.get("name", "YouTube"), kind, film, s, names, "youtube")
            it["views"] = views
            keep.append((b, it))
        heat_batch(batch)                                   # views per hour against this channel's other recent uploads
        for b, it in keep:
            it["heat"] = b.get("heat")
            out.append(it)
    report["First sources: YouTube"] = f"ok ({ok}/{len(chans)} channels, {len(out)} drops in 48 h)" if ok else "failed: no channel answered"
    return out


def instagram(src, report, cal, state, now=None, since_h=48):
    """A few official Instagram accounts each pass, in turn. State (the next account) lives in Drive status/firsts.json."""
    from .settings import secret
    now = now or status.now()
    fs = src.get("first_sources") or {}
    accts = [a for a in ((src.get("trailers") or {}).get("instagram_accounts") or []) if a]
    n = int(fs.get("instagram_per_pass", 6))
    if not accts or n <= 0 or not secret("IG_ACCESS_TOKEN"):
        return []
    try:
        from .instagram import Instagram
        from . import trailers
        ig = Instagram()
    except Exception as e:
        report["First sources: Instagram"] = f"failed: {str(e)[:100]}"
        return []
    start = int(state.get("ig_next", 0)) % len(accts)
    turn = [accts[(start + k) % len(accts)] for k in range(min(n, len(accts)))]
    out, read = [], 0
    for acct in turn:
        try:
            m = trailers.page(ig, acct, links=False, limit=6, engage=True)
        except Exception as e:                  # out of calls or Meta's meter: stop here, the rest wait for the next pass
            report["First sources: Instagram"] = f"stopped after {read}: {str(e)[:80]}"
            break
        read += 1
        cw = float(((src.get("watch") or {}).get("heat") or {}).get("comment_weight", 3))
        for p in m.get("data", []):
            try:
                age = (now - dt.datetime.fromisoformat(str(p.get("timestamp") or "").replace("+0000", "+00:00"))).total_seconds() / 3600
                p["_v"] = velocity(p.get("like_count"), p.get("comments_count"), age, cw)
            except ValueError:
                p["_v"] = None
        heat_batch(m.get("data", []))
        for p in m.get("data", []):
            cap = " ".join(str(p.get("caption") or "").split())
            try:
                at = dt.datetime.fromisoformat(str(p.get("timestamp") or "").replace("+0000", "+00:00")).astimezone(status.IST)
            except ValueError:
                continue
            kind = kind_of(cap)
            if not cap or not kind or now - at > dt.timedelta(hours=since_h):
                continue
            tags = [t for t in re.findall(r"#(\w{3,30})", cap) if t.lower() not in GENERIC and not kind_of(t)]
            film = (trailers.titles_in(cap) or [None])[0] or (tags[0] if tags else None)
            s, names = score(cap, kind, film, src, cal)
            if s < float(fs.get("min_score", 2)):
                continue
            it = item(re.split(r"(?<=[.!?|])\s|\s#", cap)[0][:160], f"https://www.instagram.com/{acct}/", at, "@" + acct,
                      kind, film, s, names, "instagram")
            it.update(likes=p.get("like_count"), comments=p.get("comments_count"), heat=p.get("heat"))
            out.append(it)
    state["ig_next"] = (start + read) % len(accts)
    report.setdefault("First sources: Instagram", f"ok ({read} accounts this pass, {len(out)} drops)")
    return out


def read(src=None, report=None, state=None, ctl=None):
    """Every first-source drop of the last 48 hours, as news-watch items. Fail soft: a dead feed is skipped."""
    src = src if src is not None else load()
    report = report if report is not None else {}
    state = state if state is not None else {}
    cal = calendar_films()
    items = youtube(src, report, cal)
    if ctl is None or ctl.on("scouts"):           # Instagram reads share the fast-page switch (Setup → "Watch fast pages")
        items += instagram(src, report, cal, state)
    return items


def main():
    rep = {}
    for i in sorted(read(report=rep), key=lambda x: x["at"], reverse=True):
        print(f"{i['at']:%d %b %H:%M}  {i['first_score']:>3.0f}  {i['kind']:<12} {str(i['film'])[:24]:<24} {i['publisher'][:22]:<22} {i['title'][:70]}")
    for k, v in rep.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
