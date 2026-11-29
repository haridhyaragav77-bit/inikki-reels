# News speed: why we were late, what the fast pages do, what changed (Priority 3, 29 Nov 2026)

## In short
1. The official upload is the news. On 27 Nov the Train trailer went up on Saregama Tamil's YouTube channel at 17:03. The
   first news site had it at 17:15. Our watch saw it at 21:31, 4 h 28 min late, and never woke the Breaking run.
2. Why: the watch only ran with the 8 posts (gaps of up to 3 hours, none from 21:30 to 08:30), it waited for news sites
   (the list of official channels was empty), and it needed 2 trusted sources before 22:00.
3. Chennaiist is a Chennai city page, not a film desk: about 18 posts a day, few of them film news, and late on most film
   stories. It was first once in 15 days (a ₹100 crore milestone, 2 days ahead).
4. Karanta and Update Machi: not readable yet. Live check on 29 Nov: no likely Karanta name exists on Instagram; an
   account @updatemachi exists but has almost no posts, so it is probably not the page. Harish: please send both exact names.
5. Built today: a watcher of first sources (34 official YouTube channels, official Instagram accounts), the watch every
   20 minutes, an official upload as its own proof, and off-screen industry news.

## Our own speed (from the live radar, 20-29 Nov)
| Story | Official upload | First news site | Our watch saw it | Breaking run woken? |
| --- | --- | --- | --- | --- |
| Train trailer | Saregama Tamil, 27 Nov 17:03 | Only Kollywood 17:15 | 21:31 (4 h 28 min) | No: one trusted source before 22:00 |
| Moonwalk trailer | (channel not on our list) | DT Next, 27 Nov 18:17 | 00:42 next day (6 h 25 min) | No |
| 'Scene' OTT date | (not on YouTube) | Menafn, 25 Nov 13:09 | 17:00 (3 h 51 min) | No |
| 'Arasan' glimpse (Anirudh story) | (not found) | The Times of India, 28 Nov 13:49 | 15:30 (1 h 41 min) | No: one trusted source |
| 'Sonnental' teaser | (not Tamil) | The Hindu, 28 Nov 17:11 | 18:00 (49 min) | No |
| Navoria teaser | Saregama Tamil, 20 Nov 19:00 | The Times of India, 26 Nov 13:50 | 26 Nov 15:30 (6 days) | No |
| Hello Kadhal trailer | Think Music India, 23 Nov 18:00 | (not on the radar) | never | No |

None of the 30 stories on the radar on 29 Nov had been sent to the Breaking run. Measured from Drive `status/radar.json`
and the channels' own public feeds.

## Chennaiist (studied since 14 Nov, Drive `status/scouts.json`)
- 266 posts in 15 days; 20 were counted as film news, and the newest three of those were politics, cricket and a temple
  donation that happened to say "announced". The count was too generous; from today a post is film news only with a film
  word (trailer, box office, OTT, release, actor ...) or a known name.
- First with a story 1 time out of 5 stories it shared with the news feeds (Mammootty's first ₹100 crore film, 26 Nov
  09:47, two days before The Times of India). On the other 4 it was 2.5 to 9 days behind (long-running box office stories).
- It named an official account only once in 15 days, so it is a weak pointer to the studios' accounts.
- Verdict: keep it as a signal for big box office milestones; it is not where trailers break first.

## Karanta and Update Machi
- Their exact Instagram names could not be confirmed here: Instagram does not open from the Workshop computer, and a web
  search found no page by either name.
- The watch now holds a few likely names for each (`sources.yaml` `scouts`: karanta, karanta.in, karanta_official ...;
  updatemachi, update_machi, updatemachi_ ...). Once a day it asks Instagram for each; the first one that works is kept
  (Drive `status/scouts.json`, "found") and read at every pass from then on. The weekly brief and the Control Room
  (Insights → Fast pages study) say when a name is still not found. Harish: if neither is found by tomorrow, say the exact
  name in the Control Room chat (one line), and it goes into `sources.yaml`.
- Live check on GitHub, 29 Nov 18:51 (nothing saved or posted): none of the 5 Karanta names is known to Instagram;
  @updatemachi exists but gave 1 post with a caption, which is not a page that posts every day. So a name now counts only
  with at least 3 recent posts, and the Control Room says "exists but has almost no posts".
- Business pages only: Instagram's API reads public business and creator accounts. A personal account cannot be read.
- Their numbers (film posts, how many minutes after the official upload they post a drop) fill in from the first week.

## What fast pages do that we did not
They watch the official accounts and repost the drop within minutes, with the official poster or the video. The radar
shows the same order every time: the studio's or label's upload first, then fast pages and news sites. So the fastest
source is the official channel itself, and it can be read for free (YouTube's public feed, no key). Film publicists post on
X first, but X has no free reading, so it is not watched.

## What changed (29 Nov)
| Change | Where |
| --- | --- |
| First sources: 34 official YouTube channels (studios, music labels, streaming services), every pass; 6 official Instagram accounts a pass, in turn | `engine/firsts.py`, `sources.yaml` `first_sources` |
| An official upload is its own proof: a trailer, teaser, first look or release date of a Tamil film with a big name or on the release calendar wakes the Breaking run within 3 hours of the upload, with the link | `engine/watch.py`, `runs/breaking.md`, plan check `lead.first_source` |
| The watch every 20 minutes, 05:00-23:40, started by the metronome; the Post run reads the news only if the watch has not run for 50 minutes | `.github/workflows/watch.yml`, `runs/renew/tasks.json`, `engine/post.py` |
| Wakes: up to 3 a day (was 2), 07:00-23:00 (was 08:00-22:00) | `sources.yaml` `watch` |
| Off-screen industry news: deals, money, projects, people, rules; never gossip or politics; its own section in the brief | `sources.yaml` `watch.industry`, `engine/brief.py` |
| Fast pages: Karanta and Update Machi added; names found by the Engine; a stricter film-post count; minutes after the official upload | `engine/watch.py` |

With these, the Train trailer would have been seen by 17:20 on 27 Nov and the Breaking run woken with the official link.

## Still open
- Karanta and Update Machi exact names (above). The same live check: all 34 official channels answered; 6 official
  Instagram accounts read in one pass; both industry news searches answered (23 and 7 stories).
- Each wake is one Breaking run (a Claude run); at most 3 a day.
- Studios that post only on X or a star's personal account are not first sources yet.
