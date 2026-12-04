"""No repeated breakdowns (Harish, 29 Nov: "we keep repeating" Vikram Vedha). Run: python -m tests.test_history   (no keys)"""
import copy
import json
import sys

from engine import history as H, plancheck
from tests.test_control_room import check


def main():
    vv = json.load(open("plans/2026-11-28/2026-11-28-breakdown-vikram-vedha-vetal-tale.json", encoding="utf-8"))
    again = copy.deepcopy(vv)
    again["id"] = "2026-11-30-breakdown-vikram-vedha-again"
    r = H.repeat_of(again)
    check(r and r["key"] == "vikram vedha", "a second Vikram Vedha breakdown is caught")
    errors, _ = plancheck.check(again)
    check(any("already has a breakdown" in e for e in errors), "the plan check refuses it")
    fresh = copy.deepcopy(again)
    fresh["screens"][0]["film"] = "IRUVAR"          # Nayakan went to the bank on 2 Dec
    check(H.repeat_of(fresh) is None, "a film not done yet passes")
    check(H.repeat_of(vv) is None, "plans made before 30 Nov stay as they were")
    # Leo went to the bank on 4 Dec, so The Matrix (also failed to render on 29 Nov, never posted) is the example
    leo = json.load(open("plans/2026-11-29/2026-11-29-breakdown-matrix-will-smith-no.json", encoding="utf-8"))
    leo["id"] = "2026-11-30-breakdown-matrix-again"
    check(H.repeat_of(leo) is None, "a plan that failed and never posted can be made again the next day")

    # parts: PART 2/3 within a week of part 1 is allowed
    real = H.breakdowns
    H.breakdowns = lambda: [{"id": "2026-11-30-breakdown-x-1", "date": "2026-11-30", "film": "X", "key": "x", "where": "day",
                             "posted": "2026-11-30", "part": "1/3", "remake_of": None}]
    p2 = {"series": "film-breakdown", "id": "2026-12-02-breakdown-x-2", "lead": {"part": "2/3"}, "screens": [{"film": "X"}]}
    check(H.repeat_of(p2) is None, "a declared part 2/3 within a week is allowed")
    p2["lead"] = {}
    check(H.repeat_of(p2) is not None, "without lead.part it is a repeat")
    H.breakdowns = lambda: [{"id": "2026-12-01-breakdown-y", "date": "2026-12-01", "film": "Y", "key": "y", "where": "day",
                             "posted": None, "part": None, "remake_of": None}]
    check(H.repeat_of({"series": "film-breakdown", "id": "2026-12-01-breakdown-y-2", "screens": [{"film": "Y"}]}) is not None,
          "two breakdowns of one film on the same day are caught")
    # the slot filler never uses a bank reel whose film was posted under another id
    H.breakdowns = lambda: [{"id": "bank-x", "date": "2026-11-20", "film": "X", "key": "x", "where": "bank", "posted": None, "part": None, "remake_of": None},
                            {"id": "2026-11-25-breakdown-x", "date": "2026-11-25", "film": "X", "key": "x", "where": "day", "posted": "2026-11-25",
                             "part": None, "remake_of": None}]
    check(H.posted_film_of_bank("bank-x") is not None, "a bank reel of a posted film is held back from the filler")
    H.breakdowns = real
    line = H.brief_line("2026-11-30")
    check("Vikram Vedha" in line and len(line) < 1200, "the brief gets one short line with the done films")
    print("\nALL PASSED" if not check.failed else "\nFAILED")
    sys.exit(1 if check.failed else 0)


if __name__ == "__main__":
    main()
