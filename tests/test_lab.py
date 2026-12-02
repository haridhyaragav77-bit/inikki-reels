"""The 10K Reel Lab's measuring (AGENT.md 9.5) with a pretend Drive and a pretend Instagram: readings at 1 h, 24 h and 7 d,
paid views kept apart, the four gates, the bar that climbs, the round table with precision and recall, the panel section.
Run: python -m tests.test_lab   (no keys)"""
import datetime as dt
import json
import sys

from engine import lab, panel, relay, status
from tests.test_control_room import FakeDrive, check


class FakeIG:
    def __init__(self):
        self.views, self.calls = {}, 0

    def insights(self, mid):
        self.calls += 1
        v = self.views.get(mid, 400)
        return {"views": v, "reach": int(v * 0.8), "shares": 8, "likes": 10, "reels_skip_rate": 30.0, "ig_reels_avg_watch_time": 10000}, None

    def get(self, path, **kw):
        if kw.get("breakdown") == "follow_type":
            return {"data": [{"total_value": {"breakdowns": [{"results": [{"dimension_values": ["FOLLOWER"], "value": 5},
                                                                          {"dimension_values": ["NON_FOLLOWER"], "value": 95}]}]}}]}
        if kw.get("fields") == "boost_ads_list":
            return {"boost_ads_list": {"data": [{"ad_id": "1"}]}} if path == "m-boost" else {}
        raise RuntimeError("unknown")


def main():
    d, ig = FakeDrive(), FakeIG()
    lab.LAB["since"] = "2000-01-01"
    now = status.now().replace(microsecond=0)
    post = lambda rid, mid, h, **k: {"reel_id": rid, "media_id": mid, "series": "breakdown", "seconds": 20,
                                     "posted_at": (now - dt.timedelta(hours=h)).isoformat(), **k}
    rows = [post("r-new", "m-new", 1.3), post("r-day", "m-day", 25), post("r-old", "m-old", 2), post("r-boost", "m-boost", 170)]
    d.write_text("status", "posted.jsonl", "".join(json.dumps(r) + "\n" for r in rows))

    reels = lab.marks(d, ig=ig, now=now)
    check("1h" in reels["m-new"] and "24h" not in reels["m-new"], "a reel 1.3 h old gets its 1-hour reading only")
    check("24h" in reels["m-day"] and "1h" not in reels["m-day"], "a reel 25 h old gets its 24-hour reading (1 h is too late now)")
    s = reels["m-new"]["1h"]
    check(s["skip_rate"] == 0.3 and s["watch_through"] == 0.5 and s["shares_per_100"] == 2.5 and s["nonfollower_pct"] == 95.0,
          f"the reading keeps skip, watch against length, shares per 100 viewers and strangers: {s}")
    calls = ig.calls
    lab.marks(d, ig=ig, now=now)
    check(ig.calls == calls, "a second tick reads nothing again")
    check(reels["m-boost"]["7d"].get("boosted") is True, "Instagram's ad list marks a boosted reel")

    # paid views: waiting until Harish gives the ad views, then unpaid = views - ad views
    c = lab.card(d)
    check(any(w["id"] == "r-boost" and "ad views" in w["why"] for w in c["waiting"]), "a boosted reel with no ad views waits")
    d.drop("1-boost.json", {"do": "boost", "reel_id": "r-boost", "ad_views": "300", "spend": 2779, "days": 5})
    relay.run(d)
    check(d.read_json("control", "boosts.json")["reels"]["r-boost"]["ad_views"] == 300, "the boost action keeps the ad views")
    c = lab.card(d)
    r = next(x for x in c["recent"] if x["id"] == "r-boost")
    check(r["unpaid"] == 100 and c["judged"] == 1, f"unpaid = 400 views - 300 from the ad = {r['unpaid']}")
    check(c["recent"][0]["gates"]["stop"]["ok"] is True and c["recent"][0]["gates"]["send"]["ok"] is True, "the gates read against the targets")

    # the round table: 12 judged reels, predictions from the promise card
    base = now - dt.timedelta(days=30)
    fake = {}
    views = [1200, 300, 1500, 1100, 200, 1300, 900, 1800, 2500, 2100, 400, 2200]
    for i, v in enumerate(views):
        fake[f"m{i}"] = {"reel_id": f"r{i}", "posted_at": (base + dt.timedelta(hours=i)).isoformat(), "7d": {"views": v},
                         **({"promise": {"band": "1k-2k" if v >= 1000 else "under 500"}} if i % 2 == 0 else {})}
    t = lab.table(fake, {}, preds={}, since="2000-01-01")
    check([r["bar"] for r in t["rows"]][:8] == [1000] * 8 and t["rows"][8]["bar"] == 2000, "the bar moves up after 5 of the last 10 clear 1,000")
    r1 = t["rounds"][0]
    check(r1["reels"] == 10 and r1["called"] == 5 and r1["precision"] is not None, f"round 1 has 10 reels and scores the 5 called: {r1}")
    check(t["rounds"][1]["complete"] is False, "round 2 is still open")
    md = lab.rounds_md(t)
    check("Precision" in md and "| r0 |" in md, "the round table is written in plain words")
    check(lab.band_low("1,000-2,000") == 1000 and lab.band_low([3000, 5000]) == 3000 and lab.band_low("10k+") == 10000, "bands are read in any form")

    # the panel
    P = {"lab": lab.card(d)}
    txt = "\n".join(panel.lab_text(P["lab"]))
    check("THE FOUR GATES" in txt and "bar 1,000" in txt and "r-boost" in txt, "the panel shows the four gates")
    check("@" not in txt and "http" not in txt, "nothing private on the panel")
    print("\nALL PASSED" if not check.failed else f"\n{check.failed} FAILED")
    sys.exit(1 if check.failed else 0)


if __name__ == "__main__":
    main()
