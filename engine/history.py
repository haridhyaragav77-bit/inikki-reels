"""What was already made and posted (Harish, 29 Nov: "we keep repeating" a Vikram Vedha breakdown). No AI, no Drive:
everything is read from the repository (the plans, the bank, the reference reels and the posted list data/metrics/).

A breakdown film is "done" once a breakdown of it was posted, is waiting in the bank, is a reference reel, or is planned
for the same day. A plan that failed and never posted does not count (it can be made again). A new breakdown of a done film is refused by the plan check (from 30 Nov), unless it is a declared
part of a short series (lead.part, e.g. "2/3") within 7 days of part 1. The slot filler never uses a bank breakdown whose
film was already posted. The Plan and Refresh briefs get one line with the done films (cheap: about 100 tokens).

    python -m engine.history          the done breakdown films, oldest first"""
import datetime as dt
import functools
import glob
import json
import os
import re
import sys

from .settings import ROOT

SERIES = ("film-breakdown",)
SINCE = "2026-11-30"
PART_DAYS = 7


def film_key(name):
    k = re.sub(r"[^a-z0-9]+", " ", str(name or "").lower()).strip()
    return re.sub(r"^the ", "", k)


def film_of(plan):
    lead = plan.get("lead") or {}
    s0 = (plan.get("screens") or [{}])[0] or {}
    return lead.get("film") or s0.get("film") or ""


def _load(path):
    try:
        with open(path, encoding="utf-8") as f:
            p = json.load(f)
        return p if isinstance(p, dict) else None
    except (OSError, ValueError):
        return None


def _nice(film):
    return " ".join(w.capitalize() for w in film.split()) if film.isupper() else film


@functools.lru_cache(maxsize=1)
def posted_ids():
    """{reel id: posted date}; also {reel id: hook} in posted_hooks, for posts whose plan was packed away (after 30 days)."""
    out = {}
    for f in sorted(glob.glob(str(ROOT / "data" / "metrics" / "*.jsonl"))):
        if os.path.basename(f) == "followers.jsonl":
            continue
        for line in open(f, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            rid = r.get("reel_id")
            if rid and rid not in out:
                out[rid] = str(r.get("posted_at") or rid[:10])[:10]
                HOOKS[rid] = r.get("hook") or ""
    return out


HOOKS = {}


@functools.lru_cache(maxsize=1)
def breakdowns():
    """Every breakdown plan in the repository: {id, date, film, key, where (day|bank|reference), posted (date or None), part}."""
    posted, out = posted_ids(), []
    for where, pattern in (("day", "plans/20*/*.json"), ("bank", "plans/bank/*.json"), ("reference", "plans/reference/*.json")):
        for f in sorted(glob.glob(str(ROOT / pattern))):
            p = _load(f)
            if not p or p.get("series") not in SERIES:
                continue
            rid = str(p.get("id") or p.get("reel_id") or os.path.basename(f)[:-5])
            film = film_of(p)
            if not film_key(film):
                continue
            out.append({"id": rid, "date": rid[:10], "film": _nice(film), "key": film_key(film), "where": where,
                        "posted": posted.get(rid), "part": (p.get("lead") or {}).get("part"), "remake_of": p.get("remake_of")})
    have = {r["id"] for r in out}
    for rid, when in posted.items():                   # posted breakdowns whose plan is packed away: the film is before " · "
        if "-breakdown-" in rid and rid not in have and " · " in HOOKS.get(rid, ""):
            film = HOOKS[rid].split(" · ")[0]
            out.append({"id": rid, "date": rid[:10], "film": _nice(film), "key": film_key(film), "where": "posted",
                        "posted": when, "part": None, "remake_of": None})
    return out


def done(today=None):
    """{film key: the first record that makes it done} as of `today` (YYYY-MM-DD)."""
    today = today or dt.date.today().isoformat()
    first = {}
    for r in sorted(breakdowns(), key=lambda r: (r["posted"] or r["date"])):
        same_day = r["where"] == "day" and r["date"] == today
        if r["posted"] or r["where"] in ("bank", "reference") or same_day:
            first.setdefault(r["key"], r)
    return first


def repeat_of(plan):
    """The earlier breakdown this plan repeats, or None. Only plans dated from 30 Nov are checked (older ones stay as made)."""
    if plan.get("series") not in SERIES:
        return None
    rid = str(plan.get("id") or plan.get("reel_id") or "")
    if rid[:10] < SINCE:
        return None
    key = film_key(film_of(plan))
    if not key:
        return None
    mine = {rid, str(plan.get("remake_of") or "")}
    others = [r for r in breakdowns() if r["key"] == key and r["id"] not in mine and r.get("remake_of") != rid]
    d = done(rid[:10])
    if key not in d or d[key]["id"] in mine:
        return None
    part = (plan.get("lead") or {}).get("part")
    if part and all(r["part"] and (dt.date.fromisoformat(rid[:10]) - dt.date.fromisoformat(r["date"])).days <= PART_DAYS
                    for r in others):
        return None                                   # PART 2/3 of a short series, within a week of part 1
    return d[key]


def posted_film_of_bank(bank_id):
    """For a bank reel: the posted breakdown of the same film (another id), or None. The filler skips such a reel."""
    me = next((r for r in breakdowns() if r["id"] == bank_id), None)
    if not me:
        return None
    return next((r for r in breakdowns() if r["key"] == me["key"] and r["id"] != bank_id and r["posted"]), None)


def brief_line(today):
    films = sorted({r["film"] for r in done(today).values()}, key=str.lower)
    return f"- Breakdown films already done ({len(films)}; the plan check refuses them again, except a declared part 2/3 within a week): " + ", ".join(films)


if __name__ == "__main__":
    today = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    for k, r in sorted(done(today).items(), key=lambda kv: kv[1]["posted"] or kv[1]["date"]):
        print(f"{r['film']:<28} {r['where']:<9} {r['id']}  posted {r['posted'] or '-'}")
