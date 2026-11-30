"""30 Nov 2026: the Breaking run starts from the hourly check, with no key (Harish: "help me sort this out yourself").
Run: python -m tests.test_run_due   (no keys, no git)"""
import datetime as dt
import importlib.util
import sys

from tests.test_control_room import check

spec = importlib.util.spec_from_file_location("run_due", "tools/run_due.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
IST = R.IST


def t(hm, day=30):
    return dt.datetime(2026, 11, day, *map(int, hm.split(":")), tzinfo=IST)


def main():
    a = {"at": "2026-11-30T10:05+05:30", "text": "Breaking lead from the news watch: FIRST SOURCE ...", "fired": False}
    b = {"at": "2026-11-30T11:10+05:30", "text": "Breaking lead from the news watch: HOT ...", "fired": False}
    check(R.breaking_state([a], None, t("10:37"), False)[0] == "due", "a fresh lead is due at the next hourly check")
    check(R.breaking_state([a], t("10:50"), t("11:37"), False)[0] == "none", "a lead main has taken a Breaking run's work for is done")
    check(R.breaking_state([a, b], t("10:50"), t("11:37"), False) == ("due", "lead from 11:10; the run reads data/control/breaking.json"),
          "a second, newer lead is due after the first was handled")
    check(R.breaking_state([dict(a, fired=True)], None, t("10:37"), False)[0] == "none", "a lead woken at once by the optional key is not started twice")
    check(R.breaking_state([a], None, t("13:30"), False)[0] == "none", "a lead over 3 hours old is stale")
    check(R.breaking_state([a], None, dt.datetime(2026, 12, 1, 8, 37, tzinfo=IST), False)[0] == "none", "yesterday's lead is never started")
    check(R.breaking_state([a], None, t("10:37"), True)[0] == "done", "a Breaking run's work waiting for Sync is not started again")
    check(R.breaking_state([], None, t("10:37"), False)[0] == "none", "no lead: nothing to start")
    check(R.model_of("opus medium") == "claude-opus-5-5 effort=medium", "the models line names the model and effort")

    # the news watch saves the lead where the check reads it (no key needed); nothing is pushed from a test
    import pathlib
    import tempfile
    from engine import watch as W
    keep = (W.LEADS, W.save_leads, W.secret)
    W.LEADS = pathlib.Path(tempfile.mkdtemp()) / "breaking.json"
    W.save_leads, W.secret = (lambda: "not on GitHub"), (lambda name: None)
    m1, m2 = W.fire_breaking("lead one"), W.fire_breaking("lead two")
    book = __import__("json").loads(W.LEADS.read_text(encoding="utf-8"))
    W.LEADS, W.save_leads, W.secret = keep
    check(m1.startswith("saved for the hourly check") and [x["text"] for x in book["leads"]] == ["lead one", "lead two"]
          and not any(x["fired"] for x in book["leads"]), "the watch saves each lead for the hourly check, oldest first")
    # the Engine's clock (30 Nov audit): GitHub's own watchdog fires only every few hours, so the hourly check restarts it
    class Done:
        def __init__(self, rc, out=""):
            self.returncode, self.stdout, self.stderr = rc, out, ""
    sent = []

    def gh(going):
        def run(cmd, **kw):
            sent.append(cmd)
            return Done(0, going) if "runs?per_page=5" in cmd[2] else Done(0)
        return run
    real_which, R.shutil.which = R.shutil.which, (lambda name: "/usr/bin/gh")
    check(R.metronome("o/r", gh("1")) == "running" and not any("POST" in c for c in sent), "a running clock is left alone")
    check(R.metronome("o/r", gh("0")).startswith("restarted") and sum("POST" in c for c in sent) == 1, "a stopped clock is started again")
    check(R.metronome("o/r", lambda cmd, **kw: Done(1)).startswith("unknown"), "no answer from GitHub: nothing is started")
    R.shutil.which = real_which
    print("\nALL PASSED" if not check.failed else "\nFAILED")
    return 1 if check.failed else 0


if __name__ == "__main__":
    sys.exit(main())
