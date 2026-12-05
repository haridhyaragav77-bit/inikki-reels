#!/usr/bin/env python3
"""Audio and timeline for one reel plan. No AI: text-to-speech, mixing and timing only.

Usage: python3 engine/render/audio.py <plan.json> <workdir>
Writes <workdir>/audio.wav and <workdir>/timeline.json.

- Voice: ElevenLabs first (engine/voice.py: one take per line, kept and reused), Microsoft (edge-tts) as the backup;
  both give word timings, so graphics can land on the word (AGENT.md 4.4).
- Music: 1-3 sections from the music library that follow the story; starts on frame 1, never silent;
  crossfades at story turns; ducks under the voice (AGENT.md 5.4).
- Sound effects: small synthesized whooshes, hits, ticks and stamps for transitions and big moments.
"""
import sys, os, json, asyncio, hashlib, subprocess
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SR = 48000
MUSIC_DIR = os.path.join(ROOT, "engine", ".cache", "music")
VOICE_CACHE = os.path.join(ROOT, "engine", ".cache", "voice")
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or None


def rp(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p)


def faster(path, tempo):
    """The same clip a little faster (pitch kept), for a reel that would run past its series' longest length."""
    out = f"{os.path.splitext(path)[0]}_x{int(round(tempo * 1000))}.mp3"
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-af", f"atempo={tempo:.3f}", out], check=True)
    return out


def decode(path, ch=2, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, start):.3f}", "-i", path]
    if dur:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, ch).copy()


def drop_spans(text, phrases):
    """The word ranges [a, b) of text.split() that each phrase covers, word for word. A phrase not in the line raises."""
    W, out = text.split(), []
    for ph in phrases:
        P = str(ph).split()
        hit = next((a for a in range(len(W) - len(P) + 1) if P and W[a:a + len(P)] == P), None)
        if hit is None:
            raise ValueError(f"voice_drop: '{ph}' is not in the line '{text}'")
        out.append((hit, hit + len(P)))
    return sorted(out)


def drop_words(mp3, words, text, phrases, out_path):
    """Harish, 3 Dec: no asks, and no new voice credits. The line stays recorded as written (so the kept take is reused);
    the phrases in the screen's "voice_drop" are cut out of the sound at the middle of the pauses around them, and out
    of the word timings, so the subtitles skip them too. Returns (clip, words)."""
    if len(words) != len(text.split()):
        raise ValueError(f"voice_drop: {len(words)} timed words for {len(text.split())} written words")
    v = decode(mp3, ch=1)[:, 0]
    n = len(v)
    end = lambda w: w["t"] + w["d"]
    cuts = []
    for a, b in drop_spans(text, phrases):
        t0 = (end(words[a - 1]) + words[a]["t"]) / 2 if a > 0 else 0.0
        t1 = (end(words[b - 1]) + words[b]["t"]) / 2 if b < len(words) else n / SR
        cuts.append((t0, t1, a, b))
    keep_s, pos = [], 0
    fade = int(0.012 * SR)
    for t0, t1, _, _ in cuts:
        seg = v[pos:int(t0 * SR)].copy()
        if len(seg) > 2 * fade:
            seg[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        keep_s.append(seg)
        pos = int(t1 * SR)
    last = v[pos:].copy()
    if len(last) > 2 * fade and cuts and cuts[-1][1] * SR < n:
        last[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    keep_s.append(last)
    audio = np.concatenate(keep_s).astype(np.float32)
    gone = set(k for _, _, a, b in cuts for k in range(a, b))
    kept = []
    for k, w in enumerate(words):
        if k in gone:
            continue
        shift = sum(t1 - t0 for t0, t1, _, _ in cuts if t1 <= w["t"] + 1e-6)
        kept.append({**w, "t": round(w["t"] - shift, 3)})
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out_path],
                   input=audio.tobytes(), check=True)
    return out_path, kept


def kept_text(text, phrases):
    """The line as it is heard after voice_drop (for the subtitles' Tamil and Tanglish words)."""
    W = text.split()
    gone = set(k for a, b in drop_spans(text, phrases) for k in range(a, b))
    return " ".join(w for k, w in enumerate(W) if k not in gone)


def rms(x):
    return float(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-12)


def db(x):
    return 20 * np.log10(x + 1e-12)


def lufs(x):
    """Integrated loudness (EBU R128) of a stereo float buffer, measured by ffmpeg."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    import re
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr.decode(errors="ignore"))
    return float(m[-1]) if m else -99.0


# ---------------------------------------------------------------- voice
def tts_module():
    ca = os.environ.get("SSL_CERT_FILE")
    if ca and os.path.exists(ca) and "edge_tts" not in sys.modules:
        import certifi
        certifi.where = lambda: ca
    import edge_tts
    return edge_tts


async def speak(text, voice, rate, pitch):
    """Returns (mp3_path, words). Cached by content."""
    os.makedirs(VOICE_CACHE, exist_ok=True)
    key = hashlib.sha1(f"{voice}|{rate}|{pitch}|{text}".encode()).hexdigest()[:16]
    mp3 = os.path.join(VOICE_CACHE, key + ".mp3")
    meta = mp3 + ".json"
    if os.path.exists(mp3) and os.path.exists(meta):
        return mp3, json.load(open(meta, encoding="utf-8"))
    edge_tts = tts_module()
    words = []
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, proxy=PROXY, boundary="WordBoundary")
            with open(mp3, "wb") as f:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        words.append({"w": chunk["text"], "t": chunk["offset"] / 1e7, "d": chunk["duration"] / 1e7})
            break
        except Exception as e:  # network hiccup: retry
            words = []
            if attempt == 2:
                raise
            await asyncio.sleep(2 + attempt * 3)
    json.dump(words, open(meta, "w", encoding="utf-8"), ensure_ascii=False)
    return mp3, words


# ---------------------------------------------------------------- sound effects (synthesized, royalty-free)
def onepole_lp(x, a):
    """One-pole low-pass with per-sample coefficient array a (0..1)."""
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def sfx(kind, seed=1):
    r = np.random.default_rng(seed)
    if kind == "whoosh":
        d = 0.5; n = int(SR * d); t = np.arange(n) / SR
        noise = r.standard_normal(n)
        sweep = 0.02 + 0.35 * np.sin(np.pi * t / d) ** 2
        y = onepole_lp(noise, sweep) - onepole_lp(noise, sweep * 0.08)
        y *= np.sin(np.pi * t / d) ** 3 * 1.6
    elif kind == "impact":
        d = 1.1; n = int(SR * d); t = np.arange(n) / SR
        f = 40 + 70 * np.exp(-t * 9)
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
        burst = onepole_lp(r.standard_normal(n), np.full(n, 0.25)) * np.exp(-t * 35)
        y = sub * 0.9 + burst * 0.8
    elif kind == "stamp":
        d = 0.45; n = int(SR * d); t = np.arange(n) / SR
        f = 55 + 110 * np.exp(-t * 25)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14) + r.standard_normal(n) * np.exp(-t * 70) * 0.6
    elif kind == "tick":
        d = 0.06; n = int(SR * d); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 160) * 0.7 + r.standard_normal(n) * np.exp(-t * 600) * 0.3
    elif kind == "pop":
        d = 0.12; n = int(SR * d); t = np.arange(n) / SR
        f = 500 + 500 * (t / d)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40) * 0.6
    elif kind == "glitch":
        d = 0.28; n = int(SR * d); t = np.arange(n) / SR
        gate = (np.floor(t / 0.018) % 2 == 0).astype(float) * (r.random(int(d / 0.018) + 2)[(t / 0.018).astype(int)] > 0.3)
        sq = np.sign(np.sin(2 * np.pi * (220 + 900 * r.random()) * t))
        crushed = np.round(r.standard_normal(n) * 3) / 3
        y = (sq * 0.35 + crushed * 0.35) * gate * np.exp(-t * 4)
    elif kind == "riser":
        d = 0.9; n = int(SR * d); t = np.arange(n) / SR
        f = 180 * (1 + 5 * (t / d) ** 2)
        y = (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + onepole_lp(r.standard_normal(n), 0.05 + 0.4 * (t / d)) * 0.7) * (t / d) ** 2
    else:
        return np.zeros((1, 2), dtype=np.float32)
    y = y / (np.max(np.abs(y)) + 1e-9)
    return np.stack([y, y], axis=1).astype(np.float32)


SFX_GAIN = {"whoosh": 0.22, "impact": 0.42, "stamp": 0.45, "tick": 0.16, "pop": 0.16, "glitch": 0.22, "riser": 0.2}
AUTO_SFX = {"whip": ("whoosh", -0.18), "zoom": ("whoosh", -0.2), "flash": ("impact", -0.02), "glitch": ("glitch", -0.1),
            "wipe": ("whoosh", -0.2), "push": ("whoosh", -0.2)}


# ---------------------------------------------------------------- music
def music_profile(track):
    j = os.path.join(MUSIC_DIR, track + ".json")
    if not os.path.exists(j):
        sys.path.insert(0, os.path.join(ROOT, "engine", "tools"))
        from music_profile import profile
        json.dump(profile(os.path.join(MUSIC_DIR, track + ".mp3")), open(j, "w"))
    return json.load(open(j))


def track_ok(key):
    """True when the track is here and ffmpeg can read it. A broken copy is removed, so the next run fetches it again."""
    p = os.path.join(MUSIC_DIR, key + ".mp3")
    if not os.path.exists(p):
        return False
    try:
        if len(decode(p, 2, 0.0, 0.5)):
            return True
    except subprocess.CalledProcessError:
        pass
    print(f"music: '{key}' is broken in the cache; removed, Drive's copy is fetched next time", file=sys.stderr)
    for ext in (".mp3", ".json"):
        try:
            os.remove(os.path.join(MUSIC_DIR, key + ext))
        except OSError:
            pass
    return False


def licence_ok(key):
    """Licensed music only (Harish, 1 Dec; engine/own_music.py): a track not marked free to use is never mixed in."""
    try:
        sys.path.insert(0, ROOT)
        from engine.own_music import allowed
        return allowed(key)
    except Exception as e:                      # cannot tell: play safe, no music
        print("music: licence check failed:", str(e)[:120], file=sys.stderr)
        return False


def stand_in_track(key, rid):
    """Another library track for a section whose track is missing or broken (30 Nov audit: one missing track held whole
    breakdowns). Same mood first (engine/music_index.json), then any track here; chosen by the reel id, so the same
    reel always gets the same one (CLAUDE.md rule 2). None when no track is here at all."""
    try:
        idx = json.load(open(os.path.join(ROOT, "engine", "music_index.json"), encoding="utf-8"))["tracks"]
    except (OSError, ValueError, KeyError):
        idx = {}
    mood = set(str((idx.get(key) or {}).get("mood", "")).replace(",", " ").lower().split())
    here = sorted(f[:-4] for f in os.listdir(MUSIC_DIR) if f.endswith(".mp3") and f[:-4] != key) if os.path.isdir(MUSIC_DIR) else []
    here = [k for k in here if "_x" not in k and licence_ok(k)]
    same = [k for k in here if mood & set(str((idx.get(k) or {}).get("mood", "")).replace(",", " ").lower().split())]
    for pool in (same, here):
        pool = sorted(pool, key=lambda k: hashlib.sha1(f"{rid}|{key}|{k}".encode()).hexdigest())
        for k in pool:
            if track_ok(k):
                return k
    return None


def match_word(words, key):
    k = key.strip().lower()
    for w in words:
        if k in w["w"].lower() or w["w"].lower() in k and len(w["w"]) > 2:
            return w
    return None


def main(plan_path, work):
    plan = json.load(open(plan_path, encoding="utf-8"))
    os.makedirs(work, exist_ok=True)
    vcfg = plan.get("voice", {})
    voice_on = bool(vcfg.get("on"))
    screens = plan["screens"]

    # 1. voice lines: the main voice (ElevenLabs) for the whole reel, else the backup (Microsoft) for the whole reel
    voice_clips, provider, voice_note = {}, None, None
    spoken = [(i, s["voice"]) for i, s in enumerate(screens) if s.get("voice")] if voice_on else []
    if spoken:
        V = drive = why = None
        sys.path.insert(0, ROOT)
        try:                                                       # names said the way the pronunciation list says (niche knowledge)
            import yaml
            from engine.settings import niche_dir
            says = yaml.safe_load((niche_dir() / "knowledge" / "pronunciations.yaml").read_text(encoding="utf-8")) or {}
        except Exception:
            says = {}

        def said(t):
            for k in sorted(says, key=len, reverse=True):
                t = t.replace(str(k), str(says[k]))
            return t
        # Years, dates and amounts said as Tamil words, for both voices (30 Nov 2026; engine/tamil_numbers.py). The plan keeps
        # its digits; the word timings are joined back to one per written word, so subtitles and word cues still match.
        try:
            from engine import tamil_numbers as TN
            prepared = [TN.prepare(said(text), text) for _, text in spoken]
        except Exception as e:                                     # fail soft: the line is said as written
            TN, prepared = None, [(said(text), None) for _, text in spoken]
            print("voice: numbers left as written:", str(e)[:120], file=sys.stderr)
        joined = (lambda words, p: TN.join_words(words, p)) if TN else (lambda words, p: words)
        try:
            from engine import voice as V
            drive = V.job_drive()
            cfg = {k: vcfg[k] for k in ("provider", "voice", "elevenlabs_voice", "speed", "settings") if vcfg.get(k)}
            series_cfg = V.series_voice(drive, plan.get("series"))    # the series' Voice block, with Control Room changes
            for k in ("provider", "elevenlabs_voice", "speed"):
                if series_cfg.get(k):
                    cfg.setdefault(k, series_cfg[k])
            cfg["lines"] = [{"text": text} for text, _ in prepared]
            r, why = V.main_voice(cfg, os.path.join(VOICE_CACHE, "elevenlabs"), drive, plan.get("reel_id") or plan.get("id"))
            if r:
                provider = "elevenlabs"
                for (i, _), c, (_, jp) in zip(spoken, r["clips"], prepared):
                    voice_clips[i] = (c["file"], joined(c["words"], jp))
        except Exception as e:                       # fail soft: the backup voice speaks
            why = str(e)[:160]
            print("voice: main voice skipped:", why, file=sys.stderr)
        if not voice_clips:
            async def all_lines():
                for (i, _), (text, jp) in zip(spoken, prepared):
                    mp3, words = await speak(text, vcfg.get("voice", "ta-IN-ValluvarNeural") if str(vcfg.get("voice", "ta-")).startswith(("ta-", "en-", "hi-")) else "ta-IN-ValluvarNeural",
                                             screens[i].get("rate", vcfg.get("rate", "+25%")), vcfg.get("pitch", "-2Hz"))
                    voice_clips[i] = (mp3, joined(words, jp))
            asyncio.run(all_lines())
            provider = "microsoft"
            if V is not None:
                voice_note = V.backup_note(drive, plan.get("reel_id") or plan.get("id"), why)
        # Harish, 3 Dec: an ask said in an older take is cut out (voice_drop), never re-recorded (no credits). A cut that
        # cannot be made holds the reel: an ask never goes out.
        for i, s in enumerate(screens):
            if i in voice_clips and s.get("voice_drop"):
                mp3, words = voice_clips[i]
                voice_clips[i] = drop_words(mp3, words, s["voice"], [d["ta"] for d in s["voice_drop"]],
                                            os.path.join(work, f"voice_{i}_cut.wav"))
        # A reel that would run past its series' longest length is spoken a little faster (never above 1.15x), not held.
        longest = (plan.get("length_s") or [0, 0])[-1]
        said = sum(len(decode(mp3, ch=1)) / SR for mp3, _ in voice_clips.values())
        planned = sum((s.get("lead", 0.45 if i == 0 else 0.12) + s.get("tail", 0.3)) if i in voice_clips else float(s.get("dur", 3.0)) for i, s in enumerate(screens)) + said
        if longest and said and planned > float(longest) - 0.3:
            tempo = min(1.15, said / max(1.0, said - (planned - float(longest) + 0.5)))
            if tempo > 1.01:
                voice_clips = {i: (faster(mp3, tempo), [{"w": w["w"], "t": w["t"] / tempo, "d": w["d"] / tempo} for w in words]) for i, (mp3, words) in voice_clips.items()}
                print(f"voice: spoken {tempo:.2f}x faster to fit {longest} s", file=sys.stderr)

    # 2. timeline
    import yaml       # the pacing looks (config/engine.yaml pacing.templates)
    _root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    with open(os.path.join(_root, "config", "engine.yaml"), encoding="utf-8") as fh:
        ENGINE = yaml.safe_load(fh) or {}
    paced = plan.get("template") in (((ENGINE.get("pacing") or {}).get("templates") or []) + ((ENGINE.get("pacing") or {}).get("voice_keeps_length") or []))
    t = 0.0
    tl = []
    voice_audio = {}
    for i, s in enumerate(screens):
        lead = s.get("lead", 0.45 if i == 0 else 0.12)
        entry = {"i": i, "kind": s.get("kind"), "start": round(t, 3)}
        if i in voice_clips:
            mp3, words = voice_clips[i]
            v = decode(mp3, ch=1)
            vd = len(v) / SR
            voice_audio[i] = v
            # a look with a reading pace (bulletin) keeps its planned seconds as the floor: the voice may lengthen a
            # screen, never cut it below the time to read it (Harish, 4 Dec: voiced movie updates)
            floor = float(s["dur"]) if paced and s.get("dur") else 0.0
            dur = max(s.get("min", 0.0), floor, lead + vd + s.get("tail", 0.3))
            entry["voice_at"] = round(t + lead, 3)
            entry["voice_end"] = round(t + lead + vd, 3)
            entry["words"] = [{"w": w["w"], "t": round(t + lead + w["t"], 3), "d": round(w["d"], 3)} for w in words]
        else:
            dur = float(s.get("dur", 3.0))
            entry["words"] = []
        entry["end"] = round(t + dur, 3)
        tl.append(entry)
        t += dur
    total = round(t, 3)
    N = int(round(total * SR))

    # 3. voice track
    voice = np.zeros(N, dtype=np.float32)
    for i, v in voice_audio.items():
        a = int(tl[i]["voice_at"] * SR)
        seg = v[:, 0][: max(0, N - a)]
        voice[a:a + len(seg)] += seg
    if voice_on and np.any(voice):
        voiced = np.abs(voice) > 1e-4
        voice *= (10 ** (-17 / 20)) / rms(voice[voiced])

    # 4. music sections
    m = plan.get("music", {})
    secs = m.get("sections", [])
    xf = float(m.get("xfade", 0.7))
    music = np.zeros((N, 2), dtype=np.float32)
    beats = []
    sec_out = []
    starts = []
    for k, sec in enumerate(secs):
        st = tl[sec["screen"]]["start"] if "screen" in sec else float(sec.get("at", 0))
        starts.append(st)
    target = 10 ** ((m.get("level_db", -18 if voice_on else -15)) / 20)
    rid = plan.get("reel_id") or plan.get("id") or ""
    for k, sec in enumerate(secs):                 # a missing or broken track gets a stand-in, never holds the reel
        if sec.get("track") and not licence_ok(sec["track"]):   # Harish, 1 Dec: film music never goes into the file
            print(f"music: '{sec['track']}' is not free to use; this section has no music", file=sys.stderr)
            secs[k] = sec = {**sec, "track": None}
        if not sec.get("track"):
            continue
        if not track_ok(sec["track"]):
            alt = stand_in_track(sec["track"], rid)
            print(f"music: '{sec['track']}' is not here; " + (f"'{alt}' plays instead" if alt else "this section has no music"), file=sys.stderr)
            secs[k] = {**sec, "track": alt, "from": 0} if alt else {**sec, "track": None}
    for k, sec in enumerate(secs):
        st = starts[k]
        if not sec["track"]:
            continue
        en = starts[k + 1] if k + 1 < len(secs) else total
        pre = xf / 2 if k > 0 else 0.0
        post = xf / 2 if k + 1 < len(secs) else 0.0
        need = (en - st) + pre + post
        path = os.path.join(MUSIC_DIR, sec["track"] + ".mp3")
        frm = float(sec.get("from", 0))
        seg = decode(path, 2, frm - pre, need + 0.05)
        while len(seg) < int(need * SR):  # loop if the track is short
            more = decode(path, 2, frm, need)
            if not len(more):                  # nothing after `from` (it is past the end): loop from the start
                more = decode(path, 2, 0.0, need)
                if not len(more):
                    break
            seg = np.concatenate([seg, more])
        if len(seg) < int(need * SR):
            seg = np.concatenate([seg, np.zeros((int(need * SR) - len(seg), 2), dtype=np.float32)])
        seg = seg[: int(need * SR)]
        seg *= target / rms(seg) * float(sec.get("gain", 1.0))
        n = len(seg)
        env = np.ones(n, dtype=np.float32)
        fin = int((xf if k > 0 else 0.02) * SR)
        env[:fin] = np.linspace(0, 1, fin) ** 0.8 if fin > 0 else env[:fin]
        if k + 1 < len(secs):
            fo = int(xf * SR)
            env[-fo:] = np.linspace(1, 0, fo) ** 0.8
        else:
            fo = int(float(m.get("fade_out", 1.0)) * SR)
            env[-fo:] = np.linspace(1, 0, fo) ** 1.5
        seg *= env[:, None]
        a = int((st - pre) * SR)
        b = min(N, a + n)
        music[a:b] += seg[: b - a]
        prof = music_profile(sec["track"])
        for bt in prof["beats"]:
            rt = bt - frm + st
            if st - 0.01 <= rt < en:
                beats.append(round(rt, 3))
        sec_out.append({"track": sec["track"], "from": frm, "start": st, "end": en, "mood": sec.get("mood", "")})

    # ducking under voice
    if voice_on and np.any(voice):
        hop = int(SR * 0.01)
        frames = len(voice) // hop
        e = np.sqrt(np.mean(voice[: frames * hop].reshape(frames, hop) ** 2, axis=1))
        e = np.clip(e / 0.02, 0, 1)
        sm = np.zeros_like(e)
        acc = 0.0
        for i in range(frames):
            c = 0.5 if e[i] > acc else 0.04  # fast attack, slow release
            acc += c * (e[i] - acc)
            sm[i] = acc
        # Harish, 5 Dec: under the voice of an update the beat stays loud enough to feel (music.voiced_duck by series)
        dk = m.get("duck", ((ENGINE.get("music") or {}).get("voiced_duck") or {}).get(plan.get("series"), 0.28))
        g = 1 - (1 - float(dk)) * np.clip(sm * 1.5, 0, 1)
        gain = np.repeat(g, hop)
        gain = np.concatenate([gain, np.full(N - len(gain), gain[-1] if len(gain) else 1.0)])
        music *= gain[:, None].astype(np.float32)

    # 5. sound effects
    fx = np.zeros((N, 2), dtype=np.float32)
    fx_events = []
    for i, s in enumerate(screens):
        tin = s.get("in")
        if i > 0 and tin in AUTO_SFX:
            kind, off = AUTO_SFX[tin]
            fx_events.append({"t": tl[i]["start"] + off, "type": kind})
        for e in s.get("sfx", []):
            at = e.get("at", 0)
            if isinstance(at, dict) and "word" in at:
                w = match_word(tl[i]["words"], at["word"])
                tt = (w["t"] if w else tl[i]["start"]) + at.get("off", 0)
            elif at == "end":
                tt = tl[i]["end"]
            else:
                tt = tl[i]["start"] + float(at)
            fx_events.append({"t": tt, "type": e["type"]})
    for k, ev in enumerate(fx_events):
        y = sfx(ev["type"], seed=k + 7) * SFX_GAIN.get(ev["type"], 0.2) * float(plan.get("sfx_gain", 1.0))
        a = int(max(0, ev["t"]) * SR)
        b = min(N, a + len(y))
        if b > a:
            fx[a:b] += y[: b - a]

    # 6. mix, level to a fixed loudness (bold but inside the check range), gentle limiter
    mix = music + fx + np.stack([voice, voice], axis=1)
    target = float(m.get("target_lufs", -13.0 if voice_on else -11.0))
    measured = lufs(mix)
    gain = 10 ** ((target - measured) / 20) if measured > -70 else 1.0
    mix *= gain
    knee, ceil = 0.7, 0.89  # soft-knee limiter: below the knee nothing changes; peaks bend smoothly under the ceiling

    def limit(x):
        ax = np.abs(x)
        return np.where(ax <= knee, x, np.sign(x) * (knee + (ceil - knee) * np.tanh((ax - knee) / (ceil - knee))))

    def write(x, name):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le",
                        os.path.join(work, name)], input=x.astype(np.float32).tobytes(), check=True)

    mix = limit(mix)
    write(mix, "audio.wav")
    # the same reel without our music (voice and sound effects at the same level): Instagram's own song goes on top of it
    # when the reel is posted (engine/ig_audio.py, Harish 30 Nov). Music-only reels keep their sound effects.
    write(limit((fx + np.stack([voice, voice], axis=1)) * gain), "audio_voice.wav")

    timeline = {"id": plan["id"], "duration": total, "fps": plan.get("fps", 30), "screens": tl,
                "beats": sorted(set(beats)), "music": sec_out, "sfx": fx_events}
    if voice_on:
        timeline["voice_provider"], timeline["voice_note"] = provider, voice_note
    json.dump(timeline, open(os.path.join(work, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    first = rms(mix[: int(0.5 * SR)])
    print(json.dumps({"ok": True, "duration": total, "screens": len(tl), "beats": len(beats),
                      "first_half_second_db": round(float(db(first)), 1)}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
