#!/usr/bin/env python3
"""Inspect a finished reel (AGENT.md stage 8). No AI.
Usage: python3 engine/render/check_reel.py reel.mp4 timeline.json plan.json
Checks: sound in the first half-second, no unplanned silence over 1 s, no frozen picture over 1 s,
no black frames, length within the series range, loudness. Prints a JSON report; "pass" is true or false."""
import sys, json, re, subprocess, os
import numpy as np

mp4, tl_path, plan_path = sys.argv[1:4]
tl = json.load(open(tl_path, encoding="utf-8"))
plan = json.load(open(plan_path, encoding="utf-8"))
checks = {}


def ff(filters, audio=False):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", mp4] + (["-af", filters, "-vn"] if audio else ["-vf", filters, "-an"]) + ["-f", "null", "-"]
    return subprocess.run(cmd, capture_output=True, text=True).stderr


# sound from the first half-second
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-t", "0.5", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32)
first_db = float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)) if len(x) else -120
checks["sound_in_first_half_second"] = {"ok": first_db > -35, "db": round(first_db, 1)}

# silences over 1 s
sil = re.findall(r"silence_start: ([\d.]+)", ff("silencedetect=noise=-45dB:d=1", audio=True))
checks["no_silence_over_1s"] = {"ok": len(sil) == 0, "at": [round(float(s), 2) for s in sil]}

# frozen picture over 1 s
frz = re.findall(r"freeze_start: ([\d.]+)", ff("freezedetect=n=0.0015:d=1"))
checks["no_frozen_picture_over_1s"] = {"ok": len(frz) == 0, "at": [round(float(s), 2) for s in frz]}

# black frames
blk = re.findall(r"black_start:([\d.]+)", ff("blackdetect=d=0.3:pix_th=0.06"))
checks["no_black_frames"] = {"ok": len(blk) == 0, "at": [round(float(s), 2) for s in blk]}

# length within series range (content can stretch a breakdown to 75 s with a reason)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip() or 0)
lo, hi = plan.get("length_s", [10, 75])
checks["length"] = {"ok": lo - 1 <= dur <= hi + 1, "seconds": round(dur, 1), "range": [lo, hi]}

# loudness (Instagram plays around -14 LUFS)
m = re.findall(r"I:\s+(-?[\d.]+) LUFS", ff("ebur128", audio=True))
lufs = float(m[-1]) if m else -99
checks["loudness"] = {"ok": -20 <= lufs <= -9, "lufs": lufs}

# THE OPENING (Reel Lab, 2 Dec): what a stranger sees in the first 3 s, measured, never a pass/fail. Brightness of the
# frame (0-255), how much of the frame the biggest face fills, and a strip of the frames for the review branch.
try:
    from PIL import Image
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    try:
        from engine import faces as _faces
    except Exception:
        _faces = None
    times, frames, rows = [0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5, 6.0], [], []
    for t in times:
        if t >= dur:
            break
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", mp4, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not png:
            continue
        import io
        im = Image.open(io.BytesIO(png)).convert("RGB")
        a = np.asarray(im.resize((270, 480))).astype(np.float32)
        luma = float((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean())
        dark = float(((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) < 40).mean())
        face = 0.0
        if _faces is not None:
            try:
                import cv2
                f = _faces.find(cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR))
                face = max((b[2] * b[3] for b in f), default=0.0)
            except Exception:
                face = 0.0
        rows.append({"t": t, "brightness": round(luma, 1), "dark_share": round(dark, 2), "face_share": round(face, 3)})
        frames.append(im.resize((216, 384)))
    if frames:
        strip = Image.new("RGB", (216 * len(frames), 384))
        for k, im in enumerate(frames):
            strip.paste(im, (216 * k, 0))
        strip.save(os.path.join(os.path.dirname(os.path.abspath(tl_path)), "opening.jpg"), quality=84)
    first = [r for r in rows if r["t"] <= 1.0]
    checks["opening"] = {"ok": True, "note": "measured, not judged", "frames": rows,
                         "first_second_brightness": round(sum(r["brightness"] for r in first) / max(1, len(first)), 1),
                         "first_second_face": round(max((r["face_share"] for r in first), default=0.0), 3)}
except Exception as e:
    checks["opening"] = {"ok": True, "note": "not measured: " + str(e)[:120]}

ok = all(c["ok"] for c in checks.values())
print(json.dumps({"pass": ok, "checks": checks}, ensure_ascii=False))
