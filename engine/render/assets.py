#!/usr/bin/env python3
"""Make sure every still a plan uses is on disk, so any cloud machine can render any plan. No AI.

A still named <youtube_id>_<frame>.jpg is fetched from YouTube's official frames (cover + 3 frames from inside
the video). Other stills say where they come from in the plan:
  "fetch": {"youtube": "<id>", "frame": "maxresdefault"}   or   "fetch": {"url": "https://..."}
  "prep":  {"crop_px": [x0, y0, x1, y1], "scale": 2, "resize": [w, h], "sharpen": true}
It also finds the faces in every still (engine/faces.py) and writes engine/.work/<reel>/faces.json, which render.mjs hands
to the templates: every crop then keeps the main faces inside the frame.
Usage: python3 engine/render/assets.py plan.json
"""
import sys, os, re, json, subprocess, tempfile
from PIL import Image, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
UA = "iNiKKiReels/1.0 (reel engine)"


CACHE = os.path.join(ROOT, "engine", ".cache") + os.sep
FRAMES = ("maxresdefault", "maxres1", "maxres2", "maxres3", "sddefault", "hqdefault", "hq1", "hq2", "hq3")   # hq1-3: the 3 auto frames older videos still have


def get(url, out):
    """One picture over https only (30 Nov audit: a plan's link could otherwise read a local file or pass curl an option)."""
    if not re.match(r"^https://[A-Za-z0-9.-]+/[^\s]*$", str(url)):
        raise SystemExit(f"not an https picture link: {str(url)[:80]}")
    subprocess.run(["curl", "-s", "-f", "-L", "-m", "60", "--max-filesize", "26214400", "--proto", "=https", "--proto-redir", "=https",
                    "-A", UA, "-o", out, url], check=True)


def main(plan_path):
    plan = json.load(open(plan_path, encoding="utf-8"))
    made = []
    for key, a in plan.get("assets", {}).items():
        dst = os.path.realpath(os.path.join(ROOT, str(a["src"])))
        if not dst.startswith(CACHE):                     # a plan saves pictures only under engine/.cache (30 Nov audit)
            raise SystemExit(f"asset '{key}' must live under engine/.cache/: {a['src']}")
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        f = a.get("fetch")
        if not f:
            m = re.match(r"(.+?)_(maxresdefault|maxres[123]|sddefault|hqdefault)\.jpg$", os.path.basename(dst))
            if not m:
                raise SystemExit(f"asset '{key}' is missing and has no 'fetch' rule: {a['src']}")
            f = {"youtube": m.group(1), "frame": m.group(2)}
        if "youtube" in f and not (re.fullmatch(r"[A-Za-z0-9_-]{11}", str(f["youtube"])) and f.get("frame", "maxresdefault") in FRAMES):
            raise SystemExit(f"asset '{key}': not a YouTube id and frame: {f}")
        tmp = tempfile.mktemp(suffix=".jpg")
        get(f"https://i.ytimg.com/vi/{f['youtube']}/{f.get('frame', 'maxresdefault')}.jpg" if "youtube" in f else f["url"], tmp)
        im = Image.open(tmp).convert("RGB")
        p = a.get("prep", {})
        if "crop_px" in p:
            im = im.crop(tuple(p["crop_px"]))
        if "scale" in p:
            im = im.resize((int(im.width * p["scale"]), int(im.height * p["scale"])), Image.LANCZOS)
        if "resize" in p:
            im = im.resize(tuple(p["resize"]), Image.LANCZOS)
        if p.get("sharpen"):
            im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=85, threshold=2))
        im.save(dst, quality=93); os.remove(tmp); made.append(key)
    found = {}
    try:                       # faces in each still, so every crop keeps them in frame (Harish, 29 Nov); fail soft
        sys.path.insert(0, ROOT)
        from engine import faces
        found = faces.for_plan(plan, ROOT)
    except Exception as e:
        print("faces: not read:", str(e)[:120], file=sys.stderr)
    work = os.path.join(ROOT, "engine", ".work", str(plan.get("id") or plan.get("reel_id")))
    os.makedirs(work, exist_ok=True)
    with open(os.path.join(work, "faces.json"), "w", encoding="utf-8") as f:
        json.dump(found, f)
    print(json.dumps({"ok": True, "fetched": made, "faces": len(found)}))


if __name__ == "__main__":
    main(sys.argv[1])
