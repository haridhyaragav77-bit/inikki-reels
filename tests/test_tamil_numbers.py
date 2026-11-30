"""Years, dates and amounts said as Tamil words (engine/tamil_numbers.py), and the drawing fix of 30 Nov 2026
(templates/_shared/runtime.js: a cue given as a plain word stopped two breakdown reels). No keys, no voice service.
Run: python -m tests.test_tamil_numbers"""
import json
import shutil
import subprocess
import sys

from engine import tamil_numbers as TN
from engine.settings import ROOT

failed = 0


def check(cond, what):
    global failed
    print(("ok   " if cond else "FAIL ") + what)
    failed += 0 if cond else 1


def said(line):
    return TN.prepare(line)[0]


def main():
    W = TN.words
    check(W(1993) == "ஆயிரத்து தொள்ளாயிரத்து தொண்ணூத்தி மூணு", "1993 is said in Tamil")
    check(W(2003) == "ரெண்டாயிரத்து மூணு" and W(2024) == "ரெண்டாயிரத்து இருபத்தி நாலு" and W(2000) == "ரெண்டாயிரம்", "2003, 2024, 2000")
    check(W(460) == "நானூத்தி அறுபது" and W(25) == "இருபத்தி அஞ்சு" and W(13) == "பதிமூணு", "the colloquial words the scripts use")
    check(W(100000) == "ஒரு லட்சம்" and W(15000000) == "ஒரு கோடியே அம்பது லட்சம்", "lakhs and crores")
    # the lines from real breakdowns (22-30 Nov) that were said wrongly
    check(said("1993-ல நிஜமா நடந்தது.") == "ஆயிரத்து தொள்ளாயிரத்து தொண்ணூத்தி மூணுல நிஜமா நடந்தது.", "a year with -ல")
    check(said("2020 ஏப்ரல் 9.") == "ரெண்டாயிரத்து இருபது ஏப்ரல் ஒம்பது.", "a date: year, month, day")
    check(said("ஜனவரி 29 அன்னிக்கு,") == "ஜனவரி இருபத்தி ஒம்பது அன்னிக்கு,", "a day of the month")
    check(said("2003 ஆகஸ்ட்ல,") == "ரெண்டாயிரத்து மூணு ஆகஸ்ட்ல,", "a year before a month")
    check(said("2000-ல") == "ரெண்டாயிரத்துல" and said("2018இல்") == "ரெண்டாயிரத்து பதினெட்டில்", "endings join the way they are said")
    check(said("13-ஆம் தேதி") == "பதிமூணாம் தேதி" and said("2ம் பாகம்") == "ரெண்டாம் பாகம்" and said("3வது") == "மூணாவது", "ordinals")
    check(said("90s-ல") == "தொண்ணூறுகள்ல" and said("30%") == "முப்பது சதவீதம்" and said("4.5") == "நாலரை", "decades, percent, a half")
    check(said("₹644 கோடி") == "அறுநூத்தி நாப்பத்தி நாலு கோடி" and said("₹1 டிக்கெட்") == "ஒரு ரூபாய் டிக்கெட்", "money")
    check(said("1 படம்") == "ஒரு படம்" and said("ஜனவரி 1 அன்னிக்கு") == "ஜனவரி ஒண்ணு அன்னிக்கு", "'one film' and 'January 1'")
    check(said("F1 கார், 4K, 3D, 7G") == "F1 கார், 4K, 3D, 7G", "names with Latin letters are left to the voice")
    check(said("2.0 படம்") == "டூ பாயிண்ட் ஓ படம்" and said("96 படம்") == "தொண்ணூத்தி ஆறு படம்", "film titles that are numbers")
    check(said("ஒரு ரூபாய் டிக்கெட்.") == "ஒரு ரூபாய் டிக்கெட்.", "a line with no digits is unchanged")
    # word timings come back one per written word, so subtitles show "1993-ல" and a cue on "1993" still lands
    text, plan = TN.prepare("1993-ல நிஜமா நடந்தது.")
    spoken = [{"w": w.strip(TN.STRIP), "t": round(0.5 * k, 2), "d": 0.4} for k, w in enumerate(text.split())]
    j = TN.join_words(spoken, plan)
    check([w["w"] for w in j] == ["1993-ல", "நிஜமா", "நடந்தது"] and j[0]["t"] == 0 and abs(j[0]["d"] - 1.9) < 1e-6, "timings joined back to the written words")
    check(TN.join_words(spoken[:-1], plan) == spoken[:-1], "a voice that split the line differently keeps its own words")
    text, plan = TN.prepare("ஜனவரி 13.")
    j = TN.join_words([{"w": "ஜனவரி", "t": 0, "d": .4}, {"w": "பதிமூணு", "t": .5, "d": .4}], plan)
    check([w["w"] for w in j] == ["ஜனவரி", "13"], "a one-word number keeps its written form for cues")
    # the voice step uses it for both voices
    src = (ROOT / "engine" / "render" / "audio.py").read_text(encoding="utf-8")
    check(src.count("joined(") >= 2 and "TN.prepare(said(text), text)" in src, "both voices get the Tamil number words")

    # the drawing fix: a cue given as a plain word is a word, and a time that is not a number never reaches the canvas
    node = shutil.which("node")
    if not node:
        print("skip the drawing check: node is not installed here")
    else:
        js = """
import(process.argv[1]).then(R => {
  const env = { tl: { screens: [{ start: 10, end: 20, words: [{ w: 'உயிர்', t: 13, d: .4 }] }] }, warnings: [] };
  console.log(JSON.stringify([R.cue(env, 0, 'உயிர்', 1.6), R.cue(env, 0, 'absent', 1.6), R.cue(env, 0, {at: 2}), R.prog(NaN, 0, 1), R.life(NaN, 0, 5)]));
});"""
        r = subprocess.run([node, "--input-type=module", "-e", js, str(ROOT / "templates" / "_shared" / "runtime.js")],
                           capture_output=True, text=True, timeout=60)
        try:
            v = json.loads(r.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            v = None
        check(v == [13, 11.6, 12, 0, 0], "a plain-word cue lands on its word; a NaN time draws nothing (30 Nov crash)" + ("" if v else f" ({r.stderr[-200:]})"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
