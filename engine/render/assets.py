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
import sys, os, re, json, shutil, subprocess, tempfile
from PIL import Image, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
UA = "iNiKKiReels/1.0 (reel engine)"


CACHE = os.path.join(ROOT, "engine", ".cache") + os.sep
FRAMES = ("maxresdefault", "maxres1", "maxres2", "maxres3", "sddefault", "hqdefault")


def get(url, out):
    """One picture over https only (30 Nov audit: a plan's link could otherwise read a local file or pass curl an option)."""
    if not re.match(r"^https://[A-Za-z0-9.-]+/[^\s]*$", str(url)):
        raise SystemExit(f"not an https picture link: {str(url)[:80]}")
    subprocess.run(["curl", "-s", "-f", "-L", "-m", "60", "--max-filesize", "26214400", "--proto", "=https", "--proto-redir", "=https",
                    "-A", UA, "-o", out, url], check=True)


def press_author(artist, names):
    """The press name in a photo's credit, if any (whole words, any case), else ''."""
    a = " " + re.sub(r"[^a-z0-9]+", " ", str(artist).lower()) + " "
    return next((n for n in names if " " + re.sub(r"[^a-z0-9]+", " ", str(n).lower()).strip() + " " in a), "")


def commons(key, title, dst):
    """A Wikimedia Commons photo (face test, AGENT.md 5.10 #14): read its licence first; only a free licence
    (config stay_green.free_photos.free_licenses) is fetched, else the reel is held. The licence and author are kept
    next to the picture ("<file>.credit.json") and printed for the plan's caption credit."""
    import urllib.parse, yaml
    if str(title).startswith("person:"):          # the actor's own Wikipedia page picture (planning runs cannot reach Commons)
        api = ("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages&piprop=name&redirects=1&titles="
               + urllib.parse.quote(str(title)[7:].strip()))
        tmp = tempfile.mktemp(suffix=".json")
        get(api, tmp)
        pages = (json.load(open(tmp, encoding="utf-8")).get("query") or {}).get("pages") or {}
        os.remove(tmp)
        name = next(iter(pages.values()), {}).get("pageimage")
        if not name:
            raise SystemExit(f"asset '{key}': {title} has no picture on Wikipedia")
        title = "File:" + name
    if not re.fullmatch(r"File:[^/\\]{1,200}\.(jpe?g|png|webp)", str(title), re.I):
        raise SystemExit(f"asset '{key}': not a Commons file name: {str(title)[:80]}")
    cfg = yaml.safe_load(open(os.path.join(ROOT, "config", "engine.yaml"), encoding="utf-8")) or {}
    free = [str(x).lower() for x in (((cfg.get("stay_green") or {}).get("free_photos") or {}).get("free_licenses") or [])]
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata"
           "&iiurlwidth=1280&titles=" + urllib.parse.quote(title))
    tmp = tempfile.mktemp(suffix=".json")
    get(api, tmp)
    pages = (json.load(open(tmp, encoding="utf-8")).get("query") or {}).get("pages") or {}
    os.remove(tmp)
    info = next(iter(pages.values()), {}).get("imageinfo") or [{}]
    info = info[0]
    meta = info.get("extmetadata") or {}
    lic = str((meta.get("LicenseShortName") or {}).get("value") or "").strip()
    artist = re.sub(r"<[^>]+>", "", str((meta.get("Artist") or {}).get("value") or "")).strip()
    press = press_author(artist, ((cfg.get("stay_green") or {}).get("free_photos") or {}).get("press_authors") or [])
    if press:
        raise SystemExit(f"asset '{key}': {title} is credited to '{artist}' ({press}): a press photo, not a free one; the face test holds this reel")
    if not lic or not any(lic.lower().startswith(x) for x in free):
        raise SystemExit(f"asset '{key}': {title} has licence '{lic or 'unknown'}', not a free one; the face test holds this reel")
    url = info.get("thumburl") or info.get("url")
    out = tempfile.mktemp(suffix=".jpg")
    get(url, out)
    Image.open(out).convert("RGB").save(dst, quality=93)
    os.remove(out)
    credit = f"Photo: {artist or 'unknown author'}, {lic}, Wikimedia Commons"
    json.dump({"file": title, "license": lic, "artist": artist, "credit": credit}, open(dst + ".credit.json", "w", encoding="utf-8"))
    print(f"commons: {title} · {credit}", flush=True)


def main(plan_path):
    plan = json.load(open(plan_path, encoding="utf-8"))
    made, later, dropped = [], [], []
    for key, a in plan.get("assets", {}).items():
        dst = os.path.realpath(os.path.join(ROOT, str(a["src"])))
        if not dst.startswith(CACHE):                     # a plan saves pictures only under engine/.cache (30 Nov audit)
            raise SystemExit(f"asset '{key}' must live under engine/.cache/: {a['src']}")
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        f = a.get("fetch")
        if f and "commons" in f:                 # Harish, 4 Dec (AGENT.md 5.10 #15): a free photo, licence checked here
            try:
                commons(key, f["commons"], dst)
            except (SystemExit, Exception) as e:
                if not a.get("fallback"):
                    raise
                print(f"asset '{key}': no free photo ({str(e)[:160]}); using '{a['fallback']}' instead", flush=True)
                later.append((dst, a["fallback"]))
                if a["fallback"] == "none":
                    dropped.append(key)
                continue
            made.append(key)
            continue
        if f and "wiki_poster" in f:            # the poster test only (AGENT.md 5.10 #16): the film's own Wikipedia page picture
            import urllib.parse
            def wiki(q):                        # the infobox picture (pageprops.page_image; pageimages gives only free ones)
                tmp = tempfile.mktemp(suffix=".json")
                get("https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&" + q, tmp)
                pages = (json.load(open(tmp, encoding="utf-8")).get("query") or {}).get("pages") or {}
                os.remove(tmp)
                return next(iter(pages.values()), {})
            name = (wiki("prop=pageprops&ppprop=page_image&titles=" + urllib.parse.quote(str(f["wiki_poster"]).strip()))
                    .get("pageprops") or {}).get("page_image")
            url = ((wiki("prop=imageinfo&iiprop=url&titles=" + urllib.parse.quote("File:" + name)).get("imageinfo") or [{}])[0]
                   .get("url")) if name else None
            if not url or not url.startswith("https://upload.wikimedia.org/"):
                raise SystemExit(f"asset '{key}': {f['wiki_poster']} has no poster on Wikipedia")
            f = {"url": url}
            print(f"poster: {key} from {url}", flush=True)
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
    assets = plan.get("assets", {})
    for dst, other in later:   # no free photo: the planned scene frame takes its place, and no photo credit is printed
        if other == "none":        # an update: the badge shows the film's name alone (render.mjs reads dropped.json)
            json.dump({"credit": "", "fallback": "none"}, open(dst + ".credit.json", "w", encoding="utf-8"))
            continue
        src = os.path.realpath(os.path.join(ROOT, str((assets.get(other) or {}).get("src") or "")))
        if other not in assets or not os.path.exists(src):
            raise SystemExit(f"no free photo and no fallback picture '{other}'")
        shutil.copyfile(src, dst)
        json.dump({"credit": "", "fallback": other}, open(dst + ".credit.json", "w", encoding="utf-8"))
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
    with open(os.path.join(work, "dropped.json"), "w", encoding="utf-8") as f:
        json.dump(dropped, f)
    print(json.dumps({"ok": True, "fetched": made, "faces": len(found)}))


if __name__ == "__main__":
    main(sys.argv[1])
