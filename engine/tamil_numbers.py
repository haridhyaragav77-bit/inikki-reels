"""Numbers in a Tamil voice line, said as Tamil words (AGENT.md 4.4; Harish, 30 Nov 2026: years and dates were said wrong).

The plan keeps its digits ("1993-ல", "ஜனவரி 29", "2003 ஆகஸ்ட்ல") so the subtitles stay short and exact; only the text that
goes to the voice changes. The words are colloquial, the same register as the scripts ("இருபத்தஞ்சு", "நானூத்தி அறுபது").
Each written word knows how many spoken words it became, so the word timings can be joined back afterwards and the
subtitles and the graphics' word cues still see "1993-ல" as one word.

    prepare(text)              -> (text for the voice, join plan)
    join_words(words, plan)    -> the voice's word timings, one per written word again
No keys, no network: pure text. Tests: tests/test_tamil_numbers.py.
"""
import re

UNIT = ["பூஜ்ஜியம்", "ஒண்ணு", "ரெண்டு", "மூணு", "நாலு", "அஞ்சு", "ஆறு", "ஏழு", "எட்டு", "ஒம்பது"]
TEEN = ["பத்து", "பதினொண்ணு", "பன்னெண்டு", "பதிமூணு", "பதினாலு", "பதினஞ்சு", "பதினாறு", "பதினேழு", "பதினெட்டு", "பத்தொம்பது"]
TENS = {2: ("இருபது", "இருபத்தி"), 3: ("முப்பது", "முப்பத்தி"), 4: ("நாப்பது", "நாப்பத்தி"), 5: ("அம்பது", "அம்பத்தி"),
        6: ("அறுபது", "அறுபத்தி"), 7: ("எழுபது", "எழுபத்தி"), 8: ("எம்பது", "எம்பத்தி"), 9: ("தொண்ணூறு", "தொண்ணூத்தி")}
HUND = {1: ("நூறு", "நூத்தி"), 2: ("இருநூறு", "இருநூத்தி"), 3: ("முன்னூறு", "முன்னூத்தி"), 4: ("நானூறு", "நானூத்தி"),
        5: ("ஐநூறு", "ஐநூத்தி"), 6: ("அறுநூறு", "அறுநூத்தி"), 7: ("எழுநூறு", "எழுநூத்தி"), 8: ("எண்ணூறு", "எண்ணூத்தி"),
        9: ("தொள்ளாயிரம்", "தொள்ளாயிரத்து")}
THOU = {1: ("ஆயிரம்", "ஆயிரத்து"), 2: ("ரெண்டாயிரம்", "ரெண்டாயிரத்து"), 3: ("மூவாயிரம்", "மூவாயிரத்து"),
        4: ("நாலாயிரம்", "நாலாயிரத்து"), 5: ("அஞ்சாயிரம்", "அஞ்சாயிரத்து"), 6: ("ஆறாயிரம்", "ஆறாயிரத்து"),
        7: ("ஏழாயிரம்", "ஏழாயிரத்து"), 8: ("எட்டாயிரம்", "எட்டாயிரத்து"), 9: ("ஒம்பதாயிரம்", "ஒம்பதாயிரத்து"),
        10: ("பத்தாயிரம்", "பத்தாயிரத்து")}
# a Tamil vowel letter at the start of a suffix -> the sign it becomes on the number's last letter ("மூணு" + "இல்" = "மூணில்")
SIGN = {"அ": "", "ஆ": "ா", "இ": "ி", "ஈ": "ீ", "உ": "ு", "ஊ": "ூ", "எ": "ெ", "ஏ": "ே", "ஐ": "ை", "ஒ": "ொ", "ஓ": "ோ", "ஔ": "ௌ"}
U, VIRAMA = "ு", "்"
MONTHS = ("ஜனவரி", "பிப்ரவரி", "மார்ச்", "ஏப்ரல்", "மே", "ஜூன்", "ஜூலை", "ஆகஸ்ட்", "செப்டம்பர்", "அக்டோபர்", "நவம்பர்", "டிசம்பர்",
          "jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
SAID_AS = {"2.0": "டூ பாயிண்ட் ஓ"}                       # numbers that are names: said the way everyone says them
UNITS_AFTER_MONEY = ("கோடி", "லட்சம்", "லட்ச", "ஆயிரம்", "மில்லியன்", "பில்லியன்", "crore", "lakh", "million", "billion")
# what the voice's word list drops from the edges of a word (engine/voice.py words_from): the counts must agree with it
STRIP = ".,!?;:\"'“”‘’()[]…-–—|"
NUM = re.compile(r"(?P<pre>[^\d₹#A-Za-z]*)(?P<hash>#)?(?P<cur>₹)?(?P<num>\d{1,3}(?:,\d{2,3})+|\d+)(?:\.(?P<dec>\d+))?(?P<post>.*)", re.S)


def below_100(n):
    if n < 10:
        return UNIT[n]
    if n < 20:
        return TEEN[n - 10]
    t, u = divmod(n, 10)
    return TENS[t][0] if u == 0 else f"{TENS[t][1]} {UNIT[u]}"


def words(n):
    """A whole number as colloquial Tamil words: 1993 -> 'ஆயிரத்து தொள்ளாயிரத்து தொண்ணூத்தி மூணு'. Up to 99 crore."""
    n = int(n)
    if n == 0:
        return UNIT[0]
    if n >= 10 ** 9:
        raise ValueError("too big to say")
    crore, n = divmod(n, 10 ** 7)
    lakh, n = divmod(n, 10 ** 5)
    thou, n = divmod(n, 1000)
    hund, rest = divmod(n, 100)
    out = []
    if crore:
        more = bool(lakh or thou or hund or rest)
        out.append(("ஒரு" if crore == 1 else words(crore)) + (" கோடியே" if more else " கோடி"))
    if lakh:
        more = bool(thou or hund or rest)
        out.append(("ஒரு" if lakh == 1 else words(lakh)) + (" லட்சத்து" if more else " லட்சம்"))
    if thou:
        more = bool(hund or rest)
        out.append(THOU[thou][1 if more else 0] if thou in THOU else words(thou) + (" ஆயிரத்து" if more else " ஆயிரம்"))
    if hund:
        out.append(HUND[hund][1 if rest else 0])
    if rest:
        out.append(below_100(rest))
    return " ".join(out)


def _decimal(whole, dec):
    if dec == "5":                                        # x.5 is "x-and-a-half": ரெண்டரை, பத்தரை, அரை
        if whole == 0:
            return "அரை"
        w = words(whole)
        return w[:-1] + "ரை" if w.endswith(U) else w + " அரை"
    return words(whole) + " புள்ளி " + " ".join(UNIT[int(d)] for d in dec)


def attach(spoken, suffix):
    """The number's words with a Tamil ending joined the way it is said: மூணு+ல = மூணுல, ரெண்டாயிரம்+ல = ரெண்டாயிரத்துல,
    மூணு+ஆம் = மூணாம், பதினெட்டு+இல் = பதினெட்டில், ரெண்டு+வது = ரெண்டாவது."""
    suffix = suffix.lstrip("-–")
    if not suffix:
        return spoken
    head, _, last = spoken.rpartition(" ")
    head = head + " " if head else ""
    if suffix in ("ம்", "ஆம்") or suffix.startswith(("ஆம்", "ம் ")):       # 2ஆம் / 2ம் -> ரெண்டாம்
        rest = suffix[3:] if suffix.startswith("ஆம்") else suffix[2:]
        if last.endswith(U):
            return head + last[:-1] + "ாம்" + rest
        if last.endswith("ம்"):
            return head + last[:-1] + "ாம்" + rest
        return head + last + "ஆம்" + rest
    if suffix.startswith("வது"):                                          # 2வது -> ரெண்டாவது
        if last.endswith((U, "ம்")):
            return head + last[:-1] + "ாவது" + suffix[3:]
        return head + last + suffix
    if suffix[0] in SIGN:                                                  # an ending that starts with a vowel: 2018இல்
        if last.endswith(U):
            return head + last[:-1] + SIGN[suffix[0]] + suffix[1:]
        if last.endswith("ம்"):
            return head + last[:-2] + "த்த" + SIGN[suffix[0]] + suffix[1:]
        return head + last + suffix
    if "஀" <= suffix[0] <= "௿":                                  # a Tamil ending that starts with a consonant: -ல, -க்கு
        if last.endswith("ம்"):
            return head + last[:-2] + "த்து" + suffix
        return head + last + suffix
    return spoken + suffix                                                 # punctuation and the like stay on the last word


def say_token(tok, nxt="", prev=""):
    """One written word, with any number in it said in Tamil words. A word with Latin letters next to its digits (F1, 4K,
    3D, 2nd) is left as it is: the voice says those itself."""
    m = NUM.fullmatch(tok)
    if not m:
        return tok
    pre, post, num = m["pre"], m["post"], int(m["num"].replace(",", ""))
    if num >= 10 ** 9 or (pre and pre[-1:].isalpha()):
        return tok
    if post[:1].isascii() and post[:1].isalpha() and not re.fullmatch(r"'?s\b.*", post):
        return tok
    lead = pre + ("நம்பர் " if m["hash"] else "")
    name = m["num"] + ("." + m["dec"] if m["dec"] is not None else "")
    if name in SAID_AS and not m["cur"]:
        return lead + attach(SAID_AS[name], post)
    if m["hash"] and num == 1 and m["dec"] is None:
        return lead + attach("ஒன்", post)
    if m["dec"] is not None:
        spoken = _decimal(num, m["dec"])
    else:
        spoken = words(num)
    r = re.fullmatch(r"[-–](\d{1,4})(.*)", post, re.S) if m["dec"] is None else None
    if r and m["cur"] is None:                                             # a range: 1999-2003 -> X முதல் Y வரை
        return lead + spoken + " முதல் " + attach(words(int(r[1])) + " வரை", r[2])
    t = re.fullmatch(r":(\d{2})(.*)", post, re.S) if m["dec"] is None else None
    if t:                                                                  # a time: 9:30 -> ஒம்பது முப்பது
        mm = int(t[1])
        return lead + attach(spoken + (" " + words(mm) if mm else ""), t[2])
    d = re.fullmatch(r"'?s(.*)", post, re.S)
    if d and num % 10 == 0 and num >= 10:                                  # a decade: 90s, 1990s -> தொண்ணூறுகள்
        return lead + attach(spoken + "கள்", d[1])
    if post.startswith("%"):
        return lead + attach(spoken + " சதவீதம்", post[1:])
    if post.startswith("+"):                                               # 100+ -> நூறுக்கு மேல
        return lead + attach(attach(spoken, "க்கு") + " மேல", post[1:])
    if m["cur"]:                                                           # ₹644 கோடி -> ... கோடி ; ₹1 -> ஒரு ரூபாய்
        if nxt.strip(STRIP).lower().startswith(UNITS_AFTER_MONEY):
            return lead + attach(spoken, post)
        spoken = "ஒரு" if num == 1 and m["dec"] is None else spoken
        return lead + attach(spoken + " ரூபாய்", post)
    if num == 1 and not post and m["dec"] is None and "\u0B80" <= nxt[:1] <= "\u0BFF" \
            and not prev.strip(STRIP).lower().startswith(MONTHS):          # "1 படம்" -> ஒரு படம் (but "ஜனவரி 1" stays a date)
        return lead + "ஒரு"
    return lead + attach(spoken, post)


def _has_digit(tok):
    return any(ch.isdigit() for ch in tok)


def _speakable(tok):
    return bool(tok.strip(STRIP))


def prepare(text, shown=None):
    """(text for the voice, join plan). `shown` is the line as the plan writes it (before the pronunciation list), for the
    subtitles; it is used only when it has the same number of words."""
    toks = text.split()
    orig = (shown or text).split()
    if len(orig) != len(toks):
        orig = toks
    out, plan = [], []
    for k, tok in enumerate(toks):
        sp = say_token(tok, toks[k + 1] if k + 1 < len(toks) else "", toks[k - 1] if k else "") if any(c.isdigit() for c in tok) else tok
        out.append(sp)
        plan.append((orig[k], sum(1 for w in sp.split() if _speakable(w))))
    return " ".join(out), plan


def join_words(words, plan):
    """The voice's word timings, joined back to one entry per written word ("1993-ல" spoken as four words is one word
    again). When the voice split the line differently from what was sent, its words are kept as they are."""
    if not plan or len(words) != sum(c for _, c in plan) or not any(c > 1 or _has_digit(o) for o, c in plan):
        return words
    out, k = [], 0
    for orig, c in plan:
        if c == 0:
            continue
        g = words[k:k + c]
        k += c
        if c == 1:                                       # "13" said as one word: its cue word is still "13"
            out.append({**g[0], "w": orig.strip(STRIP) or g[0]["w"]} if _has_digit(orig) else g[0])
            continue
        end = g[-1]["t"] + g[-1]["d"]
        out.append({"w": orig.strip(STRIP) or g[0]["w"], "t": g[0]["t"], "d": round(end - g[0]["t"], 3)})
    return out
