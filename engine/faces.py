"""Faces in a picture (Harish, 29 Nov: face-centred crops). No AI service: OpenCV's small open face finder (YuNet, about
230 KB), run on the GitHub computer. Same picture, same answer (rule 2).

The model is fetched once into ~/.cache/inikki/models and checked against its fingerprint; if it cannot be had, every
call returns no faces and the reel is drawn as before (fail soft, rule 4).

    python -m engine.faces <picture> [...]      print the faces found (x, y, w, h as parts of the picture, and the score)"""
import hashlib
import json
import os
import pathlib
import sys
import urllib.request

MODEL_URL = "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx"
MODEL_SHA = "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"
CACHE = pathlib.Path(os.path.expanduser("~/.cache/inikki"))
MIN_SCORE = 0.7
_det = {}


def _model():
    p = CACHE / "models" / "yunet_2023mar.onnx"
    if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == MODEL_SHA:
        return p
    p.parent.mkdir(parents=True, exist_ok=True)
    data = urllib.request.urlopen(urllib.request.Request(MODEL_URL, headers={"User-Agent": "iNiKKi-reels"}), timeout=60).read()
    if hashlib.sha256(data).hexdigest() != MODEL_SHA:
        raise RuntimeError("face model fingerprint does not match; not used")
    p.write_bytes(data)
    return p


def detector():
    if "d" not in _det:
        try:
            import cv2
            _det["d"] = cv2.FaceDetectorYN.create(str(_model()), "", (320, 320), MIN_SCORE, 0.3, 5000)
        except Exception as e:                 # no OpenCV or no model: pictures are drawn as before
            print("faces: finder not available:", str(e)[:120], file=sys.stderr)
            _det["d"] = None
    return _det["d"]


def find(img_or_path, crop=None):
    """Faces as [x, y, w, h, score], each a part (0..1) of the picture, or of crop [x, y, w, h] (0..1) when given."""
    d = detector()
    if d is None:
        return []
    import cv2
    im = cv2.imread(str(img_or_path)) if isinstance(img_or_path, (str, pathlib.Path)) else img_or_path
    if im is None:
        return []
    H, W = im.shape[:2]
    if crop:
        cx, cy, cw, ch = crop
        im = im[int(H * cy):int(H * (cy + ch)), int(W * cx):int(W * (cx + cw))]
        H, W = im.shape[:2]
    if H < 40 or W < 40:
        return []
    s = min(1.0, 1280 / max(H, W))                 # big posters are read at 1280 px: the same faces, faster
    if s < 1:
        im = cv2.resize(im, (int(W * s), int(H * s)), interpolation=cv2.INTER_AREA)
    h, w = im.shape[:2]
    d.setInputSize((w, h))
    _, f = d.detect(im)
    out = []
    for r in (f if f is not None else []):
        x, y, bw, bh, sc = float(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[14])
        x0, y0, x1, y1 = max(0.0, x), max(0.0, y), min(float(w), x + bw), min(float(h), y + bh)
        if sc >= MIN_SCORE and x1 > x0 and y1 > y0:
            out.append([round(x0 / w, 4), round(y0 / h, 4), round((x1 - x0) / w, 4), round((y1 - y0) / h, 4), round(sc, 3)])
    return sorted(out, key=lambda b: -(b[2] * b[3] * b[4] ** 2))      # big and sure first: a large doubtful box never outranks a real face


def main_faces(faces, share=0.3, most=3):
    """The faces that matter: the biggest, and any at least `share` of its size (a crowd behind the lead is left out)."""
    faces = [f for f in faces or [] if len(f) < 5 or f[4] >= MIN_SCORE]       # a doubtful box is never a face
    if not faces:
        return []
    faces = sorted(faces, key=lambda b: -(b[2] * b[3] * (b[4] if len(b) > 4 else 1) ** 2))
    top = faces[0][2] * faces[0][3]
    return [f for f in faces if f[2] * f[3] >= share * top][:most]


def box(faces):
    """One box around the main faces: [x, y, w, h] (0..1), or None."""
    m = main_faces(faces)
    if not m:
        return None
    x0, y0 = min(f[0] for f in m), min(f[1] for f in m)
    x1, y1 = max(f[0] + f[2] for f in m), max(f[1] + f[3] for f in m)
    return [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]


def for_plan(plan, root):
    """{asset key: main faces} for every still a plan uses (the asset's own crop applied). Kept in a small cache by file."""
    cache_p = CACHE / "faces.json"
    try:
        cache = json.loads(cache_p.read_text(encoding="utf-8"))
    except Exception:
        cache = {}
    out, changed = {}, False
    for k, a in (plan.get("assets") or {}).items():
        p = pathlib.Path(root) / str(a.get("src") or "")
        if not p.is_file() or p.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        st = p.stat()
        key = f"{p}|{st.st_size}|{int(st.st_mtime)}|{a.get('crop')}"
        if key not in cache:
            cache[key] = main_faces(find(p, a.get("crop")))
            changed = True
        if cache[key]:
            out[k] = cache[key]
    if changed:
        try:
            cache_p.parent.mkdir(parents=True, exist_ok=True)
            cache_p.write_text(json.dumps(dict(list(cache.items())[-3000:])), encoding="utf-8")
        except Exception:
            pass
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        f = find(a)
        print(a, "faces:", f, "main box:", box(f))
