"""Does Instagram read our Trial Reel setting at all? (Harish, 30 Nov: reels sent as Trial Reels landed on the grid.)
Publishes NOTHING: it only opens empty reel containers (they expire by themselves) with a deliberately wrong trial value.
If Instagram answers with an error about it, the setting is read on that route and version; if it answers with an id,
the setting is silently ignored there.
    python -m engine.trialcheck"""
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
    print("Read: an ERROR naming trial_params or graduation_strategy means Instagram reads the setting there; "
          "'accepted' with a wrong value means it is ignored there.")


if __name__ == "__main__":
    main()
