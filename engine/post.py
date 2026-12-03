"""Post job (AGENT.md 4.3, 12.1): at each slot, post the reel that is due. The switch is checked right before posting.

    python -m engine.post            the slot that is due now (GitHub's own timer: waits up to 15 minutes for a slot that is
                                     close, but only while the Claude clock is missing its times; see wait_for_slot)
    python -m engine.post --dry      upload one made reel as an unpublished container only: tests posting, shows nothing

Rehearsal phase: nothing is posted; the due reel is marked "rehearsed" at its time. Hold posts: the due reel is held.
The same run also does the news watch and the 2-hour stats (fewer runner minutes than separate jobs).

Runner minutes (AGENT.md 15.3): a run with nothing to post ends inside one billed minute. A reel is uploaded to Instagram
when it is made (unpublished; Instagram keeps it 24 hours), so the run at its slot only has to publish it. If that early
upload is missing, old or no longer matches the reel, the run uploads it the usual way: nothing is lost either way."""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import sys
import time
import traceback

from .settings import ENGINE, OUT, ROOT, niche_dir
from . import status
from .control import Control
from .day import Bank, Day, today


# ---------------------------------------------------------------- rules that can stop a reel
def respect_today(drive, date, ctl=None):
    """Respect mode (AGENT.md 10.2): set by the Breaking run (plans/<date>/respect.json) or by the watcher (status/respect.json).
    Harish can turn it off for the day from the Control Room (settings.respect.off_date)."""
    ctl = ctl or Control(drive)
    if str((ctl.settings.get("respect") or {}).get("off_date", "")) == date:
        return None
    p = ROOT / "plans" / date / "respect.json"
    if p.exists():
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
            if j.get("on", True):
                return j
        except ValueError:
            pass
    try:
        j = drive.read_json("status", "respect.json") or {}
        if j.get("on") and j.get("date") == date:
            return j
    except Exception:
        pass
    return None


def stopper(r, ctl, respect, now):
    """Why this reel must not post now, in plain words (or None)."""
    series = r.get("series", "")
    if ctl.series_paused(series):
        return "The series is paused."
    from . import dayplan
    if dayplan.off(ctl, series) and not r.get("manual"):
        return dayplan.off(ctl, series)
    if respect and not r.get("tribute"):
        allow = respect.get("allow_series") or ctl.settings.get("respect", {}).get("allow_series", [])
        if series not in allow:
            return f"Respect mode today ({respect.get('why', 'sad news')}). Only fitting reels post."
    card = ctl.series(series, niche_dir())
    if card.get("expires_h") and r.get("made_at"):
        age = now - dt.datetime.fromisoformat(r["made_at"])
        if age > dt.timedelta(hours=float(card["expires_h"])):
            return f"News older than {card['expires_h']} hours is not posted."
    return None


# ---------------------------------------------------------------- posting
def _append_line(drive, folder, name, obj):
    old = drive.read_text(folder, name) or ""
    drive.write_text(folder, name, old + json.dumps(obj, ensure_ascii=False) + "\n", "application/x-ndjson")


def trending_song(music):
    """True when the reel's music (its track keys, 'a → b') includes a trending song from the laptop run (AGENT.md 5.4)."""
    try:
        keys = {t["key"] for t in json.loads((ROOT / "data" / "music" / "trending.json").read_text(encoding="utf-8")).get("tracks", [])}
    except (OSError, ValueError, KeyError):
        return False
    return any(k.strip() in keys for k in str(music or "").split("→"))


def retire_track(drive, track_name, why):
    """A track Instagram flags is never used again (AGENT.md 0, honest limits)."""
    try:
        mid = drive.music_folder()
        f = drive.find_child(mid, "index.json") if mid else None
        if not f:
            return
        idx = json.loads(drive.read_bytes(f["id"]).decode("utf-8"))
        for t in idx.get("tracks", []):
            if t.get("name") == track_name:
                t["retired"], t["retired_why"] = True, why
        from googleapiclient.http import MediaInMemoryUpload
        drive.svc.files().update(fileId=f["id"], media_body=MediaInMemoryUpload(json.dumps(idx, ensure_ascii=False, indent=1).encode("utf-8"),
                                 mimetype="application/json"), supportsAllDrives=True).execute(num_retries=3)
    except Exception as e:
        print("could not retire track:", e, file=sys.stderr)


def _post_cfg():
    return ENGINE.get("post") or {}


def trial_of(r):
    """Trial Reels (Harish, 26 Nov; 30 Nov: every reel): non-followers first (config post.trial_reels). A plan can still
    say trial: false. Instagram's own test then shares it with followers only if non-followers liked it (SS_PERFORMANCE)."""
    if r.get("trial") is False:
        return None
    if r.get("trial"):
        return r["trial"]
    tc = _post_cfg().get("trial_reels") or {}
    ser = tc.get("series", "all")
    on = tc.get("enabled", tc.get("on", tc.get(True)))       # YAML reads a bare `on:` key as True (29 Nov: it was never on)
    if on and (ser == "all" or r.get("series") in (ser or [])):
        return tc.get("graduation") or "SS_PERFORMANCE"
    return None


def thumb_ms(r):
    """The cover frame for Instagram, in ms. A missing cover time falls back to late in a 3-second title screen, never 1 s
    (at 1 s the title is still flying in)."""
    ct = r.get("cover_t")
    try:
        return int(float(ct) * 1000) if ct not in (None, "") and float(ct) > 0 else int(float(_post_cfg().get("cover_fallback_s", 2.6)) * 1000)
    except (TypeError, ValueError):
        return int(float(_post_cfg().get("cover_fallback_s", 2.6)) * 1000)


def create_from_link(ig, drive, r, tr, stack=None, audio=None):
    """A Trial Reel, made the only way Instagram files it as one (30 Nov, proven by a test post): Instagram fetches the video
    from a link. A file sent straight up (resumable upload) posts as a normal reel even with the trial setting. The Drive
    file is readable by link only while Instagram needs it: with a `stack` (the Post run) the link stays open until the reel
    is published and is removed when the run is done with it (30 Nov evening: Trial Reels made hours earlier, link already
    closed, were refused at publish with "unexpected error"); without one it is removed straight after Instagram fetched it."""
    rid = r["drive_reel"]
    perm = drive.svc.permissions().create(fileId=rid, body={"type": "anyone", "role": "reader"}, supportsAllDrives=True).execute()

    def close():
        try:
            drive.svc.permissions().delete(fileId=rid, permissionId=perm["id"], supportsAllDrives=True).execute()
        except Exception as e:
            print(f"[{r.get('reel_id')}] the Drive link could not be removed: {str(e)[:120]}", file=sys.stderr)

    if stack is not None:
        stack.callback(close)
    try:
        cid = ig.create_reel_from_url(f"https://drive.usercontent.google.com/download?id={rid}&export=download&confirm=t",
                                      r.get("caption") or "", thumb_offset_ms=thumb_ms(r), trial=tr,
                                      **({"audio": audio} if audio else {}))
        ig.wait_ready(cid)
        return cid
    finally:
        if stack is None:
            close()


IG_MUSIC = {}   # reel id -> the Instagram song attached in this run (engine/ig_audio.py)


def with_ig_music(ig, drive, r, tr, stack=None):
    """The reel's voice-only copy as a Trial Reel with the song the plan picked from Instagram's own library, the way a
    reel posted by hand gets its music (Harish, 30 Nov). None when there is no pick or Instagram refused it: the caller
    then uploads the reel with our own music, as before (fail soft)."""
    from . import ig_audio
    IG_MUSIC.pop(r.get("reel_id"), None)
    if not (ig_audio.choice(r) and r.get("drive_reel_voice")):
        return None
    try:
        au = ig_audio.configuration(ig, r)
        cid = create_from_link(ig, drive, dict(r, drive_reel=r["drive_reel_voice"]), tr, stack, audio=au)
        IG_MUSIC[r.get("reel_id")] = au
        print(f"[{r.get('reel_id')}] Instagram's song attached ({(ig_audio.choice(r) or {}).get('title') or au['audio_id']})")
        return cid
    except Exception as e:
        print(f"[{r.get('reel_id')}] Instagram's song was not taken ({str(e)[:160]}); the reel keeps our own music", file=sys.stderr)
        return None


def create(ig, local, r, drive=None, stack=None):
    """Upload one reel container. A Trial Reel goes up from a link (create_from_link); if that fails it is uploaded as a
    normal reel (fail soft: the slot still posts) and the reel record says so. Returns (container id, trial used)."""
    IG_MUSIC.pop(r.get("reel_id"), None)                  # set again only when Instagram's song goes on this upload
    tr = trial_of(r)
    if drive is not None and r.get("drive_reel"):
        got = with_ig_music(ig, drive, r, tr, stack)      # trial or not: the update's trending song from Instagram
        if got:
            return got, tr
    if tr and drive is not None and r.get("drive_reel"):
        try:
            return create_from_link(ig, drive, r, tr, stack), tr
        except Exception as e:
            print(f"[{r.get('reel_id')}] the Trial Reel from a link failed ({str(e)[:160]}); uploading as a normal reel", file=sys.stderr)
            tr = None
    try:
        return ig.create_reel(local, r.get("caption") or "", thumb_offset_ms=thumb_ms(r), trial=tr), tr
    except Exception as e:
        if not tr:
            raise
        print(f"[{r.get('reel_id')}] Instagram refused it as a Trial Reel ({str(e)[:120]}); uploading as a normal reel", file=sys.stderr)
        return ig.create_reel(local, r.get("caption") or "", thumb_offset_ms=thumb_ms(r), trial=None), None


def prep_key(r):
    """What an early upload was made from. Any change to the reel (made again, new words, new cover) changes the key."""
    parts = [r.get("drive_reel"), r.get("made_at"), r.get("caption") or "", thumb_ms(r), trial_of(r), "trial-link"]   # 30 Nov: older uploads were not real trials
    return hashlib.sha1(json.dumps(parts, ensure_ascii=False, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:16]


def prep_usable(r, now):
    """The early upload of this reel, if it is still this exact reel and young enough for Instagram to publish."""
    pre = r.get("ig_prepared") or {}
    try:
        age = now - dt.datetime.fromisoformat(pre["at"])
    except Exception:
        return None
    if trial_of(r) and not _post_cfg().get("early_upload_trial", False):
        return None                                       # a Trial Reel is uploaded at its slot, link open until published (30 Nov)
    ok = pre.get("id") and pre.get("key") == prep_key(r) and dt.timedelta(0) <= age <= dt.timedelta(hours=float(_post_cfg().get("early_upload_max_hours", 20)))
    return pre["id"] if ok else None


def prepare(drive, ledger, rid, local=None, now=None):
    """Right after a reel is made: upload it to Instagram as an unpublished container, so the Post run at its slot only has
    to publish it (about a minute less on the runner per post). Nothing is visible to anyone. Fails soft: without it the
    Post run uploads the reel itself, exactly as before."""
    r = ledger.get(rid) or {}
    if not _post_cfg().get("early_upload", True) or not r.get("drive_reel") or not r.get("post_at"):
        return None
    if trial_of(r) and not _post_cfg().get("early_upload_trial", False):
        return None                                       # Trial Reels go up at their slot (post.early_upload_trial, 30 Nov)
    now = now or status.now()
    try:
        ahead = dt.datetime.fromisoformat(r["post_at"]) - now
        if not dt.timedelta(hours=-3) <= ahead <= dt.timedelta(hours=float(_post_cfg().get("early_upload_max_hours", 20)) - 1):
            return None                                   # its slot is beyond Instagram's 24 hours (or long gone)
        from .instagram import Instagram
        if not (local and os.path.exists(local)):
            local = drive.download(r["drive_reel"], str(OUT / "post" / f"{rid}.mp4"))
        cid, tr = create(Instagram(), local, r, drive)
        ledger.upsert(rid, ig_prepared={"id": cid, "at": now.isoformat(timespec="seconds"), "key": prep_key(r), "trial": tr})
        print(f"[{rid}] uploaded to Instagram ahead of its slot (unpublished)")
        return cid
    except Exception as e:
        print(f"[{rid}] early upload skipped (the Post run uploads it instead): {str(e)[:160]}", file=sys.stderr)
        return None


def trial_room(drive, day, now):
    """(True, "") when this reel may go up as a Trial Reel, else (False, why). Instagram caps Trial Reels per day without
    saying how many (about 5 for many accounts) and, over the cap, refuses them for a day or more with "An unexpected error
    has occurred" (30 Nov: 8 Trial Reels in 16 hours, then every one refused from 15:30 IST). So: at most
    post.trial_reels.max_per_day in any 24 hours, and after a refusal the next hours (block_hours) post normally at once."""
    tc = _post_cfg().get("trial_reels") or {}
    try:
        blk = (drive.read_json("status", "trial_block.json") or {}) if drive is not None else {}
        if blk.get("until") and now < dt.datetime.fromisoformat(blk["until"]):
            return False, f"Instagram refused Trial Reels at {str(blk.get('at'))[11:16]}; normal posts until {str(blk['until'])[11:16]}, then Trial Reels are tried again"
    except Exception:
        pass
    cap = int(tc.get("max_per_day", 0) or 0)
    if cap and day is not None:
        since, n = now - dt.timedelta(hours=24), 0
        try:
            leds = [day] + ([Day(drive, (now - dt.timedelta(days=1)).strftime("%Y-%m-%d"))] if drive is not None else [])
        except Exception:
            leds = [day]
        for led in leds:
            for x in (led.reels("posted") if hasattr(led, "reels") else []):
                try:
                    if x.get("trial_used") and dt.datetime.fromisoformat(x["posted_at"]) >= since:
                        n += 1
                except Exception:
                    pass
        if n >= cap:
            return False, f"{n} Trial Reels in the last 24 hours (Instagram's daily limit; post.trial_reels.max_per_day: {cap})"
    return True, ""


def trial_blocked(drive, why):
    """Instagram refused a Trial Reel even after the retries: remember it, so the next posts do not each wait 4 minutes."""
    now = status.now()
    hours = float((_post_cfg().get("trial_reels") or {}).get("block_hours", 3))
    try:
        drive.write_json("status", "trial_block.json", {"at": now.isoformat(timespec="seconds"), "why": str(why)[:200],
                                                        "until": (now + dt.timedelta(hours=hours)).isoformat(timespec="seconds")})
    except Exception as e:
        print("trial block not saved:", str(e)[:120], file=sys.stderr)


def _published(ig, cid):
    try:
        return (ig.get(cid, fields="status_code") or {}).get("status_code") == "PUBLISHED"
    except Exception:
        return False


def publish_trial(ig, drive, r, cid, tr, err, stack):
    """Instagram refused to publish a Trial Reel (30 Nov evening: "An unexpected error has occurred. Please retry your
    request later." on every Trial Reel, and each one went out as a normal reel on the first refusal). Now: publish the same
    upload again after short waits, then once more from a fresh upload with its link open, and only then give up.
    Returns (media id, info), or None when Instagram turns out to have published it already. Raises when all failed."""
    from .instagram import InstagramError
    cfg = _post_cfg().get("trial_retry") or {}
    rid = r.get("reel_id")
    for wait in cfg.get("waits_s", [30, 60, 120]):
        if _published(ig, cid):
            return None
        print(f"{rid}: Instagram would not publish it as a Trial Reel ({str(err)[:160]}); trying again in {wait} s", file=sys.stderr)
        time.sleep(float(wait))
        try:
            return ig.publish(cid, trial=True)
        except InstagramError as e:
            err = e
    if _published(ig, cid):
        return None
    if cfg.get("fresh_upload", True) and drive is not None and r.get("drive_reel"):
        print(f"{rid}: still refused ({str(err)[:160]}); a fresh Trial Reel upload with its link open", file=sys.stderr)
        try:
            cid2 = (with_ig_music(ig, drive, r, tr, stack) if IG_MUSIC.get(rid) else None) or create_from_link(ig, drive, r, tr, stack)
            for wait in (0, 45):
                time.sleep(wait)
                try:
                    return ig.publish(cid2, trial=True)
                except InstagramError as e:
                    err = e
                    if _published(ig, cid2):
                        return None
        except Exception as e:
            err = e
    raise InstagramError(f"Trial Reel refused after retries and a fresh upload: {str(err)[:200]}")


def publish(drive, day, r, ctl, dry=False, forced=False):
    """Upload and publish one made reel. With dry=True: upload, let Instagram process and check it, never publish.
    A Trial Reel's Drive link stays open until it is published; it is removed when this returns."""
    with contextlib.ExitStack() as stack:
        return _publish(drive, day, r, ctl, dry, forced, stack)


def _publish(drive, day, r, ctl, dry, forced, stack):
    from .instagram import Instagram, InstagramError
    rid = r["reel_id"]
    try:
        ig = Instagram()
        ig.me()
        if not dry and trial_of(r):
            ok, why = trial_room(drive, day, status.now())
            if not ok:
                print(f"{rid}: posted as a normal reel: {why}")
                day.upsert(rid, trial_skipped=why)
                r = dict(r, trial=False)
        cid = None if dry else prep_usable(r, status.now())
        used_trial = (r.get("ig_prepared") or {}).get("trial", trial_of(r)) if cid else None
        if cid:                                 # uploaded when it was made: check it is still good, else upload afresh
            try:
                st = ig.get(cid, fields="status_code").get("status_code")
                if st == "PUBLISHED":           # an earlier run published it and stopped before writing that down
                    day.upsert(rid, state="posted", posted_at=status.now().isoformat(timespec="seconds"),
                               reason="Instagram already had this reel published; marked as posted.")
                    print(f"{rid}: already published on Instagram, marked as posted")
                    return True
                ig.wait_ready(cid, timeout=40)
                print(f"{rid}: using the upload made ahead of the slot")
            except Exception as e:
                print(f"{rid}: the early upload cannot be used ({str(e)[:120]}); uploading now", file=sys.stderr)
                cid = None
        if not cid:
            local = drive.download(r["drive_reel"], str(OUT / "post" / f"{rid}.mp4"))
            for attempt in (1, 2):                      # Instagram's "ProcessingFailedError" often clears on a fresh upload
                try:                                    # (the second try as a normal reel, in case the Trial Reel was the cause)
                    cid, used_trial = create(ig, local, r if attempt == 1 else dict(r, trial=False), drive, stack)
                    ig.wait_ready(cid)
                    break
                except Exception as e:
                    if attempt == 2 or not any(k in str(e) for k in ("ProcessingFailed", "not in the status", "processing failed", "ERROR")):
                        raise
                    print(f"{rid}: Instagram processing failed, uploading once more ({str(e)[:100]})", file=sys.stderr)
                    time.sleep(20)
        cr = {}
        for _ in range(8):                      # Instagram's music/copyright check finishes shortly after processing
            cr = ig.copyright_status(cid) or {}
            if str(cr.get("status", "complete")).lower() != "in_progress":
                break
            time.sleep(8)
        tcfg = ((ENGINE.get("music") or {}).get("trending") or {})
        if cr.get("matches_found") in (True, "true") and IG_MUSIC.get(rid):
            day.upsert(rid, copyright_match="Instagram's own licensed song, attached at upload (engine/ig_audio.py)")
            print(f"{rid}: Instagram's check names the licensed song it attached itself; posting")
        elif cr.get("matches_found") in (True, "true") and tcfg.get("on_match", "post") == "post" and trending_song(r.get("music")):
            day.upsert(rid, copyright_match="trending song, posted organic (Harish, 22 Nov; AGENT.md 5.4)")
            print(f"{rid}: Instagram matched the trending song; posting anyway (organic only, never boosted)")
        elif cr.get("matches_found") in (True, "true"):
            if r.get("music"):
                retire_track(drive, r["music"], f"copyright match on {rid}")
            day.upsert(rid, state="held", reason="Instagram's own check found a copyright match. Not posted; its music track is retired.")
            status.alert(drive, "A reel was stopped by Instagram's music check", f"{rid}: Instagram found a copyright match before posting.",
                         "It was not posted. Its music track will not be used again.", "nothing", level="warn")
            return False
        if dry:
            day.upsert(rid, dry_upload=f"ok {status.stamp()}")
            print(f"Dry upload worked for {rid}: Instagram processed it and it was NOT published (the container expires by itself).")
            return True
        mode = Control(drive).mode             # read the switch once more, right before publishing (AGENT.md 12.1)
        if mode == "sleep" or (mode != "run" and not forced):
            day.upsert(rid, state="held", reason="The master switch changed just before posting.")
            return False
        try:
            mid, info = ig.publish(cid, trial=bool(used_trial))
        except InstagramError as e:
            if not used_trial:
                raise
            try:
                got = publish_trial(ig, drive, r, cid, used_trial, e, stack)
            except InstagramError as e2:
                got = False
                trial_blocked(drive, e2)
                print(f"{rid}: {str(e2)[:200]}; posting it as a normal reel so the slot is not lost", file=sys.stderr)
                status.alert(drive, "A Trial Reel went out as a normal reel",
                             f"{rid}: Instagram refused it as a Trial Reel three times and from a fresh upload ({str(e2)[:160]}).",
                             "It was posted as a normal reel so its slot was not lost; the next reels try Trial Reels again.",
                             "Nothing, unless it repeats for every reel (then Trial Reels may be limited on the account: check the app).",
                             level="warn")
            if got is None:
                day.upsert(rid, state="posted", posted_at=status.now().isoformat(timespec="seconds"), trial_used=True,
                           reason="Instagram published it as a Trial Reel after an error; marked as posted.")
                return True
            if got:
                mid, info = got
            else:
                local = drive.download(r["drive_reel"], str(OUT / "post" / f"{rid}.mp4"))
                cid, used_trial = create(ig, local, dict(r, trial=False), drive, stack)
                ig.wait_ready(cid)
                mid, info = ig.publish(cid)
        note = None
        if r.get("first_comment"):
            try:
                ig.comment(mid, r["first_comment"])
            except InstagramError as e:
                note = f"Posted, but the first comment was not added: {str(e)[:120]}"
        when = status.now().isoformat(timespec="seconds")
        song = (r.get("ig_audio") or {}) if IG_MUSIC.get(rid) else {}
        day.upsert(rid, state="posted", media_id=mid, permalink=info.get("permalink"), posted_at=when, reason=note, trial_used=bool(used_trial),
                   ig_song=(song.get("title") or song.get("search") or IG_MUSIC[rid]["audio_id"]) if IG_MUSIC.get(rid) else None)
        _append_line(drive, "status", "posted.jsonl", {"reel_id": rid, "media_id": mid, "series": r.get("series"), "posted_at": when,
                                                        "permalink": info.get("permalink"), "seconds": r.get("seconds"), "hook": r.get("hook"),
                                                        "virality": r.get("virality"), "music": r.get("music"), "trial": bool(used_trial),
                                                        "ig_song": (IG_MUSIC.get(rid) or {}).get("audio_id")})
        print(f"Posted {rid}: {info.get('permalink')}")
        return True
    except Exception as e:
        traceback.print_exc()
        if not dry:
            day.upsert(rid, state="failed", reason=f"Posting failed: {str(e)[:200]}")
        status.alert(drive, "A reel could not be posted" if not dry else "The posting test did not pass", f"{rid}: {str(e)[:220]}",
                     "Its slot is skipped; the next slot carries on." if not dry else "Nothing was posted.",
                     "Nothing, unless it repeats (then the Instagram token or its permissions need a look).", level="warn")
        return False


def deliver(drive, day, r, ctl, respect, forced=False):
    """Decide what happens to the due reel: post, rehearse, hold or skip.
    forced: Harish pressed "post now" on this reel, which also counts while the switch is on Hold posts (never on Sleep)."""
    rid = r["reel_id"]
    why = stopper(r, ctl, respect, status.now())
    if why:
        day.upsert(rid, state="skipped", reason=why)
        return "skipped"
    if ctl.phase != "live":
        day.upsert(rid, state="rehearsed", reason="Rehearsal: this is when it would have posted.")
        return "rehearsed"
    if ctl.mode != "run" and not forced:
        day.upsert(rid, state="held", reason="Not posted: the master switch was on Hold.")
        return "held"
    return "posted" if publish(drive, day, r, ctl, forced=forced) else "failed"


def breaking_now(drive, day, rid, ctl):
    """Breaking news posts as soon as it is made, max per day from settings (AGENT.md 10.2)."""
    cap = int(ctl.settings.get("budgets", {}).get("breaking_per_day", 2))
    if sum(1 for x in day.reels("posted") if x.get("series") == "breaking-news") >= cap:
        day.upsert(rid, state="skipped", reason=f"Already {cap} breaking reels today.")
        return
    deliver(drive, day, day.get(rid), ctl, respect_today(drive, day.date, ctl))
    day.save()


# ---------------------------------------------------------------- what is due
def choose(day, bank, now, ctl, early_min=5):
    """The planned reel whose time has come (up to 3 hours late), one per run. If it is held or failed, pick_filler finds
    its stand-in, fresh first (Harish, 25 Nov).
    early_min=0: only reels whose time has passed (a run that leaves a coming slot to the clock must not post it early)."""
    due = []
    for r in day.reels():
        if r.get("reserve") or not r.get("post_at"):
            continue
        t = dt.datetime.fromisoformat(r["post_at"])
        late = 8 if r.get("catch_up") else 3
        if now - dt.timedelta(hours=late) <= t <= now + dt.timedelta(minutes=early_min) and r.get("state") in ("ready", "held", "failed"):
            due.append(r)
    for r in sorted(due, key=lambda x: x["post_at"]):
        if r.get("state") == "ready":
            return r
        kind, sub = pick_filler(day, bank, r.get("slot"), skip=(r["reel_id"],), series=r.get("series"), now=now, for_id=r["reel_id"])
        if kind in ("fresh", "reserve"):
            day.upsert(sub["reel_id"], post_at=r["post_at"], slot=r.get("slot"), reserve=False, reason=f"Took the slot of {r['reel_id']}.")
            day.upsert(r["reel_id"], state="skipped", reason=(r.get("reason") or "") + (" A reel made today that missed its time took its slot."
                                                                                          if kind == "fresh" else " A reserve took its slot."))
            return day.get(sub["reel_id"])
        if kind == "bank":
            b = sub
            if ctl.can_post:                  # rehearsal does not use up the bank
                bank.upsert(b["reel_id"], state="used", used_for=r["reel_id"], used_at=status.now().isoformat(timespec="seconds"))
            fields = {k: v for k, v in b.items() if k not in ("reel_id", "state", "updated", "reason")}
            day.upsert(b["reel_id"], **fields, post_at=r["post_at"], slot=r.get("slot"), state="ready", reason=f"From the breakdown bank, for {r['reel_id']}.")
            day.upsert(r["reel_id"], state="skipped", reason=(r.get("reason") or "") + " A bank breakdown took its slot.")
            return day.get(b["reel_id"])
    return fill_empty_slot(day, bank, now, ctl, early_min)


def lineup_times(ctl, date, with_series=False):
    """Today's slot times from the lineup (the same rows the brief gives the Plan run); with_series: {time: series}."""
    try:
        from .brief import lineup_today
        rows = [r for r in lineup_today(ctl, date)[0] if r[0] and r[0] != "-"]
        return {r[0]: r[1] for r in rows} if with_series else sorted({r[0] for r in rows})
    except Exception as e:                    # fail soft: no lineup, no filling
        print(f"lineup not readable: {str(e)[:120]}", file=sys.stderr)
        return {} if with_series else []


def _slot_series(ctl, date, times):
    """The series each slot belongs to (only when the times come from the lineup; tests pass their own times)."""
    return lineup_times(ctl, date, with_series=True) if times is None else {}


def long_enough(x):
    """A made reel of a strict-length series (breakdowns) under its floor is never used as a stand-in (Harish, 25 Nov)."""
    try:
        from .render import series_for
        card = series_for(x)
        if card.get("length_free"):
            return True                                  # Harish, 29 Nov: breakdowns are never held back for their length
        st = card.get("strict_length")
        floor = float(st.get("floor_s") or 0) if isinstance(st, dict) else 0
        return not (floor and x.get("seconds") and float(x["seconds"]) < floor)
    except Exception:
        return True


def repeat(x):
    """A bank breakdown whose film was already posted under another id is never used (Harish, 29 Nov: no repeats)."""
    try:
        from . import history
        return history.posted_film_of_bank(x["reel_id"]) is not None
    except Exception:
        return False


def stale_bank(x, date=None):
    """A bank reel made before the stay-green rules (Harish, 3 Dec: YouTube thumbnails, "send this", "comment 1, 2 or 3")
    never posts: its plan is checked as if planned today (plancheck.check_stay_green). Fail soft: a reel with no plan
    file here (an older bank entry) is judged by its made reel's own checks, as before."""
    f = ROOT / "plans" / "bank" / f"{x['reel_id']}.json"
    if not f.exists():
        return False
    if x.get("hash") and x["hash"] != hashlib.md5(f.read_bytes()).hexdigest()[:12]:
        return True                           # made from an older plan (make.plan_hash): wait for the remake
    try:
        from . import plancheck
        p = json.loads(f.read_text(encoding="utf-8"))
        rid = (date or today()) + str(p.get("id") or x["reel_id"])[10:]
        return bool(plancheck.check_stay_green(p, p.get("template"), p.get("screens") or [], rid))
    except Exception:
        return True


def pick_filler(day, bank, t, skip=(), series=None, now=None, for_id=None):
    """Who fills a slot at time t whose own reel is held, failed or missing. Fresh first (Harish, 25 Nov; AGENT.md 12.3):
    (1) a reel made today that missed its own time (same series first), (2) a reserve meant for this slot or of this
    series, (3) a bank reel, (4) any other reserve. The post job and the Control Room's preview both use this, so the
    page shows what will really post."""
    ready = [x for x in day.reels("ready") if not x.get("manual") and x.get("drive_reel") and x["reel_id"] not in skip and long_enough(x)]
    fresh = []
    if now is not None:                       # missed: its time passed more than 3 hours ago (sooner, choose() still posts it late)
        for x in ready:
            try:
                late = not x.get("reserve") and x.get("post_at") and dt.datetime.fromisoformat(x["post_at"]) < now - dt.timedelta(hours=3)
            except ValueError:
                late = False
            if late:
                fresh.append(x)
    fresh.sort(key=lambda x: (x.get("series") != series, x.get("post_at") or ""))
    if fresh:
        return "fresh", fresh[0]
    reserves = [x for x in ready if x.get("reserve")]
    mine = next((x for x in reserves if x.get("for_slot") in (t, for_id)), None) or \
        next((x for x in reserves if x.get("series") == series or not series), None)     # slot's series unknown: any reserve (made today)
    if mine:
        return "reserve", mine
    b = next((x for x in bank.reels("ready") if x.get("drive_reel") and x["reel_id"] not in skip and long_enough(x) and not repeat(x)
              and not stale_bank(x, day.date)), None)
    if b:
        return "bank", b
    return ("reserve", reserves[0]) if reserves else (None, None)


def fill_preview(day, bank, ctl, now, times=None, late_min=60):
    """Today's lineup slots that have no reel and are still to come (or under an hour late), each with the reel that
    will fill it at post time (one reel per slot, in slot order)."""
    taken = {r.get("slot") for r in day.reels() if r.get("slot") and not r.get("reserve")}
    out, used, ser = [], set(), _slot_series(ctl, day.date, times)
    for t in (times if times is not None else lineup_times(ctl, day.date)):
        h, m = (int(x) for x in t.split(":"))
        if t in taken or now.replace(hour=h, minute=m, second=0, microsecond=0) < now - dt.timedelta(minutes=late_min):
            continue
        kind, x = pick_filler(day, bank, t, used, series=ser.get(t), now=now)
        if x:
            used.add(x["reel_id"])
        out.append({"time": t, "from": kind, "id": (x or {}).get("reel_id"), "series": (x or {}).get("series"), "hook": (x or {}).get("hook"),
                    "video": f"https://drive.google.com/file/d/{x['drive_reel']}/view" if x and x.get("drive_reel") else None})
    return out


def fill_empty_slot(day, bank, now, ctl, early_min=5, late_min=60, times=None):
    """A slot of today's lineup whose time has come and that has no reel at all (the Plan run planned fewer than the
    lineup): a ready reserve takes it, else a ready bank reel (AGENT.md 20, "A slot has no reel at all"). Fail soft:
    a day never goes quiet because a plan is missing."""
    taken = {r.get("slot") for r in day.reels() if r.get("slot") and not r.get("reserve")}
    ser = _slot_series(ctl, day.date, times)
    for t in (times if times is not None else lineup_times(ctl, day.date)):
        h, m = (int(x) for x in t.split(":"))
        at = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if t in taken or not (now - dt.timedelta(minutes=late_min) <= at <= now + dt.timedelta(minutes=early_min)):
            continue
        why = f"The {t} slot had no plan, so this reel filled it."
        kind, x = pick_filler(day, bank, t, series=ser.get(t), now=now)
        if kind in ("fresh", "reserve"):
            day.upsert(x["reel_id"], post_at=at.isoformat(), slot=t, reserve=False, reason=why)
            return day.get(x["reel_id"])
        b = x if kind == "bank" else None
        if b:
            if ctl.can_post:                  # rehearsal does not use up the bank
                bank.upsert(b["reel_id"], state="used", used_for=f"empty {t} slot", used_at=status.now().isoformat(timespec="seconds"))
            fields = {k: v for k, v in b.items() if k not in ("reel_id", "state", "updated", "reason")}
            day.upsert(b["reel_id"], **fields, post_at=at.isoformat(), slot=t, state="ready", reason=why + " From the bank.")
            return day.get(b["reel_id"])
        print(f"The {t} slot has no plan, no reserve and no bank reel: nothing to post.", file=sys.stderr)
    return None


def slots(ctl):
    return sorted(set(ctl.settings.get("slots", []) + ctl.settings.get("flex_slots", [])))


def last_slot_before(ctl, now):
    """The newest slot time that has passed (yesterday's last slot, early in the morning)."""
    past = []
    for back in (0, 1):
        d = now - dt.timedelta(days=back)
        for s in slots(ctl):
            h, m = (int(x) for x in s.split(":"))
            t = d.replace(hour=h, minute=m, second=0, microsecond=0)
            if t <= now:
                past.append(t)
    return max(past) if past else None


def clock_file(drive):
    try:
        return drive.read_json("status", "clock.json") or {}
    except Exception:
        return {}


def clock_alive(ck, ctl, now):
    """True when the Claude clock started the Post run for the newest slot that has passed (AGENT.md 4.3). Anything
    unknown or unreadable counts as not alive, so GitHub's own timer then behaves as the full backstop."""
    try:
        tick, prev = dt.datetime.fromisoformat(ck["post_tick"]), last_slot_before(ctl, now)
        return bool(prev) and tick >= prev - dt.timedelta(minutes=2)
    except Exception:
        return False


def wait_for_slot(ctl, max_wait_min=15, alive=False):
    """A run from GitHub's own timer can start shortly before a slot. Returns the minutes of "early" posting allowed.
    Clock missing its times: wait for the slot (up to 15 minutes), so the reel goes out on time: the backstop.
    Clock alive: do not wait on a paid runner; the clock posts that reel at its time, and this run leaves it alone."""
    now = status.now()
    for s in slots(ctl):
        h, m = (int(x) for x in s.split(":"))
        t = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if dt.timedelta(0) < t - now <= dt.timedelta(minutes=max_wait_min):
            if alive:
                print(f"The {s} slot is close and the clock is on time: left to the clock (no waiting on the runner).")
                return 0
            print(f"Waiting {int((t - now).total_seconds())} s for the {s} slot.")
            time.sleep((t - now).total_seconds())
            return 5
    return 5


RELEASABLE = ("Held by Harish.", "Not posted: the master switch was on Hold.")


def release_switch_holds(ctl, day, now, hours=8):
    """Harish, 19 Nov: after Resume, reels the master switch held come back by themselves (oldest first, one per run,
    as the slots allow), instead of waiting for "post now". Only reels held by the switch, only today, only within `hours`."""
    if ctl.mode != "run" or ctl.phase != "live":
        return 0
    n = 0
    for r in day.reels("held"):
        if r.get("reason") != "Not posted: the master switch was on Hold." or not r.get("post_at"):
            continue
        if now - dt.datetime.fromisoformat(r["post_at"]) <= dt.timedelta(hours=hours):
            day.upsert(r["reel_id"], state="ready", reason="Held while the switch was on Hold; released after Resume.", catch_up=True)
            n += 1
    return n


def apply_commands(ctl, day):
    """One-off commands from the Control Room (control/commands.jsonl): hold, unhold, post_now, skip."""
    for c in ctl.lines("commands.jsonl")[-80:]:
        r = day.get(c.get("reel_id", ""))
        if not r:
            continue
        cmd, st = c.get("cmd"), r.get("state")
        if cmd == "hold" and st == "ready":
            day.upsert(r["reel_id"], state="held", reason="Held by Harish.")
        elif cmd == "unhold" and st == "held" and r.get("reason") == "Held by Harish.":
            day.upsert(r["reel_id"], state="ready", reason=None)
        elif cmd == "skip" and st in ("ready", "held", "planned"):
            day.upsert(r["reel_id"], state="skipped", reason="Skipped by Harish.")
        elif cmd == "post_now" and not r.get("now_done") and (st == "ready" or (st == "held" and str(r.get("reason", "")).startswith(RELEASABLE))):
            # also releases a reel Harish held, or one that waited while the switch was on Hold; never one that failed inspection
            day.upsert(r["reel_id"], state="ready", reason=None, post_at=status.now().isoformat(timespec="seconds"), reserve=False, now_done=True)


def watch_due(ck, now, drive=None):
    """The news watch has its own job every 20 minutes by day (watch.yml, AGENT.md 10.2); the Post run reads the news
    only as a fallback, when neither that job nor an earlier Post run has read it for watch_gap_minutes (50)."""
    gap = dt.timedelta(minutes=float(_post_cfg().get("watch_gap_minutes", 50)))
    if drive is not None:
        try:
            up = str((drive.read_json("status", "radar.json") or {}).get("updated") or "")
            if up and now - dt.datetime.strptime(up, "%Y-%m-%d %H:%M IST").replace(tzinfo=status.IST) < gap:
                return False
        except Exception:
            pass
    try:
        return now - dt.datetime.fromisoformat(ck["watch_at"]) >= gap
    except Exception:
        return True


def extras(drive, ctl, ck=None, tick=False):
    now, ck = status.now(), dict(ck if ck is not None else clock_file(drive))
    ck.pop("updated", None)
    jobs = [("2-hour stats", "engine.measure", "checkpoints")]
    if watch_due(ck, now, drive):
        jobs.insert(0, ("news watch", "engine.watch", "run"))
        ck["watch_at"] = now.isoformat(timespec="seconds")
    else:
        print("news watch: read a short while ago, not repeated")
    if tick:
        ck["post_tick"] = now.isoformat(timespec="seconds")
    if tick or jobs[0][0] == "news watch":
        status.write(drive, "clock.json", ck)
    for name, mod, fn in jobs:
        try:
            getattr(__import__(mod, fromlist=[fn]), fn)(drive, ctl)
        except Exception as e:
            print(f"{name} skipped: {str(e)[:200]}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--no-wait", action="store_true")
    ap.add_argument("--skip-extras", action="store_true")
    ap.add_argument("--now", default="", help="post this made reel id at once (live phase only), outside its slot")
    ap.add_argument("--sample", default="", help="with --drive-reel: a sample plan (plans/samples/) whose reel is already in "
                                                 "Drive; it joins today and posts at once, like --now (Harish asked, 1 Dec)")
    ap.add_argument("--drive-reel", default="", help="the Drive file of the --sample reel")
    a = ap.parse_args()
    from .drive import Drive
    drive = Drive()
    ctl = Control(drive)
    if ctl.mode == "sleep":
        status.write(drive, "post.json", {"state": "asleep"})
        print("Asleep: nothing posted.")
        return
    ck, early = clock_file(drive), 5
    tick = a.no_wait and not (a.now or a.dry)   # started on time by the clock (or by hand), not by GitHub's own timer
    if not (a.no_wait or a.dry):
        t0 = time.time()
        early = wait_for_slot(ctl, alive=clock_alive(ck, ctl, status.now()))
        if time.time() - t0 > 5:
            ctl = Control(drive)                # the switch may have changed while waiting
    day, bank = Day(drive), Bank(drive)
    apply_commands(ctl, day)
    release_switch_holds(ctl, day, status.now())
    result = "nothing due"
    if a.sample and a.drive_reel:                       # a reviewed sample reel (render workflow → Drive), posted at once
        from .make import caption_of
        plan = json.loads((ROOT / a.sample).read_text(encoding="utf-8"))
        cap, comment = caption_of(plan)
        rid = plan.get("reel_id") or plan["id"]
        main_id, _, voice_id = a.drive_reel.strip().partition(",")   # "<reel id>,<no-music copy id>": the copy takes Instagram's song
        if not (day.get(rid) or {}).get("state") == "posted":
            day.upsert(rid, series=plan.get("series"), state="ready", drive_reel=main_id.strip(), caption=cap, first_comment=comment,
                       **({"drive_reel_voice": voice_id.strip()} if voice_id.strip() else {}),
                       voiced=bool((plan.get("voice") or {}).get("on")), trial=False, hook=(plan.get("package") or {}).get("cover"),
                       post_at=status.now().isoformat(timespec="seconds"), reason="Sample reel, posted now (Harish).")
            day.save()
        if any(x["reel_id"] == rid for x in bank.reels()):    # the bank's own copy of this film never posts as well
            bank.upsert(rid, state="used", used_for="sample posted", used_at=status.now().isoformat(timespec="seconds"))
            bank.save()
        a.now = rid
    if a.now:
        r = next((x for x in day.reels() if x["reel_id"] == a.now.strip()), None)
        b = None if r else next((x for x in bank.reels("ready") if x["reel_id"] == a.now.strip() and x.get("drive_reel")), None)
        if b and ctl.phase == "live":                    # a bank reel posted now: it joins today and leaves the bank
            day.upsert(b["reel_id"], **{k: v for k, v in b.items() if k not in ("reel_id", "state", "updated", "reason")},
                       post_at=status.now().isoformat(timespec="seconds"), state="ready", reason="From the bank, posted now (Harish).")
            bank.upsert(b["reel_id"], state="used", used_for="post now", used_at=status.now().isoformat(timespec="seconds"))
            r = day.get(b["reel_id"])
        if not r or not r.get("drive_reel"):
            result = f"{a.now}: not found among today's made reels"
        elif ctl.phase != "live":
            result = f"{a.now}: not posted, the phase is rehearsal"
        elif r.get("state") == "posted":
            result = f"{a.now}: already posted"
        else:
            result = f"{a.now}: " + ("posted now" if publish(drive, day, r, ctl, forced=bool(a.sample)) else "not posted (see alerts)")
    elif a.dry:
        r = next((x for x in reversed(day.reels("ready", "rehearsed", "held")) if x.get("drive_reel")), None) \
            or next((x for x in bank.reels("ready") if x.get("drive_reel")), None)
        if not r:
            result = "no made reel to test with"
        else:
            result = "dry upload ok" if publish(drive, day, r, ctl, dry=True) else "dry upload failed"
    else:
        respect, out = respect_today(drive, day.date, ctl), []
        for r in [x for x in day.reels("ready") if x.get("now_done") and x.get("drive_reel")]:      # "post now" from the Control Room
            out.append(f"{r['reel_id']}: " + deliver(drive, day, r, ctl, respect, forced=True) + " (post now)")
        r = choose(day, bank, status.now(), ctl, early_min=early)
        if r:
            out.append(f"{r['reel_id']}: " + deliver(drive, day, r, ctl, respect))
        result = "; ".join(out) or result
    if not a.dry:                                       # YouTube Shorts after Instagram; never touches Instagram (AGENT.md 5.15)
        try:
            from . import youtube
            yl = youtube.run(drive, day, ctl)
            if yl not in ("YouTube: not connected", "YouTube: nothing new"):
                result += f"; {yl}"
        except Exception as e:
            print(f"YouTube skipped: {str(e)[:160]}", file=sys.stderr)
    if day.dirty or not day.data.get("updated"):        # nothing changed: nothing to write (each Drive write is runner time)
        day.save()
    if bank.dirty or not bank.data.get("updated"):
        bank.save()
    status.write(drive, "post.json", {"last": result, "phase": ctl.phase, "switch": ctl.mode})
    print(result)
    if not (a.skip_extras or a.dry):
        extras(drive, ctl, ck, tick)
    elif tick:
        status.write(drive, "clock.json", {**{k: v for k, v in ck.items() if k != "updated"}, "post_tick": status.now().isoformat(timespec="seconds")})


if __name__ == "__main__":
    main()
