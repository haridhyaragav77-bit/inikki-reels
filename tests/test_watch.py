"""The news watch with pretend feeds: a trailer from a small film must reach the Breaking run (the "Ohm" case, 14 Nov 2026);
an official upload alone wakes it within minutes (first sources, 29 Nov 2026); off-screen industry news is labelled and
gossip left out; a fast page's name is found from its candidates.
Run: python -m tests.test_watch   (no keys, nothing fetched)"""
import datetime as dt
import sys

from engine import firsts, status, trailers, watch
from tests.test_control_room import FakeDrive


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print(("ok   " if cond else "FAIL ") + name)

    now = status.now()
    if not 8 <= now.hour < 22:                      # the watch only wakes the Breaking run in the day; pretend it is noon
        noon = now.replace(hour=12)
        status.now = lambda: noon
        now = noon
    ago = lambda m: now - dt.timedelta(minutes=m)
    news = [{"title": "‘Ohm’ Trailer: a gripping thriller", "link": "https://example.com/a", "at": ago(20), "publisher": "Cinema Express", "feed": "t", "feed_tier": None}]
    scout = [{"title": "Ohm trailer out now", "text": "Ohm trailer out now 🔥 @sunpictures #Ohm", "link": "https://www.instagram.com/chennaiist/", "at": ago(50),
              "publisher": "@chennaiist", "feed": "@chennaiist", "feed_tier": 2, "scout": "chennaiist", "post_id": "p1", "mentions": ["sunpictures"]},
             {"title": "Rain in Chennai today", "text": "Rain in Chennai today", "link": "", "at": ago(30), "publisher": "@chennaiist", "feed": "@chennaiist",
              "feed_tier": 2, "scout": "chennaiist", "post_id": "p2", "mentions": []}]
    fired = []
    watch.fetch = lambda feed: []
    firsts.read = lambda *a, **k: []
    watch.fire_breaking = lambda text: fired.append(text) or "woke the Breaking run"
    src = watch.load_sources()

    # 1. Two trusted sources (a fast page and a newspaper) on a small film's trailer: wakes the Breaking run.
    d = FakeDrive()
    watch.scout_items = lambda s, report, **k: list(scout) + list(news)
    radar = watch.run(d)
    st = next((s for s in radar["stories"] if s["key"] == "f|ohm|trailer"), None)
    check("a film's trailer is one story across sources", st and len(st["publishers"]) == 2)
    check("a trailer with 2 trusted sources wakes the Breaking run", len(fired) == 1 and "Ohm" in fired[0])
    check("the film goes on the trailer wanted list with the tagged account", "sunpictures" in str(d.read_json("status", "trailers_wanted.json") or d.files))
    study = d.read_json("status", "scouts.json")
    pg = study["pages"]["chennaiist"]
    check("the study counts posts, film posts and named accounts", pg["posts"] == 2 and pg["film_posts"] == 1 and pg["mentions"].get("sunpictures") == 1)
    check("the study knows the fast page was first, by 30 minutes", pg["first"] == 1 and pg["lead_min"] == [30])
    watch.run(d)
    check("the same story never wakes it twice", len(fired) == 1)

    # 2. One fast page alone that names the film's official account: enough for a drop.
    fired.clear()
    d = FakeDrive()
    watch.scout_items = lambda s, report, **k: [scout[0]]
    watch.run(d)
    check("one fast page naming the official account wakes it", len(fired) == 1)

    # 3. One fast page alone, no official account named: a signal on the radar only.
    fired.clear()
    d = FakeDrive()
    watch.scout_items = lambda s, report, **k: [{**scout[0], "text": "Ohm trailer out now", "mentions": []}]
    radar = watch.run(d)
    check("an unconfirmed post stays a signal", not fired and radar["stories"])

    # 4. First source: the official upload alone wakes it at once, and the news that follows joins the same story.
    fired.clear()
    d = FakeDrive()
    up = {"title": "Train - Official Trailer | Vijay Sethupathi | Mysskin", "text": "Train - Official Trailer | Vijay Sethupathi | Mysskin",
          "link": "https://www.youtube.com/watch?v=x1", "at": ago(12), "publisher": "Saregama Tamil", "feed": "Saregama Tamil", "feed_tier": 1,
          "official": True, "first": "youtube", "kind": "trailer", "film": "Train", "first_score": 5, "names_hint": ["Vijay Sethupathi"]}
    firsts.read = lambda *a, **k: [up]
    watch.scout_items = lambda s, report, **k: []
    radar = watch.run(d)
    st = next((x for x in radar["stories"] if x["key"] == "f|train|trailer"), None)
    check("an official upload alone wakes the Breaking run", len(fired) == 1 and "FIRST SOURCE" in fired[0] and "x1" in fired[0])
    check("the story keeps the official upload time and channel", st and st.get("official_by") == "Saregama Tamil" and st.get("fired_by") == "first source")
    watch.scout_items = lambda s, report, **k: [{"title": "Train trailer: Vijay Sethupathi and Mysskin reunite", "link": "https://example.com/t", "at": ago(2),
                                                 "publisher": "The Times of India", "feed": "t", "feed_tier": None}]
    radar = watch.run(d)
    st = next((x for x in radar["stories"] if x["key"] == "f|train|trailer"), None)
    check("later news joins the official story, which never wakes it twice", st and len(st["publishers"]) == 2 and len(fired) == 1)
    check("the radar keeps the official title", st and st["title"].startswith("Train - Official Trailer"))

    # 5. An official upload from hours ago (seen late) goes on the radar but does not wake it.
    fired.clear()
    d = FakeDrive()
    firsts.read = lambda *a, **k: [{**up, "at": ago(400)}]
    watch.scout_items = lambda s, report, **k: []
    radar = watch.run(d)
    check("a stale official upload does not wake it", not fired and radar["stories"])
    firsts.read = lambda *a, **k: []

    # 6. Off-screen industry news is labelled; gossip is left out.
    d = FakeDrive()
    watch.scout_items = lambda s, report, **k: [
        {"title": "Sun NXT bags OTT rights of Suriya's next for a record price", "link": "", "at": ago(30), "publisher": "The Hindu", "feed": "t", "feed_tier": None},
        {"title": "Dhanush and Aishwarya divorce: what we know", "link": "", "at": ago(30), "publisher": "The Hindu", "feed": "t", "feed_tier": None}]
    radar = watch.run(d)
    check("an OTT rights deal is off-screen industry news", any(x.get("industry") == "deals" for x in radar["stories"]))
    check("gossip never reaches the radar", not any("divorce" in x["title"].lower() for x in radar["stories"]))

    # 7. A fast page's post is film news only with a film word or a known name.
    w = src.get("watch") or {}
    check("politics that says 'announced' is not a film post", not watch.is_film_post({"text": "The DMK announced its support for the bill"}, w))
    check("a trailer post is a film post", watch.is_film_post({"text": "Train trailer out now"}, w))

    # 8. A fast page with candidate names: the one Instagram knows is kept.
    def fake_page(ig, acct, **k):
        if acct == "updatemachi":
            return {"data": [{"caption": "hello"}]}               # a real account, but not a page that posts every day
        if acct != "update_machi":
            raise Exception("Invalid user id")
        return {"data": [{"caption": f"Post {n} trailer"} for n in range(6)]}
    real_page, trailers.page = trailers.page, fake_page
    found, rep = {}, {}
    watch.resolve_scouts({"scouts": [{"name": "Update Machi", "try": ["updatemachi", "update_machi", "updatemachi_"]}]}, None, found, rep, "2026-11-29")
    trailers.page = real_page
    check("the fast page's real name is found and kept", found["Update Machi"]["account"] == "update_machi" and "found as @update_machi" in str(rep))
    check("an account with almost no posts is not taken for the page", found["Update Machi"]["thin"] == ["updatemachi"])
    check("a found page is read from then on", [x["account"] for x in watch.scout_list({"scouts": [{"name": "Update Machi", "try": ["x"]}]}, found)] == ["update_machi"])

    # 9. Heat (Harish, 29 Nov): what people already like. A fast-page film post liked far faster than the page's usual, with a
    #    big name or a breaking word, wakes the Breaking run (it still verifies); a cold one stays on the radar.
    from engine import firsts as F
    batch = [{"_v": v} for v in (10, 12, 11, 9, 60)]
    F.heat_batch(batch)
    check("heat is against the page's own usual", batch[-1]["heat"] > 4 and 0.8 < batch[1]["heat"] < 1.3)
    fired.clear()
    d = FakeDrive()
    hotp = {"title": "Jana Nayagan release date out", "text": "Jana Nayagan release date out! Thalapathy Vijay #JanaNayagan", "link": "https://www.instagram.com/update.machi/",
            "at": ago(25), "publisher": "@update.machi", "feed": "@update.machi", "feed_tier": 2, "scout": "update.machi", "post_id": "u1",
            "mentions": [], "likes": 4200, "comments": 300, "heat": 3.4}
    watch.scout_items = lambda s, report, **k: [hotp]
    radar = watch.run(d)
    st = radar["stories"][0]
    check("a hot, important post wakes the Breaking run, marked HOT", len(fired) == 1 and "HOT" in fired[0] and st.get("fired_by") == "hot")
    check("heat raises the story's rank", st.get("heat") == 3.4 and st["rank"] > st["score"])
    fired.clear()
    d = FakeDrive()
    watch.scout_items = lambda s, report, **k: [{**hotp, "post_id": "u2", "heat": 0.9, "likes": 200}]
    watch.run(d)
    check("a cold post does not wake it", not fired)
    pg = {"liked": [["a", "2026-11-28", "box office", 2.4, 900], ["b", "2026-11-28", "box office", 2.0, 800],
                    ["c", "2026-11-28", "trailer", 1.1, 300], ["d", "2026-11-29", "trailer", 1.3, 400], ["e", "2026-11-29", "ott", 0.5, 90]]}
    lk = watch.liked_by_kind(pg, today="2026-11-29")
    check("what people like is worked out by kind, hottest first", lk[0][0] == "box office" and [k for k, _, _ in lk] == ["box office", "trailer"])

    # 10. The first-source title reader.
    check("a film is read from an official title", firsts.film_of("Train - Official Trailer | Vijay Sethupathi") == "Train"
          and firsts.film_of("Kombendhi - Video Song | Scene | Suriya") == "Scene" and firsts.kind_of("Makkal Kaavalan - Release Date Announcement") == "release date")
    check("a channel that posts other languages counts only Tamil", not firsts.tamil_ok("Hanuman Ansh | Telugu Trailer", "Hanuman Ansh", {"lang": "tamil"}, set())
          and firsts.tamil_ok("Moonwalk - Official Trailer (Tamil)", "Moonwalk", {"lang": "tamil"}, set()))
    print("\nALL PASSED" if ok else "\nFAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
