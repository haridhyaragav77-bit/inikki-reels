"""26 Nov 2026 (Harish): every reel posted
as a Trial Reel (non-followers first), and a safe cover frame. Run: python -m tests.test_quality   (no keys, no Drive)"""
import sys

from engine import post as P
from tests.test_control_room import check


def main():
    real = P._post_cfg                                  # the real file, as YAML reads it (29 Nov: a bare "on:" key read as True)
    check(all(P.trial_of({"series": s}) is None for s in ("film-breakdown", "trailer-breakdown", "movie-recommendations",
                                                          "movie-review", "trusted-review", "movie-updates", "breaking-news")),
          "the real settings: no Trial Reels while the page is kept from non-followers (Harish, 1 Dec)")
    P._post_cfg = real
    P._post_cfg = lambda: {"trial_reels": {"on": True, "series": "all", "graduation": "SS_PERFORMANCE"}, "cover_fallback_s": 2.6}
    check(P.trial_of({"series": "movie-updates"}) == "SS_PERFORMANCE", "every reel goes to non-followers first")
    check(P.trial_of({"series": "movie-updates", "trial": False}) is None, "a plan can still say trial: false")
    P._post_cfg = lambda: {"trial_reels": {"on": False}}
    check(P.trial_of({"series": "movie-updates"}) is None, "trial reels switch off with on: false")
    check(P.thumb_ms({"cover_t": 2.58}) == 2580, "the cover time from the render is used")
    check(P.thumb_ms({"cover_t": 0}) == 2600 and P.thumb_ms({}) == 2600, "no cover time: late in the title screen, never 1 s")

    class IG:
        calls = []
        def create_reel(self, local, cap, thumb_offset_ms=None, trial=None):
            IG.calls.append(trial)
            if trial:
                raise RuntimeError("trial_params not allowed")
            return "c1"
    P._post_cfg = lambda: {"trial_reels": {"on": True}}
    cid, tr = P.create(IG(), "x.mp4", {"reel_id": "r", "series": "s"})
    check(cid == "c1" and tr is None and IG.calls == ["SS_PERFORMANCE", None], "if Instagram refuses a Trial Reel, it posts as a normal reel")

    # 30 Nov: Instagram takes the upload as a Trial Reel but will not publish it as one -> the slot still posts, as a normal reel
    from engine import instagram as I

    class FakeIG:
        made = []
        def me(self): return {}
        def create_reel(self, local, cap, thumb_offset_ms=None, trial=None):
            FakeIG.made.append(trial)
            return "trial-c" if trial else "normal-c"
        def create_reel_from_url(self, url, cap, thumb_offset_ms=None, trial=None):
            FakeIG.made.append(("link", trial))
            return "trial-c"
        def wait_ready(self, cid, timeout=900): return {"status_code": "FINISHED"}
        def copyright_status(self, cid): return {"status": "complete"}
        def get(self, cid, fields=""): return {"status_code": "FINISHED"}
        def publish(self, cid, trial=False):
            if cid == "trial-c":
                raise I.InstagramError("Trial reels are not available for this account")
            return "m1", {"permalink": "https://www.instagram.com/reel/x/"}
        def comment(self, mid, text): return {}

    class Drive:
        links = []
        def download(self, fid, out): return out

        class svc:
            @staticmethod
            def permissions():
                class P:
                    def create(self, **k):
                        Drive.links.append("open")
                        return type("X", (), {"execute": lambda self: {"id": "p1"}})()
                    def delete(self, **k):
                        Drive.links.append("closed")
                        return type("X", (), {"execute": lambda self: {}})()
                return P()

    class Day:
        rec = {}
        def upsert(self, rid, **kw): Day.rec.update(kw)

    class Ctl:
        mode = "run"
        def __init__(self, *a): pass

    keep = (I.Instagram, P.Control, P._append_line, P.time.sleep, P.status.alert)
    I.Instagram, P.Control, P._append_line, P.time.sleep, P.status.alert = FakeIG, Ctl, (lambda *a, **k: None), (lambda s: None), (lambda *a, **k: None)
    P._post_cfg = lambda: {"trial_reels": {"enabled": True, "series": "all"}, "trial_retry": {"waits_s": [30, 60]}}
    ok = P.publish(Drive(), Day(), {"reel_id": "r2", "series": "movie-updates", "drive_reel": "f1", "caption": "c #iNiKKi"}, Ctl())
    I.Instagram, P.Control, P._append_line, P.time.sleep, P.status.alert = keep
    check(ok and Day.rec.get("state") == "posted" and Day.rec.get("trial_used") is False
          and FakeIG.made == [("link", "SS_PERFORMANCE"), ("link", "SS_PERFORMANCE"), None] and Drive.links == ["open", "open", "closed", "closed"],
          "a Trial Reel goes up from a link kept open until publish; refused after retries and a fresh upload, it posts as a normal reel "
          "in the same slot (30 Nov evening) and both links are closed")
    P._post_cfg = real
    return 1 if check.failed else 0


if __name__ == "__main__":
    sys.exit(main())
