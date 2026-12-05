"""Visual guardrails and the fix-it loop (Harish, 29 Nov: priority 4). No AI.

Four guardrails, each with a fix the Engine makes by itself before anything is held:
  1. A cover on every reel: the cover frame is picked from the title screen and checked (not blank, not dark, not blurred,
     faces in view when the title picture has one). The best moment wins; Instagram is told that moment (thumb_offset).
  2. Face-centred crops: every crop keeps the main faces inside (templates/_shared/runtime.js keepFaces, faces from
     engine/faces.py). After the reel is made, each screen whose picture has a clear face is looked at again; a face that
     went missing gets the crop centred on it and the reel is made once more.
  3. ₹ only for money: before the plan check, a ₹ on a date or count is taken off, and a number screen that is not about
     money loses its money unit (shown as a plain number). The plan check stays strict for the Plan run (engine/plancheck.py).
  4. The loop: fix, make again, look again, at most `visual.fix_rounds` times (config/engine.yaml); what still fails is
     held with a plain reason and a spare takes the slot (rule 4). Every fix is written in the reel's notes.

    python -m engine.visual <plan.json>        show the plan fixes (₹), nothing written"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from .settings import ENGINE
from . import plancheck

CFG = ENGINE.get("visual") or {}


# ---------------------------------------------------------------- 3. ₹ only for money (before the plan check)
def fix_plan(plan):
    """Fixes the ₹ by itself where it is plainly wrong. Returns a list of plain-language notes (empty: nothing changed)."""
    notes = []
    tpl = plan.get("template") or plancheck.series_of(plan).get("template") or ""
    lead = plan.get("lead") or {}
    lead_text = " ".join(str(lead.get(k) or "") for k in ("topic", "point", "new_event", "film"))

    def clean(o, n):
        if isinstance(o, str):
            new = plancheck.RUPEE_NOT_MONEY.sub(lambda m: m.group(0).replace("₹", "").lstrip(), o)
            if new != o:
                notes.append(f"Screen {n}: took the ₹ off '{o[:40]}' (a date or a count is not money).")
            return new
        if isinstance(o, dict):
            return {k: (v if k in ("image", "src", "posters", "track", "in", "kind", "fetch") else clean(v, n)) for k, v in o.items()}
        if isinstance(o, list):
            return [clean(v, n) for v in o]
        return o

    screens = plan.get("screens") or []
    for n, s in enumerate(screens, 1):
        screens[n - 1] = s = clean(s, n)
        if tpl != "bulletin" or s.get("kind") not in ("number", "bars", "ladder"):
            continue
        context = " ".join(plancheck._strings(s)) + " " + lead_text
        about_money = bool(plancheck.MONEY_WORDS.search(context))
        units = ([b.get("unit", s.get("unit")) for b in s.get("items") or []] if s.get("kind") == "bars" else [s.get("unit")])
        moneyish = s.get("money") is True or any(plancheck.MONEY_UNIT.match(" CR" if u is None else str(u)) for u in units)
        if moneyish and not about_money:
            s["unit"], s["money"] = "", False
            for b in s.get("items") or []:
                b.pop("unit", None)
            notes.append(f"Screen {n} ({s['kind']}): the numbers are a count, not money, so they show without ₹ and CR.")
        elif any(u is None for u in units) and about_money:
            s["unit"] = s.get("unit") or " CR"                  # what the screen always showed; now said out loud
    return notes


# ---------------------------------------------------------------- frames
def _ffmpeg():
    import shutil
    return shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()


def frame(mp4, t, out):
    subprocess.run([_ffmpeg(), "-y", "-v", "error", "-ss", f"{max(0.0, t):.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    return out


def look(path):
    """Brightness, contrast and sharpness of one frame (0..1 scales), and its faces."""
    import numpy as np
    from PIL import Image, ImageFilter
    im = Image.open(path).convert("L")
    small = im.resize((270, 480))
    a = np.asarray(small, dtype=np.float32) / 255.0
    edges = np.asarray(small.filter(ImageFilter.FIND_EDGES), dtype=np.float32) / 255.0
    from . import faces
    return {"bright": round(float(a.mean()), 3), "contrast": round(float(a.std()), 3), "sharp": round(float(edges.mean()), 4),
            "faces": len(faces.find(str(path)))}


def cover_ok(m):
    """Plain reasons a cover frame is not good enough (empty: good)."""
    why = []
    if m["contrast"] < float(CFG.get("cover_min_contrast", 0.05)):
        why.append("the cover is nearly one flat colour")
    if m["bright"] < float(CFG.get("cover_min_bright", 0.07)):
        why.append("the cover is too dark")
    if m["sharp"] < float(CFG.get("cover_min_sharp", 0.012)):
        why.append("the cover is blurred (caught mid-move)")
    return why


# ---------------------------------------------------------------- 1. a cover on every reel
def pick_cover(mp4, tl, out_jpg, title_has_face=False, prefer=None):
    """The cover moment: late in the title screen, clear of the next transition (as before), unless that frame is blank,
    dark, blurred or lost the face; then the best other moment of the title screen. Returns (cover_t, report).
    prefer: a moment (s) tried first, e.g. while the stars' cards are fully in view (Harish, 2 Dec: big faces on covers)."""
    t0 = tl["screens"][0]
    a, b = float(t0["start"]), float(t0["end"])
    latest = max(a, b - 0.35)
    tries = []
    if prefer is not None and a <= float(prefer) <= latest:
        tries.append((round(float(prefer), 2), None))
    for f in CFG.get("cover_moments", [0.86, 0.72, 0.95, 0.6, 0.5]):
        t = round(max(a, min(a + (b - a) * float(f), latest)), 2)
        if t not in [x[0] for x in tries]:
            tries.append((t, None))
    best = None
    work = os.path.dirname(str(out_jpg))
    for k, (t, _) in enumerate(tries):
        p = os.path.join(work, f"cover_try_{k}.jpg")
        try:
            frame(mp4, t, p)
            m = look(p)
        except Exception as e:
            print("cover: could not look at", t, str(e)[:80], file=sys.stderr)
            continue
        why = cover_ok(m) + (["the title picture's face is not in view"] if title_has_face and not m["faces"] else [])
        score = (0 if why else 10) + m["contrast"] + 20 * m["sharp"] + (0.5 if m["faces"] else 0)
        if best is None or score > best[2] or (not why and k == 0):
            best = (t, p, score, why, m)
        if not why and k == 0:
            break                                                 # the usual moment is good: keep it (same reel, same cover)
    if best is None:
        return None, {"ok": False, "why": ["no cover frame could be read"]}
    os.replace(best[1], out_jpg)
    for k in range(len(tries)):
        p = os.path.join(work, f"cover_try_{k}.jpg")
        if os.path.exists(p):
            os.remove(p)
    return best[0], {"ok": not best[3], "why": best[3], "moment": best[0], "look": best[4], "moved": best[0] != tries[0][0]}


# ---------------------------------------------------------------- 2. faces kept in view
def faces_report(plan, tl, mp4, work, faces_by_asset):
    """Screens whose picture has a clear face that is not found in the made reel. Returns [(screen index, [cx, cy])]."""
    from . import faces
    lost = []
    min_h = float(CFG.get("face_min_height", 0.15))
    for i, s in enumerate(plan.get("screens") or []):
        key = s.get("image")
        fs = faces.main_faces(faces_by_asset.get(key) or []) if isinstance(key, str) else []
        if not fs or fs[0][3] < min_h or i >= len(tl.get("screens") or []):
            continue
        ts = tl["screens"][i]
        t = float(ts["start"]) + (float(ts["end"]) - float(ts["start"])) * 0.6
        p = os.path.join(work, f"faces_check_{i}.jpg")
        try:
            frame(mp4, t, p)
            seen = faces.find(p)
        except Exception:
            continue
        finally:
            if os.path.exists(p):
                os.remove(p)
        if not seen:
            b = faces.box(fs)
            lost.append((i, [round(b[0] + b[2] / 2, 3), round(b[1] + b[3] / 2, 3)]))
    return lost


def fix_faces(plan, lost):
    """Centre each screen's crop on its lost face. Returns notes for the screens actually changed."""
    notes = []
    for i, (cx, cy) in lost:
        s = plan["screens"][i]
        if abs(float(s.get("fx", 0.5)) - cx) < 0.05 and abs(float(s.get("fy", 0.5)) - cy) < 0.05:
            continue                                              # already centred there: nothing a new make would change
        s["fx"], s["fy"] = cx, cy
        notes.append(f"Screen {i + 1}: the face was out of the frame; the picture is now centred on it.")
    return notes


def fix_overlaps(plan, work):
    """5 Dec: three updates were held because the title's emojis sat on the film's name. When every pair of lines that
    sit on each other (overlaps.json) involves a lone emoji, the emojis are only decoration: take the title's burst away
    and make the reel again, so a decoration never holds a reel. Real words on words still hold it."""
    try:
        pairs = json.loads((Path(work) / "overlaps.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    if not pairs:
        return []
    deco = lambda t: not re.search(r"[A-Za-z0-9\u0B80-\u0BFF]", t)
    if not all(any(deco(x.strip()) for x in str(p.get("lines", "")).split(" | ")) for p in pairs):
        return []
    notes = []
    for i, s in enumerate(plan.get("screens") or []):
        if isinstance(s, dict) and s.get("burst"):
            s.pop("burst")
            notes.append(f"Screen {i + 1}: the emojis sat on the words; the reel is made without them.")
    return notes


def rounds():
    return int(CFG.get("fix_rounds", 1))


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        plan = json.load(f)
    notes = fix_plan(plan)
    print("\n".join(notes) or "Nothing to fix.")


if __name__ == "__main__":
    main()
