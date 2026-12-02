"""Build-time helper: let a Workshop session look at Harish's own videos in Drive (never part of the daily Engine).

    python -m engine.look --ids <driveFileId,driveFileId> [--lang ta|en|auto] [--model small]

The connector a Workshop session uses can only pass files under 10 MB, and phone videos are hundreds of MB. This runs
on the Engine instead: it downloads each video by its Drive file id, takes small frames every few seconds, writes the
speech out as text (faster-whisper, free, no key), and packs it all into out/look/look.tar.gz.enc, encrypted to the
one-time public key the session passed in (env LOOK_PUBKEY, base64 of a PEM). Only that session holds the private key,
so the throwaway branch it is pushed to shows nothing readable. Nothing is posted and nothing is written to Drive.
"""
import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tarfile

from .settings import OUT

LOOK = OUT / "look"
WORK = OUT / "work" / "look"
MAX_FRAMES = 240


def fetch(d, fid, dest):
    """Streams to disk (a phone video can be ~0.5 GB), unlike Drive.download which holds it in memory."""
    from googleapiclient.http import MediaIoBaseDownload
    meta = d.svc.files().get(fileId=fid, fields="id,name,size,mimeType", supportsAllDrives=True).execute(num_retries=3)
    path = os.path.join(dest, meta["name"])
    os.makedirs(dest, exist_ok=True)
    with open(path, "wb") as f:
        dl = MediaIoBaseDownload(f, d.svc.files().get_media(fileId=fid, supportsAllDrives=True), chunksize=50 << 20)
        done = False
        while not done:
            _, done = dl.next_chunk(num_retries=3)
    return meta, path


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
                       capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    return {"seconds": round(float(j.get("format", {}).get("duration", 0) or 0), 1),
            "width": v.get("width"), "height": v.get("height"), "fps": v.get("avg_frame_rate"),
            "rotation": next((sd.get("rotation") for sd in v.get("side_data_list", []) if "rotation" in sd), None),
            "audio": any(s.get("codec_type") == "audio" for s in j.get("streams", []))}


def frames(path, out_dir, secs, every):
    step = every or max(2.0, round(secs / MAX_FRAMES, 1))
    os.makedirs(out_dir, exist_ok=True)
    # 480 px on the long side keeps a frame small yet readable; the file name is the time in the video
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf",
                    f"fps=1/{step},scale='if(gt(iw,ih),480,-2)':'if(gt(iw,ih),-2,480)'", "-q:v", "6",
                    os.path.join(out_dir, "f%04d.jpg")], check=True)
    for name in sorted(os.listdir(out_dir)):
        n = int(name[1:5])
        t = (n - 1) * step
        os.rename(os.path.join(out_dir, name), os.path.join(out_dir, f"t{int(t // 60):02d}m{t % 60:04.1f}s.jpg"))
    return step


def speech(path, lang, size):
    from faster_whisper import WhisperModel
    m = WhisperModel(size, device="cpu", compute_type="int8")
    segs, info = m.transcribe(path, language=None if lang == "auto" else lang, beam_size=5, vad_filter=True)
    lines = [f"[{int(s.start // 60):02d}:{s.start % 60:04.1f}] {s.text.strip()}" for s in segs if s.text.strip()]
    return f"language: {info.language} ({info.language_probability:.2f})\n" + "\n".join(lines) + "\n"


def lock(src_dir, pub_b64, out_file):
    """Hybrid encryption with openssl: a random key for the data, that key sealed with the session's public key."""
    tmp = WORK / "seal"
    os.makedirs(tmp, exist_ok=True)
    pub, key, tar = tmp / "pub.pem", tmp / "key", tmp / "look.tar.gz"
    pub.write_bytes(base64.b64decode(pub_b64))
    key.write_text(os.urandom(32).hex())
    with tarfile.open(tar, "w:gz") as t:
        t.add(src_dir, arcname="look")
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    subprocess.run(["openssl", "pkeyutl", "-encrypt", "-pubin", "-inkey", str(pub), "-pkeyopt", "rsa_padding_mode:oaep",
                    "-in", str(key), "-out", out_file + ".key"], check=True)
    subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-salt", "-pass", f"file:{key}",
                    "-in", str(tar), "-out", out_file], check=True)
    shutil.rmtree(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--lang", default="auto")
    ap.add_argument("--model", default="small")
    ap.add_argument("--every", type=float, default=0)
    a = ap.parse_args()
    pub = os.environ.get("LOOK_PUBKEY", "")
    if not pub:
        sys.exit("LOOK_PUBKEY is empty: nothing would be readable only by the session, so nothing is made.")
    plain = WORK / "plain"
    shutil.rmtree(plain, ignore_errors=True)
    from .drive import Drive
    d = Drive()
    for i, fid in enumerate(x.strip() for x in a.ids.split(",") if x.strip()):
        meta, path = fetch(d, fid, str(WORK / "src"))
        info = probe(path)
        vdir = plain / f"v{i + 1}"
        info["name"], info["size_mb"] = meta["name"], round(int(meta.get("size", 0) or 0) / 1e6, 1)
        info["frame_every_s"] = frames(path, str(vdir / "frames"), info["seconds"], a.every)
        if info["audio"]:
            try:
                (vdir / "speech.txt").write_text(speech(path, a.lang, a.model), encoding="utf-8")
            except Exception as e:  # fail soft: the frames still go
                info["speech_error"] = str(e)[:300]
        (vdir / "info.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
        os.remove(path)
        print(f"v{i + 1}: {info['seconds']} s, {len(os.listdir(vdir / 'frames'))} frames, audio={info['audio']}")
    lock(str(plain), pub, str(LOOK / "look.tar.gz.enc"))
    shutil.rmtree(plain)
    print("sealed:", sorted(os.listdir(LOOK)))


if __name__ == "__main__":
    main()
