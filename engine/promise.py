"""The promise card (AGENT.md 5.2): before a reel is made, the plan says why people Stop, Stay and Send, and how many
views it expects. Watch-only: it is logged with the reel and never blocks it. Settings: niches/<niche>/knowledge/promise.yaml."""
import re

from .settings import niche_dir

import yaml

PARTS = {"stop": ("see", "why", "skip_pct"), "stay": ("payoff", "at_s", "hold_pct"), "send": ("to", "why", "share_pct")}


def settings():
    p = niche_dir() / "knowledge" / "promise.yaml"
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


def _num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _named(text, names):
    t = text.lower()
    return [n for n in names or [] if re.search(r"(?<![a-z])" + re.escape(n.lower()) + r"(?![a-z])", t)]


def band_of(views, cfg):
    name = None
    for low, label in cfg.get("bands") or []:
        if views >= low:
            name = label
    return name


def estimate(card, hook, cfg):
    """The rough views from the gate estimates and the weights; None when the card has no numbers."""
    g, w = cfg.get("gates") or {}, cfg.get("weights") or {}
    skip, hold, share = (_num((card.get(k) or {}).get(f)) for k, f in (("stop", "skip_pct"), ("stay", "hold_pct"), ("send", "share_pct")))
    if skip is None or hold is None or share is None:
        return None, []
    first = " ".join(str(x) for x in (card.get("face"), (card.get("stop") or {}).get("see"), hook) if x)
    boost, pulls = 1.0, []
    for kind, key in (("star_face", "star_faces"), ("actress_face", "actress_faces"), ("big_name", "big_names")):
        hit = _named(first, cfg.get(key))
        if hit:
            boost *= (cfg.get("pool_boost") or {}).get(kind, 1.0)
            pulls += hit
    gs, gt, gn = g.get("stop") or {}, g.get("stay") or {}, g.get("send") or {}
    pas = max(1.0, 100 - skip) / max(1.0, 100 - gs.get("typical_skip_pct", 58))
    views = cfg.get("base_pool", 350) * boost * pas ** w.get("stop", 1.5)
    views *= (max(1.0, hold) / max(1.0, gt.get("typical_hold_pct", 20))) ** w.get("stay", 1.0)
    if skip <= gs.get("target_skip_pct", 45):                 # Instagram only widens the test when people stop
        views *= (max(0.05, share) / max(0.05, gn.get("typical_share_pct", 0.2))) ** w.get("send", 0.5)
    return int(round(views, -1)), pulls


def summary(plan, cfg=None):
    """What goes in the day log, posted.jsonl and metrics: the card, the targets, the band and a one-line read."""
    card = plan.get("promise")
    if not isinstance(card, dict):
        return None
    cfg = settings() if cfg is None else cfg
    hook = " ".join(l.get("text", "") for s in (plan.get("screens") or [])[:1] for l in s.get("lines") or []) or \
        (plan.get("screens") or [{}])[0].get("headline") or ""
    views, pulls = estimate(card, hook, cfg)
    g = cfg.get("gates") or {}
    targets = {"skip_pct": (g.get("stop") or {}).get("target_skip_pct"), "hold_pct": (g.get("stay") or {}).get("target_hold_pct"),
               "share_pct": (g.get("send") or {}).get("target_share_pct")}
    st, sy, se = (card.get(k) or {} for k in ("stop", "stay", "send"))
    line = (f"Stop {st.get('skip_pct', '—')}% skip · Stay {sy.get('hold_pct', '—')}% at {sy.get('at_s', '—')} s · "
            f"Send {se.get('share_pct', '—')}% · band {card.get('band', '—')}" + (f" (calc {band_of(views, cfg)})" if views is not None else ""))
    return {k: v for k, v in {"stop": st, "stay": sy, "send": se, "band": card.get("band"), "p_clear": _num(card.get("p_clear")), "calc_views": views,
                              "calc_band": band_of(views, cfg) if views is not None else None, "pulls": pulls or None,
                              "targets": targets, "round": cfg.get("round"), "line": line}.items() if v not in (None, {}, [])}


def notes(plan):
    """Plan-check notes for a missing or thin card. Notes only: the card blocks nothing while the Lab watches."""
    card = plan.get("promise")
    if not isinstance(card, dict):
        return ["No promise card ('promise': stop, stay, send, band; AGENT.md 5.2). It blocks nothing, but the Lab needs it."]
    out = []
    for part, fields in PARTS.items():
        missing = [f for f in fields if (card.get(part) or {}).get(f) in (None, "")]
        if missing:
            out.append(f"Promise card: '{part}' has no {', '.join(missing)}.")
    if not card.get("band"):
        out.append("Promise card: no predicted views band ('band', for example \"1k-2k\").")
    return out
