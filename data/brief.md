# Brief · refresh run · 2026-11-30 (written 2026-11-30 16:12 IST)

Switch: **run** · Phase: **live** · Respect mode: **off** · Approval: autopilot
Control Room settings copied to data/control/: switch.json, overrides.yaml, feedback.jsonl, commands.jsonl

## To do
1. Breaking check: the top stories are below.
2. Fresh evening updates (Harish, 19 Nov): rewrite the movie-updates plans for 18:00 in plans/2026-11-30/ with news from today (since the morning run): new films, new numbers, new announcements, checked in 2 sources, variety rule. Keep a morning plan only if it is still the day's strongest story. Same file name per slot, so Make renders the new one.
3. Breakdown bank: 0 of 4 ready. Add 1 breakdown plan to plans/bank/.
4. Feedback: nothing new.
5. Write the daily digest (6 lines, each one fact in 12 words at most, AGENT.md 16.4) to data/out/digest.md.

## Harish's standing rules (set in the Control Room; follow them in every plan, AGENT.md 8.4)
- every series: When posting always use "#" captions as #fyp #trending #viral #explorepage #reels (2026-11-13)
- breaking-news: Make sure there are gradrail for images picked and avoid risks of random images being picked (2026-11-13)
- film-breakdown: Make music sublte and less louder than the voiceover, make voice over more natural and paced for people to understand and loud and clear but don't compromise the music either make them play well together. (2026-11-13)
- film-breakdown: A reel may make several points, but each point must be clear, focused and worth the viewer's time, stated in plain words (e.g. 'In the film, Maara is an Air Force officer. In real life, Captain G.R. Gopinath was an Army officer.'), and the viewer must know what the reel is about from the hook. (2026-11-20)
- film-breakdown: Motion graphics are made fresh for each reel like the Joker and F1 samples, and each screen shows exactly what that line says; the visual must suit the subject (a person gets a person-style visual such as a portrait card with name and role, never axonometric grids or diagrams used just because they  (2026-11-20)
- film-breakdown: When naming the real person behind a character, introduce them simply with who they are (e.g. 'Bommi is based on Bhargavi, Gopinath's wife') so the name never feels strange. (2026-11-20)
- film-breakdown: The loop is seamless: the last spoken line flows straight into the hook with no extra bridging line, and a reel never ends on a dangling word like 'yenna'. (2026-11-20)
- film-breakdown: No word may be said twice in a row in the script or the ElevenLabs voice; listen back to the finished voice track and redo any line where a word repeats. (2026-11-20)
- movie-recommendations: Make reels slightly longer, match the reading pace of a person to the reel and secondly add a motion graphics of the plot of the movie and extend length of reel accordingly so ppl get excited about the plot of each movie also without any spoilers (2026-11-13)
- movie-review: Change series to be more direct of its content which is movie review, people may skip thinking it's something else and use the actors make sure a popular element like the actors face, post is on the first fram and make it feel richer for the visual hook and interesting visual desings to it make the  (2026-11-13)

## Today (use it in hooks and titles; AGENT.md 10.5)
Monday 30 Nov 2026 · back to work, short attention · season: Chennai rains (north-east monsoon)
Words that fit each slot's hour: 08:30 morning: TODAY / THIS WEEK · 11:00 morning: TODAY / THIS WEEK · 12:30 afternoon: TONIGHT / AFTER WORK · 18:00 evening: TONIGHT · 20:00 evening: TONIGHT · 21:30 late night: LATE NIGHT / BEFORE YOU SLEEP
Title angles for today (fill {N} and {FILM}; a film in today's news makes the strongest tie-in): RAINY NIGHT: {N} FILMS | MAZHAI + MOVIE: {N} PICKS | ONE FILM TO FIX YOUR MONDAY | MONDAY NIGHT: {N} EASY WATCHES

## Series settings changed in the Control Room (these win over the series file; AGENT.md 6.5)
- artwork-quote: per_day = 0
- film-breakdown: per_day = 2; slots = ["20:00", "21:30"]
- movie-updates: per_day = 4; slots = ["08:30", "11:00", "12:30", "18:00"]
- trailer-breakdown: status = "live"

## Releases and reviews (knowledge/releases.yaml: every Tamil release in the next 8 weeks; AGENT.md 10.5)
Calendar: 13 film(s) in the next 21 days: Benz 12-01 (tentative), Mental Manadhil 12-01 (tentative), Un Varugaikkaga Anandhi 12-01 (tentative), Valli Mayil 12-01 (tentative), The Proof 12-03 (tentative), Hello Kadhal 12-04, Hide And Silk 12-04 (tentative), Makkal Kaavalan 12-04, Scene 12-04, Train 12-04, Mr. Bhaarath 12-11 (tentative), Dhruva Natchathiram: Chapter One - Yuddha Kaandam 12-15 (tentative).
News that may move a date (check in 2 sources; if it moved, change the date in releases.yaml, the history is kept by code):
- Scene (calendar: 2026-12-04): "'Scene' OTT release date confirmed: When and where to stream Suriya, Nazriya, and Naslen starrer"
- Scene (calendar: 2026-12-04): "Scene OTT Release Date: சூர்யாவின் 'சீன்' ஓடிடி ரிலீஸ் தேதி அறிவிப்பு.. எப்போ, எந்த தளத்தில் பார்க்கலாம்?"
Releasing TOMORROW: Benz, Mental Manadhil, Un Varugaikkaga Anandhi, Valli Mayil. One 'releases tomorrow' news reel today (breaking-news Flash look: title, date, team, fact) in an evening slot, unless the Plan run already made one.
REVIEWS DUE (they stay on even when extras are off):
- TRUSTED REVIEW (trusted-review) for Delivery Boy (out 3 day(s) ago, window ends on day 4)
- TRUSTED REVIEW (trusted-review) for Minnum Oar Iravu (out 3 day(s) ago, window ends on day 4)
- TRUSTED REVIEW (trusted-review) for Mouna Mozhigal (out 3 day(s) ago, window ends on day 4)
Trusted Review: only when at least 3 of these have reviewed the film: Baradwaj Rangan, Prashanth Rangaswamy, Sudhir Srinivasan. Slots 17:00, then 18:00; at most 2 a day (the oldest release first, the rest the next day). Too few in: wait, and say so in the digest.
Too late, skipped (do not plan them): Minnum Oar Iravu (Quick), Mouna Mozhigal (Quick). A Quick Review posts on release day only; a Trusted Review only inside its window.

## What the channels we study teach (AGENT.md 10.3)
Breakdowns lead with one specific detail or a true story (AGENT.md 5.7). Patterns, in our words: lab/study/patterns.md. Their best recent shorts: data/study/channels.md. Never copy their wording or order; check any story in 2 trusted sources and credit the original interview.
Digest 'Needs you' line: 2 short(s) to study, command in Drive requests/study_to_get.md (same laptop helper).

## Films the updates covered in the last 3 days (pick other films unless there is real new news; lead.film, lead.new_event)
- avengers-doomsday · delivery-boy · hello-kadhal · jailer-2 · makkal-kaavalan · moonwalk · moonwalk-yogi-babu · mouna-mozhigal · om · om-second-weekend · om-week-one · raawadi · scene · suriya-comeback · suriya-three-200cr · train · vijay-sethupathi-emmys
Today: at least 3 different films, and one update from outside the top films (smaller film, OTT drop, another-language or Hollywood release in Tamil Nadu, industry story). Use the news watch's lower-ranked stories too.

## Breakdown designs used lately (the next breakdown names another kit in "design" and a different build; AGENT.md 5.8)
- 2026-11-30-breakdown-soorarai-pottru-real-gopinath: kit spotlight · versus → scene → chain → quote
- 2026-11-30-breakdown-pariyerum-perumal-real-karuppi: kit paper · quote → scene → chain → detail
- 2026-11-29-breakdown-taxi-driver-unwritten-line: kit neon · scene → source → scene → chain
- 2026-11-29-breakdown-matrix-will-smith-no: kit blueprint · scene → timeline → scene
- Cooling now (refused in the next breakdown): versus (used in 2026-11-30-breakdown-soorarai-pottru-real-gopinath)
- Hero visual drawn for the film: scene (the scene builder, templates/README.md), or board, climb, track, layers, detail.

## Breakdown films already done (engine/history.py; the plan check refuses a repeat)
- Breakdown films already done (32; the plan check refuses them again, except a declared part 2/3 within a week): 96, Amaran, Anbe Sivam, Aramm, F1, Jai Bhim, Jigarthanda, Joker, Kaithi, Karnan, Maaveeran, Maharaja, Master, Memento, Mission: Impossible – Fallout, Parasite, Pariyerum Perumal, Peranbu, Pizza, Ratsasan, Se7en, Soodhu Kavvum, Soorarai Pottru, Taxi Driver, Thani Oruvan, The Prestige, The Shawshank Redemption, Viduthalai, Vikram, Vikram Vedha, Virumaandi, Whiplash

## Trending songs (data/music/trending.json; first choice for music when the mood fits: track = key, from = hook_at; AGENT.md 5.4)
- song_adiye_sonali · Adiye Sonali (A.R. Ameen single) (A.R. Ameen single) · mood confident_mid, tension_pulse · hook_at 36.4 s · used 0x
- song_bullet_song · Bullet Song (The Warrior) (The Warrior) · mood upbeat_percussive, stinger · hook_at 40.9 s · used 0x
- song_don_u_don_u_don_u · Don'u Don'u Don'u (Maari) (Maari) · mood confident_mid, upbeat_percussive · hook_at 105.7 s · used 0x
- song_pavazha_malli · Pavazha Malli (Sai Abhyankkar single) (Sai Abhyankkar single) · mood upbeat_percussive, confident_mid · hook_at 120.0 s · used 0x
- song_pesamale · Pesamale (independent single (Siri Xander, Arra Aria Khayal)) · mood emotional_build, confident_mid · hook_at 69.4 s · used 0x
- song_tum_tum · Tum Tum (Enemy) (Enemy) · mood upbeat_percussive, confident_mid · hook_at 142.5 s · used 0x
- song_god_mode · God Mode (Karuppu) (Karuppu) · mood confident_mid, stinger · hook_at 44.9 s · used 2x
- song_monica · Monica (Coolie) (Coolie) · mood upbeat_percussive, confident_mid · hook_at 74.9 s · used 4x
- song_mutta_kalakki · Mutta Kalakki (Youth) (Youth) · mood confident_mid, tension_pulse · hook_at 95.7 s · used 3x
- song_oorum_blood · Oorum Blood (Dude) (Dude) · mood confident_mid, tension_pulse · hook_at 94.2 s · used 3x
- song_pattampoochi · Pattampoochi (Vishwanath & Sons) (Vishwanath & Sons) · mood upbeat_percussive, stinger · hook_at 161.5 s · used 3x
- song_raga_of_revenge · Raga of Revenge (DC) (DC) · mood confident_mid, upbeat_percussive · hook_at 87.8 s · used 5x

## Today's slots (2026-11-30)
| time | series | template | notes |
| --- | --- | --- | --- |
| - | guess-the-movie | paused |  |
| 08:30 | movie-updates | bulletin | voice: case by case, 15-30 s |
| 11:00 | movie-updates | bulletin | voice: case by case, 15-30 s |
| 12:30 | movie-updates | bulletin | voice: case by case, 15-30 s |
| 18:00 | movie-updates | bulletin | voice: case by case, 15-30 s |
| 20:00 | film-breakdown | stage | voice, 50-90 s |
| 21:30 | film-breakdown | stage | voice, 50-90 s |

## Pictures for the approved looks (AGENT.md 5.11, skill plan-reel)
Breakdowns, updates, Watch This Next, reviews and breaking use official YouTube frames and posters, which the Engine fetches itself: an asset {"src": "engine/.cache/stills/<film>/<YouTube id>_maxres2.jpg"} (maxresdefault, maxres1, maxres2 or maxres3), or a poster with "fetch": {"url": ...}. Any film works; no film waits for the library. The YouTube ids of the trailers below are in their grid names, e.g. Kaithi [g79CvhHaj5I].

## Trailers in the clip library (older looks: Guess the Movie, Artwork; and trailer ids for the frames above)
- Lubber Pandhu (trailer, 50 shots, grid: clip-library/sheets/Lubber Pandhu - trailer [oP88LHBukW8].jpg)
- Master (trailer, 50 shots, grid: clip-library/sheets/Master - trailer [1_iUFT3nWHk].jpg)
- Maaveeran (trailer, 50 shots, grid: clip-library/sheets/Maaveeran - trailer [EcNACt-LOi0].jpg)
- Amaran (trailer, 40 shots, grid: clip-library/sheets/Amaran - trailer [hylIXfZeB4c].jpg)
- Jailer (trailer, 37 shots, grid: clip-library/sheets/Jailer - trailer [Y5BeWdODPqo].jpg)
- Leo (trailer, 36 shots, grid: clip-library/sheets/Leo - trailer [Po3jStA673E].jpg)
- Virumaandi (trailer, 42 shots, grid: clip-library/sheets/Virumaandi - trailer [RVN_g9XYUsY].jpg)
- Pizza (trailer, 40 shots, grid: clip-library/sheets/Pizza - trailer [1ORbkrHs5JU].jpg)
- Soodhu Kavvum (trailer, 33 shots, grid: clip-library/sheets/Soodhu Kavvum - trailer [JwDc_9J9QqI].jpg)
- Vikram Vedha (trailer, 50 shots, grid: clip-library/sheets/Vikram Vedha - trailer [eLucCWmf6V4].jpg)
- 96 (trailer, 39 shots, grid: clip-library/sheets/96 - trailer [r0synl-lI4I].jpg)
- Karnan (trailer, 37 shots, grid: clip-library/sheets/Karnan - trailer [pgfUzQ8nzBY].jpg)
- Viduthalai Part 1 (trailer, 41 shots, grid: clip-library/sheets/Viduthalai Part 1 - trailer [GYeSfq_bj_M].jpg)
- Maharaja (trailer, 26 shots, grid: clip-library/sheets/Maharaja - trailer [Otcr-vRuaQs].jpg)
- Jai Bhim (trailer, 50 shots, grid: clip-library/sheets/Jai Bhim - trailer [Gc6dEDnL8JA].jpg)
- Soorarai Pottru (trailer, 35 shots, grid: clip-library/sheets/Soorarai Pottru - trailer [fa_DIwRsa9o].jpg)
- Pariyerum Perumal (trailer, 30 shots, grid: clip-library/sheets/Pariyerum Perumal - trailer [GMNsUxJe4R4].jpg)
- Aaranya Kaandam (trailer, 33 shots, grid: clip-library/sheets/Aaranya Kaandam - trailer [haI-Rq8PX3g].jpg)
- Super Deluxe (trailer, 36 shots, grid: clip-library/sheets/Super Deluxe - trailer [3-Xq_Zz3nPA].jpg)
- Vikram (trailer, 25 shots, grid: clip-library/sheets/Vikram - trailer [OKBMCL-frPU].jpg)
- Ratsasan (trailer, 50 shots, grid: clip-library/sheets/Ratsasan - trailer [GsrN7rNch9Y].jpg)
- Jigarthanda (trailer, 39 shots, grid: clip-library/sheets/Jigarthanda - trailer [_T8n-EHr4ZE].jpg)
- Kaithi (trailer, 24 shots, grid: clip-library/sheets/Kaithi - trailer [g79CvhHaj5I].jpg)
- Mission: Impossible – Fallout (trailer, 50 shots, grid: clip-library/sheets/Mission  Impossible – Fallout - trailer [wb49-oV0F78].jpg)
- The Matrix (trailer, 34 shots, grid: clip-library/sheets/The Matrix - trailer [vKQi3bBA1y8].jpg)
- Avengers: Endgame (trailer, 22 shots, grid: clip-library/sheets/Avengers  Endgame - trailer [ee1172yeqyE].jpg)
- Top Gun: Maverick (trailer, 50 shots, grid: clip-library/sheets/Top Gun  Maverick - trailer [giXco2jaZ_4].jpg)
- F1 (trailer, 50 shots, grid: clip-library/sheets/F1 - trailer [69ffwl-8pCU].jpg)
- Dune: Part Two (trailer, 50 shots, grid: clip-library/sheets/Dune  Part Two - trailer [Way9Dexny3w].jpg)
- Taxi Driver (trailer, 49 shots, grid: clip-library/sheets/Taxi Driver - trailer [T5IligQP7Fo].jpg)
- Goodfellas (trailer, 26 shots, grid: clip-library/sheets/Goodfellas - trailer [2ilzidi_J8Q].jpg)
- The Shawshank Redemption (trailer, 39 shots, grid: clip-library/sheets/The Shawshank Redemption - trailer [NmzuHjWmXOc].jpg)
- Prisoners (trailer, 39 shots, grid: clip-library/sheets/Prisoners - trailer [bpXfcTF6iVk].jpg)
- Gone Girl (trailer, 35 shots, grid: clip-library/sheets/Gone Girl - trailer [2-_-1nJf8Vg].jpg)
- Se7en (trailer, 26 shots, grid: clip-library/sheets/Se7en - trailer [u5pP9dWGCu8].jpg)
- Fight Club (trailer, 41 shots, grid: clip-library/sheets/Fight Club - trailer [qtRKdVHc-cE].jpg)
- Whiplash (trailer, 20 shots, grid: clip-library/sheets/Whiplash - trailer [zIP_gtjDtfE].jpg)
- Joker (trailer, 50 shots, grid: clip-library/sheets/Joker - trailer [4xr59w5r6Hw].jpg)
- Parasite (trailer, 35 shots, grid: clip-library/sheets/Parasite - trailer [isOGD_7hNIY].jpg)
- Memento (trailer, 28 shots, grid: clip-library/sheets/Memento - trailer [xpmSH3nx6Sw].jpg)
For an older look, open a film's grid (Google Drive) and pick the shot whose picture shows each line; shot times are in data/trailers.json. Check its timeline sheet (same folder, '... - timeline.jpg', a frame every 1.5 s): the tiles from your start second for as long as the line lasts (2-4 s) must all show what the line says. Older-look visual: {type: clip, film: <film>, start: <second>, len: 2.5, label: <2-word tag>}.

## Official stills in the library (older looks; approved looks use the official frames above)
- Jailer 2: 30 stills, grid: clip-library/sheets/Jailer 2 - stills.jpg
- Scene: 30 stills, grid: clip-library/sheets/Scene - stills.jpg
- Inji Vellam: 1 stills, grid: clip-library/sheets/Inji Vellam - stills.jpg
- OM: 8 stills, grid: clip-library/sheets/OM - stills.jpg
- O.M: 11 stills, grid: clip-library/sheets/O.M - stills.jpg
- Jail Mates: 4 stills, grid: clip-library/sheets/Jail Mates - youtube.jpg
- Manikanda: 34 stills, grid: clip-library/sheets/Manikanda - youtube.jpg
- Train: 3 stills, grid: clip-library/sheets/Train - stills.jpg
- Arasan: 2 stills, grid: clip-library/sheets/Arasan - stills.jpg
- Dharman: 1 stills, grid: clip-library/sheets/Dharman - stills.jpg
Older-look visual: {type: image, still: {film: <film>, n: <number on the grid>}, ai: false, label: <2-word tag>}. Pick the still that shows what the line says; skip stills that are mostly text.

## Trailers expected (announced dates)
- Hello Kadhal: To Drop Today (Hello Kadhal Trailer Release Time: Arya, Nikhila Vimal & Vaishnavi Chaitanya's F)
- Train: Date (Train Trailer: Vijay Sethupathi, Mysskin Cast and December 4 Release Date)

## New trailers in the library (last 3 days)
- Train (trailer, grid: clip-library/sheets/Train - trailer [RpjvbsqyUUQ].jpg)
- Spider-Man: Across the Spider-Verse (trailer, grid: clip-library/sheets/Spider-Man  Across the Spider-Verse - trailer [cqGjhVJWtEg].jpg)
- No Country for Old Men (trailer, grid: clip-library/sheets/No Country for Old Men - trailer [38A__WT3-o0].jpg)
- Moonwalk (trailer, grid: clip-library/sheets/Moonwalk - trailer [c1YVm3jHwGI].jpg)
- Mad Max: Fury Road (trailer, grid: clip-library/sheets/Mad Max  Fury Road - trailer [hEJnMQG9ev8].jpg)
- Dharman (trailer, grid: clip-library/sheets/Dharman - trailer [KJqxh7FKhwE].jpg)
Flex slot: plan one trailer-breakdown (AGENT.md 5.13) for the newest of these that is a new release.
Flex slots 11:00, 17:00: trailer-breakdown when a new trailer lands, movie-review (Quick Review) on release days, trusted-review 1-4 days after a release. Turned off by Harish: artwork-quote.

## Today's reels
| slot | reel | series | state | note |
| --- | --- | --- | --- | --- |
| 08:30 | 2026-11-29-breakdown-taxi-driver-unwritten-line | film-breakdown | posted |  |
| 11:00 | 2026-11-30-update-om-second-sunday | movie-updates | posted |  |
| 12:30 | 2026-11-30-update-scene-kombendhi-netflix-dec-4 | movie-updates | posted |  |
| 15:30 | 2026-11-30-update-raawadi-gujili-masthu | movie-updates | posted |  |
| 18:00 | 2026-11-30-breaking-friday-dec-4-three-films | breaking-news | posted |  |
| 20:00 | 2026-11-30-breakdown-soorarai-pottru-real-gopinath | film-breakdown | failed | Could not be made: Command '['node', '/home/runner/work/inik |
| 21:30 | 2026-11-30-breakdown-pariyerum-perumal-real-karuppi | film-breakdown | failed | Could not be made: Command '['node', '/home/runner/work/inik |
| - | 2026-11-30-update-suriya-kanguva-to-karuppu | movie-updates | ready |  |
| - | 2026-11-30-update-train-mysskin-six-years | movie-updates | ready |  |

## Yesterday's numbers (per reach; colour against the series median)
| reel | series | views | skip | watch | share | follow |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-29-update-avengers-doomsday-34cr-presales | movie-updates | 31 | 86.2% red | 18.1% red | 0.0% grey | - grey |
| 2026-11-29-update-jailer-2-prime-record | movie-updates | 262 | 72.1% red | 23.8% red | 0.0% grey | - grey |
| 2026-11-29-update-scene-last-weekend-netflix | movie-updates | 48 | 55.8% green | 30.1% amber | 0.0% grey | - grey |
| 2026-11-29-update-om-day-10 | movie-updates | 62 | 59.6% green | 32.8% amber | 0.0% grey | - grey |
| 2026-11-27-breakdown-parasite-house-set | film-breakdown | 26 | 56.0% green | 16.8% amber | 0.0% red | - grey |
| 2026-11-28-breakdown-memento-road-trip | film-breakdown | 32 | 65.5% amber | 11.0% red | 0.0% red | - grey |
| 2026-11-29-update-train-five-days | movie-updates | 13 | 33.3% green | 48.2% green | 0.0% grey | - grey |

## Early numbers (2 hours after posting)
- 2026-11-27-breakdown-parasite-house-set: 14 views, share 0.0%, skip 57.1%
- 2026-11-28-breakdown-memento-road-trip: 12 views, share 0.0%, skip 36.4%
- 2026-11-29-update-train-five-days: 12 views, share 0.0%, skip 37.5%
- 2026-11-29-breakdown-taxi-driver-unwritten-line: 157 views, share 0.0%, skip 61.8%
- 2026-11-30-breaking-friday-dec-4-three-films: 115 views, share 0.9%, skip 75.5%
- 2026-11-30-update-scene-kombendhi-netflix-dec-4: 93 views, share 0.0%, skip 76.2%

## News now: hot and important first (no AI; rank = importance + heat; heat = how fast people like it against the page's usual; FIRST SOURCE = the official upload, its own proof). Movie updates pick from the top (AGENT.md 10.2)
- [14.0] OM box office collection Day 2: Dhanush-Mammootty film sees 14.9% drop, earns Rs 60 crore · 35 src (10 trusted)
- [13.0] Kombendhi - Video Song | Scene | Suriya | Nazriya Nazim | Naslen | Sushin Shyam | Jithu Madhavan · 1 src (1 trusted) · FIRST SOURCE Sony Music South 17:00 https://www.youtube.com/watch?v=rMNcCeKys6I · heat 10.16x (805786 views)
- [11.2] 'Scene' OTT release date confirmed: When and where to stream Suriya, Nazriya, and Naslen starrer · 17 src (2 trusted)
- [10.0] How Suriya turned his biggest box office failures into a Rs 600 crore comeback · 32 src (8 trusted) · off-screen: people
- [10.0] Train trailer: Vijay Sethupathi and Mysskin reunite for an action thriller, watch · 6 src (2 trusted)
- [10.0] Vijay Sethupathi Reveals Massive 16 Crore Rupee Loss For Kadaisi Vivasayi! · 1 src (1 trusted) · heat 6.88x (3342 likes) · breaking asked
- [9.8] National Award winner Na Muthukumar's son Aadhavan Muthukumar turns lyricist with Yuvan Shankar Raja · 4 src (1 trusted)
- [9.2] Ken Karunas And Sai Abhyankar To Join Hands With Vetrimaaran In New Promo! · 1 src (1 trusted) · heat 10.39x (4950 likes) · off-screen: projects · breaking asked
- What people like on @update.machi (14 days, middle heat): box office 6.9x (2)

## Changes in force (newest first)
- #31 · 29 Nov 2026 · series (film-breakdown) · "Hollywood welcome" (#16), 5 of the last 11 breakdowns were Hollywood → at least 4 of 5 breakdowns on Tamil films; Hollywood
- #30 · 29 Nov 2026 · series (film-breakdown) · endings with no easy reply → the last screen shows a 1/2/3 choice about the reel's point, on screen and as the pinned first 
- #29 · 29 Nov 2026 · series (film-breakdown) · words could repeat back to back in the script or voice → no word said twice in a row; listen back to the voice track, redo a
- #28 · 29 Nov 2026 · series (film-breakdown) · endings could add a bridging line or stop on a dangling word → the last spoken line runs straight into the hook, never ends 
- #27 · 29 Nov 2026 · series (film-breakdown) · real people named with no introduction → each is introduced simply by who they are ("Bommi is based on Bhargavi, Gopinath's 

## Open alerts
- 2026-11-30 15:22 IST: 2 reel(s) held for 2026-11-30
- 2026-11-30 10:04 IST: 2 reel(s) held for 2026-11-30
- 2026-11-30 09:47 IST: A note from the thinking run
- 2026-11-30 09:11 IST: Security: A post appeared that the Engine did not make
- 2026-11-29 23:43 IST: The nightly job did not finish

## Money and limits
- Images ₹26 of ₹500 this month
- Runner minutes: 12199 used this month. No limit (the repository is public): plan the full day, reserves included, nothing held back for minutes.
- Storage: 8.12 GB of 15 GB

Plan forms: templates/<template>/plan_form.json · motion library: rules/motion.md · check: python -m engine.plancheck <file>
