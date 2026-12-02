"""The 10K Reel Lab's measuring (AGENT.md 9.5). No AI, no tokens.

Every posted reel is read three times: 1 hour, 24 hours and 7 days after it posts (config/lab.yaml `marks`). Each reading
keeps views, viewers, the skip rate, average watch against length, shares per 100 viewers and the % of non-followers.
Boosted (paid) views are split from unpaid ones: Harish's "boost" action gives the ad's views; a reel Instagram shows as
boosted but with no ad views yet is left out of the judging until he does. Reels are judged only on unpaid views at 7 days.

The round table: judged reels in order of posting, 10 to a round. Each row has the promise card's predicted band, the bar
in force, and whether the reel cleared it; each round has precision (of the reels it said would clear, how many did) and
recall (of the reels that cleared, how many it called). The bar moves up when 5 of the last 10 judged reels clear it.

    marks(drive)       the readings that are due (the news-watch tick runs this every 20 minutes, the nightly job too)
    card(drive)        the four gates and the rounds for the panel (status/lab.json)
"""
import datetime as dt
import json
import re
import sys

from .settings import ROOT, load_yaml
from . import status
from .day import load_json_lines

LAB = load_yaml("config/lab.yaml")
GIT_MARKS = ROOT / "data" / "metrics" / "marks.jsonl"
GIT_ROUNDS = ROOT / "data" / "metrics" / "rounds.md"
KEEP_DAYS = 120


# ---------------------------------------------------------------- one reading
def reading(m, seconds, follow=None):
    """Instagram's numbers for one reel → the Lab's reading."""
    views, reach = m.get("views"), m.get("reach")
    r = {"views": views, "viewers": reach, "likes": m.get("likes"), "shares": m.get("shares"), "saves": m.get("saved"),
         "comments": m.get("comments"), "follows": m.get("follows")}
    skip = next((m[k] for k in ("reels_skip_rate", "ig_reels_skip_rate", "skip_rate") if m.get(k) is not None), None)
    if skip is not None:
        skip = float(skip)
        r["skip_rate"] = round(skip / 100 if skip > 1 else skip, 4)
    if m.get("ig_reels_avg_watch_time"):
        r["avg_watch_s"] = round(float(m["ig_reels_avg_watch_time"]) / 1000, 1)
        if seconds:
            r["watch_through"] = round(r["avg_watch_s"] / float(seconds), 4)
    if reach and m.get("shares") is not None:
        r["shares_per_100"] = round(float(m["shares"]) * 100 / float(reach), 2)
    if follow:
        tot = sum(follow.values())
        if tot:
            r["nonfollower_pct"] = round(100.0 * follow.get("NON_FOLLOWER", 0) / tot, 1)
    return {k: v for k, v in r.items() if v is not None}


def follow_split(ig, media_id):
    """Views by follower / non-follower, when Instagram gives the breakdown; None when it does not (fail soft)."""
    for metric in ("views", "reach"):
        try:
            j = ig.get(f"{media_id}/insights", metric=metric, breakdown="follow_type", metric_type="total_value")
        except Exception:
            continue
        out = {}
        for d in j.get("data") or []:
            for b in ((d.get("total_value") or {}).get("breakdowns") or []):
                for x in b.get("results") or []:
                    key = str((x.get("dimension_values") or ["?"])[0]).upper()
                    out[key] = out.get(key, 0) + int(x.get("value") or 0)
        if out:
            return out
    return None


def boosted_by_api(ig, media_id):
    """True when Instagram lists an ad on this reel; None when it cannot say (the token may lack the ad permission)."""
    try:
        j = ig.get(media_id, fields="boost_ads_list")
    except Exception:
        return None
    ads = (j.get("boost_ads_list") or {})
    ads = ads.get("data") if isinstance(ads, dict) else ads
    return bool(ads)


# ---------------------------------------------------------------- the readings that are due
def _posted(drive):
    try:
        return load_json_lines(drive.read_text("status", "posted.jsonl") or "")
    except Exception:
        return []


def _load(drive):
    try:
        cur = drive.read_json("status", "marks.json") or {}
    except Exception:
        cur = {}
    return cur.get("reels") or {}


def due(p, rec, now):
    """Which marks this reel needs now: past the mark, not yet read, and not too late."""
    try:
        age = (now - dt.datetime.fromisoformat(p["posted_at"])).total_seconds() / 3600
    except Exception:
        return []
    out = []
    for name, mk in (LAB.get("marks") or {}).items():
        if name not in rec and mk["at_h"] <= age <= mk["at_h"] + mk.get("late_h", 6):
            out.append(name)
    return out


def marks(drive, ctl=None, ig=None, now=None):
    now = now or status.now()
    reels = _load(drive)
    todo = []
    for p in _posted(drive):
        if not p.get("media_id"):
            continue
        rec = reels.get(p["media_id"]) or {}
        names = due(p, rec, now)
        if names:
            todo.append((p, names))
    if not todo:
        return reels
    if ig is None:
        from .instagram import Instagram
        ig = Instagram()
    for p, names in todo:
        mid = p["media_id"]
        try:
            m, _ = ig.insights(mid)
        except Exception as e:
            print("lab reading skipped:", p.get("reel_id"), str(e)[:120], file=sys.stderr)
            continue
        rec = reels.setdefault(mid, {})
        rec.update({k: p.get(k) for k in ("reel_id", "series", "posted_at", "seconds", "hook", "trial") if p.get(k) is not None})
        if p.get("promise"):
            rec["promise"] = p["promise"]
        snap = reading(m, p.get("seconds"), follow_split(ig, mid))
        snap["age_h"] = round((now - dt.datetime.fromisoformat(p["posted_at"])).total_seconds() / 3600, 1)
        snap["at"] = status.stamp()
        if names[-1] != "1h":                        # an ad is never on in the first hour; ask from 24 h on
            b = boosted_by_api(ig, mid)
            if b is not None:
                snap["boosted"] = b
        for n in names:                              # a late run fills every mark it passed with the one reading
            rec[n] = snap
    cut = (now - dt.timedelta(days=KEEP_DAYS)).isoformat()
    reels = {k: v for k, v in reels.items() if str(v.get("posted_at", "")) >= cut}
    drive.write_json("status", "marks.json", {"updated": status.stamp(), "reels": reels})
    return reels


def to_git(reels):
    """The nightly copy in the repository (text only), so the history outlives Drive's 120 days."""
    GIT_MARKS.parent.mkdir(parents=True, exist_ok=True)
    old = {x.get("media_id"): x for x in load_json_lines(GIT_MARKS.read_text(encoding="utf-8") if GIT_MARKS.exists() else "")}
    for mid, r in reels.items():
        old[mid] = {"media_id": mid, **r}
    rows = sorted(old.values(), key=lambda x: str(x.get("posted_at")))
    GIT_MARKS.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows), encoding="utf-8")


# ---------------------------------------------------------------- paid and unpaid
def boosts(drive):
    try:
        return (drive.read_json("control", "boosts.json") or {}).get("reels") or {}
    except Exception:
        return {}


def unpaid(rec, snap, boost):
    """(unpaid views, why not) for one reading."""
    if not snap or snap.get("views") is None:
        return None, "not read"
    if boost and boost.get("ad_views") is not None:
        return max(0, int(snap["views"]) - int(boost["ad_views"])), None
    if boost or snap.get("boosted") or any((rec.get(n) or {}).get("boosted") for n in ("24h", "7d")):
        return None, "boosted: ad views needed"
    return int(snap["views"]), None


# ---------------------------------------------------------------- gates, bands, rounds
def gate(name, rec):
    g = LAB["gates"][name]
    snap = rec.get(g.get("mark")) if g.get("mark") else (rec.get("7d") or rec.get("24h") or rec.get("1h"))
    v = (snap or {}).get(g["metric"])
    if v is None:
        return {"value": None, "ok": None}
    ok = v <= g["target"] if g.get("better") == "lower" else v >= g["target"]
    return {"value": v, "ok": ok}


def band_of(views):
    for lo, hi, label in LAB.get("bands") or []:
        if views >= lo and (hi is None or views < hi):
            return label
    return None


def band_low(band):
    """A predicted band → its lower edge in views. Takes "1k-2k", "1,000-2,000", [1000, 2000] or a label from config."""
    if band is None:
        return None
    if isinstance(band, (list, tuple)) and band:
        return float(band[0] or 0)
    s = str(band).strip().lower().replace(",", "")
    for lo, hi, label in LAB.get("bands") or []:
        if s == label.lower():
            return float(lo)
    if s.startswith("under") or s.startswith("<"):
        return 0.0
    m = re.match(r"(\d+(?:\.\d+)?)\s*(k?)", s)
    return float(m.group(1)) * (1000 if m.group(2) else 1) if m else None


def predictions():
    """lab/predictions.jsonl, written by the planning run when a promise card is filled: one line per reel."""
    p = ROOT / "lab" / "predictions.jsonl"
    try:
        return {x.get("reel_id"): x for x in load_json_lines(p.read_text(encoding="utf-8")) if x.get("reel_id")}
    except Exception:
        return {}


def promise_of(rec, preds):
    pr = rec.get("promise") or preds.get(rec.get("reel_id")) or {}
    return {"band": pr.get("band"), "p_clear": pr.get("p_clear")} if (pr.get("band") or pr.get("p_clear") is not None) else None


def said_clear(pr, bar):
    if not pr:
        return None
    if pr.get("p_clear") is not None:
        return float(pr["p_clear"]) >= 0.5
    lo = band_low(pr.get("band"))
    return None if lo is None else lo >= bar


def _score(rows):
    called = [r for r in rows if r["said"] is not None]
    tp = sum(1 for r in called if r["said"] and r["cleared"])
    fp = sum(1 for r in called if r["said"] and not r["cleared"])
    fn = sum(1 for r in called if not r["said"] and r["cleared"])
    ps = [r for r in called if r.get("p") is not None]
    return {"reels": len(rows), "called": len(called), "cleared": sum(1 for r in rows if r["cleared"]),
            "precision": round(tp / (tp + fp), 2) if tp + fp else None, "recall": round(tp / (tp + fn), 2) if tp + fn else None,
            "calibration": {"said": round(sum(r["p"] for r in ps) / len(ps), 2), "came_true": round(sum(1 for r in ps if r["cleared"]) / len(ps), 2)} if ps else None}


def table(reels, boost, preds=None, since=None):
    """The judged reels in posting order with the bar in force, and the rounds."""
    preds = predictions() if preds is None else preds
    since = since or str(LAB.get("since") or "2000-01-01")
    bars, mu, size = LAB["bars"], LAB.get("move_up") or {"clear": 5, "of": 10}, int(LAB.get("round_size") or 10)
    i, window, rows, waiting = 0, [], [], []
    for mid, rec in sorted(reels.items(), key=lambda kv: str(kv[1].get("posted_at"))):
        if str(rec.get("posted_at", ""))[:10] < since:
            continue
        if "7d" not in rec:
            continue
        v, why = unpaid(rec, rec["7d"], boost.get(rec.get("reel_id")))
        if v is None:
            waiting.append({"id": rec.get("reel_id"), "why": why})
            continue
        bar = bars[i]
        pr = promise_of(rec, preds)
        row = {"id": rec.get("reel_id"), "series": rec.get("series"), "posted": str(rec.get("posted_at"))[:10], "bar": bar,
               "band": (pr or {}).get("band"), "p": (pr or {}).get("p_clear"), "said": said_clear(pr, bar),
               "unpaid_7d": v, "actual_band": band_of(v), "cleared": v >= bar, "round": len(rows) // size + 1}
        rows.append(row)
        window = (window + [row["cleared"]])[-int(mu["of"]):]
        if i + 1 < len(bars) and sum(window) >= int(mu["clear"]):
            i, window = i + 1, []
    rounds = []
    for n in sorted({r["round"] for r in rows}):
        rs = [r for r in rows if r["round"] == n]
        rounds.append({"round": n, "bar": rs[0]["bar"], "complete": len(rs) >= size, **_score(rs)})
    top = bars[i] == bars[-1]
    return {"bar": bars[i], "next_bar": None if top else bars[i + 1],
            "window": {"clear": sum(window), "of": len(window), "need": 8 if top else int(mu["clear"]), "size": int(mu["of"])},
            "rows": rows, "rounds": rounds, "overall": _score(rows), "waiting": waiting}


def card(drive, now=None):
    """What the panel shows: the gate targets, the last reels against the four gates, the bar and the rounds."""
    reels, boost = _load(drive), boosts(drive)
    t = table(reels, boost)
    recent = []
    for mid, rec in sorted(reels.items(), key=lambda kv: str(kv[1].get("posted_at")), reverse=True)[:8]:
        last = rec.get("7d") or rec.get("24h") or rec.get("1h") or {}
        v, why = unpaid(rec, last, boost.get(rec.get("reel_id")))
        recent.append({"id": rec.get("reel_id"), "series": rec.get("series"), "posted": str(rec.get("posted_at"))[:16],
                       "read": "7d" if rec.get("7d") else ("24h" if rec.get("24h") else ("1h" if rec.get("1h") else None)),
                       "views": last.get("views"), "unpaid": v, "paid_note": why, "nonfollower_pct": last.get("nonfollower_pct"),
                       "avg_watch_s": last.get("avg_watch_s"), "seconds": rec.get("seconds"),
                       "gates": {g: gate(g, rec) for g in LAB["gates"]}})
    return {"updated": status.stamp(), "targets": {g: {"say": x["say"], "what": x["what"], "target": x["target"], "better": x.get("better")}
                                                   for g, x in LAB["gates"].items()},
            "bar": t["bar"], "next_bar": t["next_bar"], "window": t["window"], "recent": recent,
            "rounds": t["rounds"][-6:], "overall": t["overall"], "waiting": t["waiting"][-6:], "judged": len(t["rows"])}


def rounds_md(t):
    """data/metrics/rounds.md: the round table in plain words, for the Lab's round report."""
    L = ["# Reel Lab rounds (worked out by code from unpaid views at 7 days; engine/lab.py)", "",
         f"Bar now: {t['bar']:,} unpaid views. Last {t['window']['of']} judged: {t['window']['clear']} cleared (move up at {t['window']['need']}).",
         "", "| Round | Bar | Reels | Cleared | Called | Precision | Recall | Said / came true |", "|---|---|---|---|---|---|---|---|"]
    for r in t["rounds"]:
        c = r.get("calibration") or {}
        L.append(f"| {r['round']}{'' if r['complete'] else ' (open)'} | {r['bar']:,} | {r['reels']} | {r['cleared']} | {r['called']} | "
                 f"{'—' if r['precision'] is None else r['precision']} | {'—' if r['recall'] is None else r['recall']} | "
                 f"{c.get('said', '—')} / {c.get('came_true', '—')} |")
    L += ["", "| Reel | Posted | Round | Bar | Predicted | Unpaid 7 d | Band | Cleared | Call |", "|---|---|---|---|---|---|---|---|---|"]
    for r in t["rows"][-40:]:
        call = "—" if r["said"] is None else ("right" if r["said"] == r["cleared"] else "wrong")
        L.append(f"| {r['id']} | {r['posted']} | {r['round']} | {r['bar']:,} | {r['band'] or '—'} | {r['unpaid_7d']:,} | {r['actual_band']} | "
                 f"{'yes' if r['cleared'] else 'no'} | {call} |")
    if t["waiting"]:
        L += ["", "Waiting: " + "; ".join(f"{w['id']} ({w['why']})" for w in t["waiting"])]
    return "\n".join(L) + "\n"


def nightly(drive, ctl=None):
    """After the nightly stats: any late readings, the git copy, the round table and status/lab.json."""
    try:
        reels = marks(drive, ctl)
    except Exception as e:
        print("lab readings skipped:", str(e)[:160], file=sys.stderr)
        reels = _load(drive)
    to_git(reels)
    GIT_ROUNDS.write_text(rounds_md(table(reels, boosts(drive))), encoding="utf-8")
    c = card(drive)
    drive.write_json("status", "lab.json", c)
    print(f"lab: {len(reels)} reels with readings, {c['judged']} judged, bar {c['bar']}")
    return c


def main():
    from .drive import Drive
    from .control import Control
    d = Drive()
    if Control(d).mode == "sleep":
        print("Asleep: no Lab readings.")
        return
    nightly(d)


if __name__ == "__main__":
    main()
