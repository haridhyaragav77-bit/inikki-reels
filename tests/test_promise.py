"""The promise card (AGENT.md 5.2): logged with every reel, never blocks one. Run: python -m tests.test_promise (no keys)"""
import sys

from engine import plancheck as pc
from engine import promise as pr

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


cfg = pr.settings()
check(cfg.get("gates") and cfg.get("weights") and cfg.get("star_faces") and cfg.get("actress_faces"), "settings file has gates, weights and face lists")

CARD = {"stop": {"see": "Nayanthara's face, huge, with ₹100 CR", "why": "a star and a number", "skip_pct": 40},
        "stay": {"payoff": "the real box office", "at_s": 9, "hold_pct": 30},
        "send": {"to": "the friend who argued about it", "why": "proves a point", "share_pct": 1.2}, "band": "1k-2k", "p_clear": 0.6}
plan = {"reel_id": "2026-12-03-test", "series": "movie-updates", "screens": [{"kind": "title", "lines": [{"text": "BOX OFFICE WAR 🔥"}]}], "promise": CARD}
s = pr.summary(plan, cfg)
check(s["band"] == "1k-2k" and s["targets"]["skip_pct"] == cfg["gates"]["stop"]["target_skip_pct"], "summary keeps the band and adds the round's targets")
check("Nayanthara" in (s.get("pulls") or []), "an actress face in second 1 is found")
check(isinstance(s.get("calc_views"), int) and s.get("calc_band"), f"a rough estimate and band ({s.get('calc_views')}, {s.get('calc_band')})")
check(s.get("p_clear") == 0.6, "the chance of clearing the bar is logged")
check(s["line"].startswith("Stop 40% skip"), "one-line read for the panel")

# Se7en (26 Nov): 7.1% shares but 67% skip -> the send gate does not count, the estimate stays small
se7en = {"stop": {"see": "x", "why": "y", "skip_pct": 67}, "stay": {"payoff": "p", "at_s": 20, "hold_pct": 25},
         "send": {"to": "t", "why": "w", "share_pct": 7.1}}
v, _ = pr.estimate(se7en, "", cfg)
check(v < 500, f"a weak stop sinks a strong send (Se7en-like card: {v})")

check(pr.summary({"screens": []}, cfg) is None, "no card: nothing logged")
check(any("No promise card" in n for n in pr.notes({})), "no card: a note")
check(any("'send' has no" in n for n in pr.notes({"promise": {"stop": CARD["stop"], "stay": CARD["stay"], "band": "1k-2k"}})), "thin card: a note")
check(pr.notes(plan) == [], "a full card: no notes")
E, W = pc.check({"reel_id": "x", "series": "movie-updates", "screens": []})
check(not any("promise" in e.lower() for e in E) and any("promise" in w.lower() for w in W), "the plan check only notes the card, never refuses")

sys.exit(1 if failed else 0)
