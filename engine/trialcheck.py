"""Does Instagram read our Trial Reel setting at all? (Harish, 30 Nov: reels sent as Trial Reels landed on the grid.)
Publishes NOTHING: it only opens empty reel containers (they expire by themselves) with a deliberately wrong trial value.
If Instagram answers with an error about it, the setting is read on that route and version; if it answers with an id,
the setting is silently ignored there.
    python -m engine.trialcheck
    python -m engine.trialcheck --post <drive file id>   one test Trial Reel, posted by hand only (Harish, 30 Nov)"""
import json

import requests

from .instagram import Instagram, ROUTES


def try_one(base, version, uid, token, how, value):
    p = {"media_type": "REELS", "upload_type": "resumable", "caption": "test (never published)", "access_token": token}
    if how == "json-string":
        p["trial_params"] = json.dumps({"graduation_strategy": value})
        r = requests.post(f"{base}/{version}/{uid}/media", data=p, timeout=60)
    elif how == "json-body":
        p["trial_params"] = {"graduation_strategy": value}
        r = requests.post(f"{base}/{version}/{uid}/media", json=p, timeout=60)
    else:                                                   # bracket form: trial_params[graduation_strategy]=...
        p["trial_params[graduation_strategy]"] = value
        r = requests.post(f"{base}/{version}/{uid}/media", data=p, timeout=60)
    try:
        j = r.json()
    except ValueError:
        j = {"raw": r.text[:200]}
    if "error" in j:
        e = j["error"]
        return f"ERROR {e.get('code')}/{e.get('error_subcode')}: {str(e.get('message'))[:160]}"
    return f"accepted (container {j.get('id')})"


def main():
    ig = Instagram()
    print(f"account route in use: {ig.route} ({ig.base}), version {ig.version}")
    for name, base in ROUTES.items():
        for version in ("v23.0", "v25.0", "v26.0"):
            for how in ("json-string", "json-body", "brackets"):
                print(f"{name:16} {version} {how:11} wrong value -> {try_one(base, version, ig.user_id, ig.token, how, 'NOT_A_VALUE')}")
    for version in ("v23.0", "v25.0"):
        print(f"facebook_login   {version} valid value SS_PERFORMANCE, no share_to_feed -> "
              f"{try_one(ROUTES['facebook_login'], version, ig.user_id, ig.token, 'json-string', 'SS_PERFORMANCE')}")
    base = ROUTES["facebook_login"]
    for version in ("v23.0", "v25.0"):
        r = requests.get(f"{base}/{version}/{ig.user_id}/media", params={"fields": "id,permalink,timestamp,media_product_type,is_shared_to_feed",
                         "limit": 4, "access_token": ig.token}, timeout=60).json()
        for m in r.get("data", []):
            print(f"recent {version}: {m.get('timestamp')} {m.get('permalink')} product={m.get('media_product_type')} shared_to_feed={m.get('is_shared_to_feed')}")
            for f in ("trial_params", "is_trial", "is_trial_reel", "trial_reel_status", "graduation_strategy"):
                j = requests.get(f"{base}/{version}/{m['id']}", params={"fields": f, "access_token": ig.token}, timeout=60).json()
                print(f"    field {f}: {str(j.get('error', {}).get('message') if 'error' in j else j)[:150]}")
        if "error" in r:
            print(f"recent {version}: error {str(r['error'].get('message'))[:150]}")
    print("Read: an ERROR naming trial_params or graduation_strategy means Instagram reads the setting there; "
          "'accepted' with a wrong value means it is ignored there.")


def post_test(drive_id):
    """Posts one made reel again as a Trial Reel, the same way the Post run does, and reads back how Instagram filed it."""
    from .drive import Drive
    from .settings import OUT
    ig = Instagram()
    local = Drive().download(drive_id, str(OUT / "trial-test.mp4"))
    cid = ig.create_reel(local, "Trial Reel test #iNiKKiReels", thumb_offset_ms=2600, trial="SS_PERFORMANCE")
    ig.wait_ready(cid)
    mid, info = ig.publish(cid, trial=True)
    m = ig.get(mid, fields="permalink,media_product_type,is_shared_to_feed")
    print(f"posted {m.get('permalink')} product={m.get('media_product_type')} shared_to_feed={m.get('is_shared_to_feed')} "
          "(a real Trial Reel reads shared_to_feed False, like the Top Gun trial)")


def post_test_url(drive_id):
    """The same test, but Instagram fetches the video from a link (Meta's own Trial Reel examples use video_url, not the
    direct upload). The Drive file is readable by link only for the minute this takes; the link is removed after."""
    import time
    from .drive import Drive
    from .instagram import TRIAL_VERSION, InstagramError
    ig, d = Instagram(), Drive()
    perm = d.svc.permissions().create(fileId=drive_id, body={"type": "anyone", "role": "reader"}, supportsAllDrives=True).execute()
    try:
        url = f"https://drive.usercontent.google.com/download?id={drive_id}&export=download&confirm=t"
        j = ig.post_v(TRIAL_VERSION, f"{ig.user_id}/media", media_type="REELS", video_url=url, caption="Trial Reel test 2 #iNiKKiReels",
                      share_to_feed="false", trial_params=json.dumps({"graduation_strategy": "SS_PERFORMANCE"}))
        cid = j["id"]
        for _ in range(60):
            st = ig.get(cid, fields="status_code,status")
            if st.get("status_code") == "FINISHED":
                break
            if st.get("status_code") in ("ERROR", "EXPIRED"):
                raise InstagramError(f"Instagram could not fetch or process it: {st}")
            time.sleep(8)
        mid, _ = ig.publish(cid, trial=True)
        m = ig.get(mid, fields="permalink,media_product_type,is_shared_to_feed")
        print(f"posted (from a link) {m.get('permalink')} product={m.get('media_product_type')} shared_to_feed={m.get('is_shared_to_feed')}")
    finally:
        d.svc.permissions().delete(fileId=drive_id, permissionId=perm["id"], supportsAllDrives=True).execute()
        print("the Drive link was removed again")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == "--post-url":
        post_test_url(sys.argv[2])
        sys.exit(0)
    if len(sys.argv) > 2 and sys.argv[1] == "--post":
        post_test(sys.argv[2])
    else:
        main()
