# Brief · plan run · 2026-12-03 (written 2026-12-03 05:13 IST)

Switch: **run** · Phase: **live** · Respect mode: **off** · Approval: autopilot
Control Room settings copied to data/control/: switch.json, overrides.yaml, feedback.jsonl, commands.jsonl

## To do
1. Plan 6 reel(s) for 2026-12-03 at the slots below, plus 2 reserve(s) ("reserve": true). Save each to plans/2026-12-03/<reel_id>.json and check it with: python -m engine.plancheck <file>.

## Harish's standing rules (set in the Control Room; follow them in every plan, AGENT.md 8.4)
- every series: Every reel names a catchy, trending Tamil song from Instagram's list in the brief ("ig_audio"), so it posts with a credited song. Never film music inside the file: only our own free tracks. On updates the song is the hook: pick the catchiest one that fits. (2026-12-01)
- every series: Legible and readable at reading pace (Harish, 1 Dec): every text line, number and scoreboard is big and simple enough to read at a glance on a phone; each screen stays up for about 1.2 s plus 3.5 words a second; one idea per screen; few things moving at once; no fast flashing or busy motion behind t (2026-12-01)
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
Thursday 03 Dec 2026 · release eve, weekend plans start · season: Chennai rains (north-east monsoon)
Words that fit each slot's hour: 08:30 morning: TODAY / THIS WEEK · 11:00 morning: TODAY / THIS WEEK · 12:30 afternoon: TONIGHT / AFTER WORK · 18:00 evening: TONIGHT · 20:00 evening: TONIGHT · 21:30 late night: LATE NIGHT / BEFORE YOU SLEEP
Title angles for today (fill {N} and {FILM}; a film in today's news makes the strongest tie-in): RAINY NIGHT: {N} FILMS | MAZHAI + MOVIE: {N} PICKS | BEFORE {FILM}: WATCH THESE {N} | PLAN YOUR WEEKEND: {N} FILMS

## Series settings changed in the Control Room (these win over the series file; AGENT.md 6.5)
- artwork-quote: per_day = 0
- film-breakdown: per_day = 2; slots = ["20:00", "21:30"]
- movie-updates: per_day = 4; slots = ["08:30", "11:00", "12:30", "18:00"]
- trailer-breakdown: status = "live"

## Releases and reviews (knowledge/releases.yaml: every Tamil release in the next 8 weeks; AGENT.md 10.5)
Calendar: 22 film(s) in the next 21 days: The Proof 12-03 (tentative), Hello Kadhal 12-04, Hide And Silk 12-04 (tentative), Makkal Kaavalan 12-04, Scene 12-04, Train 12-04, Vrushakarma 12-04, Golmaal 12-07 (tentative), Ini Oru Kadhal Seivom 12-07 (tentative), 606 12-11 (tentative), Arivu 12-11 (tentative), Dayangaram 12-11 (tentative).
News that may move a date (check in 2 sources; if it moved, change the date in releases.yaml, the history is kept by code):
- Scene (calendar: 2026-12-04): "Scene OTT release date: Know when and where to watch Suriya's latest comedy drama online"
- Scene (calendar: 2026-12-04): "Scene OTT release date announced: When and where to watch Suriya, Nazriya's Rs 300 crore Tamil action come"
Releasing TODAY: The Proof. Its 'out now' update takes the first morning slot (08:30, else the next open one). A release on its day is never breaking news.
Releasing TOMORROW: Hello Kadhal, Hide And Silk, Makkal Kaavalan, Scene, Train, Vrushakarma. One 'releases tomorrow' news reel today (breaking-news Flash look: title, date, team, fact) in an evening slot, unless the Plan run already made one.
Too late, skipped (do not plan them): Delivery Boy (Trusted), Minnum Oar Iravu (Quick and Trusted), Mouna Mozhigal (Quick and Trusted). A Quick Review posts on release day only; a Trusted Review only inside its window.

## What the channels we study teach (AGENT.md 10.3)
Breakdowns lead with one specific detail or a true story (AGENT.md 5.7). Patterns, in our words: lab/study/patterns.md. Their best recent shorts: data/study/channels.md. Never copy their wording or order; check any story in 2 trusted sources and credit the original interview.

## Films the updates covered in the last 3 days (pick other films unless there is real new news; lead.film, lead.new_event)
- hello-kadhal · makkal-kaavalan · om · pocket-novel · raawadi · scene · suriya-comeback · train
Today: at least 3 different films, and one update from outside the top films (smaller film, OTT drop, another-language or Hollywood release in Tamil Nadu, industry story). Use the news watch's lower-ranked stories too.

## Playful scenes (every update and reserve: ONE of its own; skill plan-reel, templates/README.md)
- Last 3 updates: levelup, tug, fight · today so far: none
- Free to use: match, race, rocket, speedo

## Breakdown designs used lately (the next breakdown names another kit in "design" and a different build; AGENT.md 5.8)
- 2026-12-02-breakdown-sarpatta-real-clans: kit paper · board → quote → detail → layers
- 2026-12-02-breakdown-nayakan-real-don: kit blueprint · versus → quote → chain → detail
- 2026-12-02-breakdown-asuran-novel-first: kit spotlight · source → quote → detail
- 2026-12-01-breakdown-visaranai-auto-driver-book: kit noir · board → timeline → source → detail
- Cooling now (refused in the next breakdown): versus (used in 2026-12-02-breakdown-nayakan-real-don), chain (used in 2026-12-02-breakdown-nayakan-real-don)
- Hero visual drawn for the film: scene (the scene builder, templates/README.md), or board, climb, track, layers, detail.
- Music played by breakdowns in the last 7 days (refused): lib_inikki_original_rise, lib_inikki_original_night_pulse, lib_father_son_drama, inikki_night_pulse, inikki_rise, the_story, giant_emerges, climax_theme, lone_wolf, true_love, suspects, hunt_begins, under_attack, plan_is_on, threat_north, villains_strategy
- Fresh music for breakdowns (track · from): suspense: lib_maya_nadhi_piano (from 7.2), lib_memories (from 43.3), lib_arasiyal (from 30.4) | tension: lib_kural_breaks (from 35.0), lib_the_chase_anxious (from 64.9), lib_riots (from 28.9) | emotional: lib_break_the_cost_and_cast_barrier_backgrou (from 40.5), lib_kabali_s_reunion (from 31.8), lib_will_do_anything_for_you (from 17.9) | confident: lib_kakki_sattai_theme_music (from 25.7), lib_maan_karate_theme (from 10.0), lib_rolex_theme_background_score (from 14.0) | stinger: lib_arasiyal_balam (from 47.7), lib_gaja_entry (from 21.8), lib_rajasekar_s_lab (from 51.6)

## Breakdown films already done (engine/history.py; the plan check refuses a repeat)
- Breakdown films already done (36; the plan check refuses them again, except a declared part 2/3 within a week): 96, Aaranya Kaandam, Amaran, Anbe Sivam, Aramm, Asuran, F1, Jai Bhim, Jigarthanda, Joker, Kaithi, Karnan, Maaveeran, Maharaja, Master, Memento, Mission: Impossible – Fallout, Nayakan, Parasite, Pariyerum Perumal, Peranbu, Pizza, Ratsasan, Sarpatta Parambarai, Se7en, Soodhu Kavvum, Super Deluxe, Taxi Driver, Thani Oruvan, The Prestige, The Shawshank Redemption, Viduthalai, Vikram, Vikram Vedha, Virumaandi, Whiplash

## Trending Tamil songs on Instagram (the series in music.ig_audio.series): attached from Instagram when posted, like "Use audio" by hand. Name one whose mood fits: "ig_audio": {"song": "<song>", "film": "<film>"} (or its key in the music, as before). Not the same song twice in a day. The file keeps our own music (the fallback).
- id 24561201036911060 · Pavazha Malli (Sai Abhyankkar single) · fits: romance, feel_good, soft
- id 27243064078706294 · Pesamale (independent single (Siri Xander, Arra Aria Khayal)) · fits: romance, feel_good
- id 27399615783071878 · God Mode (Karuppu) · fits: mass, hype, rivalry, celebration
- Write "ig_audio": {"id": "<id>", "song": "<name>", "mood": "<the reel's mood>"}; the mood must be one the song fits. No approved song fits the reel, or it already plays today: {"none": "why"} (the reel keeps our own music). Never any other song, not even a famous one: Instagram's uploads of film songs are often spoofs.
- Suggest (Refresh run, up to 3 a day): new hit songs for Harish to hear, added to niches/tamil-cinema/knowledge/song_log.csv as rows with status to_hear (date, Instagram id from the list above, song, film, the moods it fits joined by |, note). Only the official upload of a real hit, never a spoof or a cover, never one already in the log. Moods no approved song fits yet come first: tense, sad, emotional, comedy, nostalgia.

## Music (1 Dec): film music, songs AND background scores, got the page flagged as not original. Only tracks marked free to use go in the file: inikki_night_pulse, inikki_rise, lib_inikki_original_night_pulse, lib_inikki_original_rise. Every reel also names an Instagram song ("ig_audio") from the list above when one fits; with no free track the reel has voice and sound effects only, and a music-only reel needs its Instagram song.

## Today's slots (2026-12-03)
| time | series | template | notes |
| --- | --- | --- | --- |
| - | guess-the-movie | paused |  |
| 08:30 | movie-updates | bulletin | no voice, 15-30 s |
| 11:00 | movie-updates | bulletin | no voice, 15-30 s |
| 12:30 | movie-updates | bulletin | no voice, 15-30 s |
| 18:00 | movie-updates | bulletin | no voice, 15-30 s |
| 20:00 | film-breakdown | stage | voice, 50-90 s |
| 21:30 | film-breakdown | stage | voice, 50-90 s |

## Pictures for the approved looks (AGENT.md 5.11, skill plan-reel)
Breakdowns, updates, Watch This Next, reviews and breaking use official YouTube frames and posters, which the Engine fetches itself: an asset {"src": "engine/.cache/stills/<film>/<YouTube id>_maxres2.jpg"} (maxresdefault, maxres1, maxres2 or maxres3), or a poster with "fetch": {"url": ...}. Any film works; no film waits for the library. The YouTube ids of the trailers below are in their grid names, e.g. Kaithi [g79CvhHaj5I].

## Trailer ids for the official frames (YouTube id in brackets)
Lubber Pandhu [oP88LHBukW8], Master [1_iUFT3nWHk], Maaveeran [EcNACt-LOi0], Amaran [hylIXfZeB4c], Jailer [Y5BeWdODPqo], Leo [Po3jStA673E], Virumaandi [RVN_g9XYUsY], Pizza [1ORbkrHs5JU], Soodhu Kavvum [JwDc_9J9QqI], Vikram Vedha [eLucCWmf6V4], 96 [r0synl-lI4I], Karnan [pgfUzQ8nzBY], Viduthalai Part 1 [GYeSfq_bj_M], Maharaja [Otcr-vRuaQs], Jai Bhim [Gc6dEDnL8JA], Soorarai Pottru [fa_DIwRsa9o], Pariyerum Perumal [GMNsUxJe4R4], Aaranya Kaandam [haI-Rq8PX3g], Super Deluxe [3-Xq_Zz3nPA], Vikram [OKBMCL-frPU], Ratsasan [GsrN7rNch9Y], Jigarthanda [_T8n-EHr4ZE], Kaithi [g79CvhHaj5I], Mission: Impossible – Fallout [wb49-oV0F78], The Matrix [vKQi3bBA1y8], Avengers: Endgame [ee1172yeqyE], Top Gun: Maverick [giXco2jaZ_4], F1 [69ffwl-8pCU], Dune: Part Two [Way9Dexny3w], Taxi Driver [T5IligQP7Fo], Goodfellas [2ilzidi_J8Q], The Shawshank Redemption [NmzuHjWmXOc], Prisoners [bpXfcTF6iVk], Gone Girl [2-_-1nJf8Vg], Se7en [u5pP9dWGCu8], Fight Club [qtRKdVHc-cE], Whiplash [zIP_gtjDtfE], Joker [4xr59w5r6Hw], Parasite [isOGD_7hNIY], Memento [xpmSH3nx6Sw]

## Trailers expected (announced dates)
- Hello Kadhal: To Drop Today (Hello Kadhal Trailer Release Time: Arya, Nikhila Vimal & Vaishnavi Chaitanya's F)
- Train: Date (Train Trailer: Vijay Sethupathi, Mysskin Cast and December 4 Release Date)

## New trailers in the library (last 3 days)
- Makkal Kaavalan (trailer, grid: clip-library/sheets/Makkal Kaavalan - trailer [18135830320687730].jpg)
- Vrushakarma (trailer, grid: clip-library/sheets/Vrushakarma - trailer [_dUC3lv08As].jpg)
Flex slot: plan one trailer-breakdown (AGENT.md 5.13) for the newest of these that is a new release.
Flex slots 11:00, 17:00: trailer-breakdown when a new trailer lands, movie-review (Quick Review) on release days, trusted-review 1-4 days after a release. Turned off by Harish: artwork-quote.

## Yesterday's numbers (per reach; colour against the series median)
| reel | series | views | skip | watch | share | follow |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01-breakdown-super-deluxe-four-writers | film-breakdown | 886 | 53.0% green | 28.7% green | 0.4% red | - grey |
| 2026-12-02-update-pocket-novel-aasa-aththaan-14-lakh | movie-updates | 684 | 46.4% green | 26.0% red | 0.0% grey | - grey |
| 2026-12-02-update-hello-kadhal-arya-40th-friday | movie-updates | 284 | 40.8% green | 31.9% amber | 0.0% grey | - grey |
| 2026-12-02-update-makkal-kaavalan-trailer-15-lakh | movie-updates | 787 | 41.9% green | 37.2% green | 0.0% grey | - grey |
| 2026-12-02-breakdown-sarpatta-real-clans | film-breakdown | 128 | 67.0% red | 14.5% red | 0.0% red | - grey |
| 2026-12-02-update-om-alaakaa-loova-16-lakh-v2 | movie-updates | 164 | 57.6% green | 24.0% red | 0.0% grey | - grey |

## News now: hot and important first (no AI; rank = importance + heat; heat = how fast people like it against the page's usual; FIRST SOURCE = the official upload, its own proof). Movie updates pick from the top (AGENT.md 10.2)
- [16.0] Makkal Kaavalan Trailer | Manikandan | Santhosh Kumar | Pa Ranjith | Nivas | In Cinemas from Dec 4 · 6 src (3 trusted) · FIRST SOURCE Think Music India 21:09 https://www.youtube.com/watch?v=_kmYit57O_4 · heat 14.29x (1536784 views)
- [15.0] Scene | Official Trailer | Suriya, Nazriya Nazim, Naslen | Netflix India · 1 src (1 trusted) · FIRST SOURCE Netflix India 16:00 https://www.youtube.com/watch?v=1Zydh3CSMYA · heat 12.87x (215920 views) · breaking asked
- [14.0] OM box office collection Day 2: Dhanush-Mammootty film sees 14.9% drop, earns Rs 60 crore · 35 src (10 trusted)
- [13.5] Vrushakarma Official Trailer ( Tamil ) | Naga Chaitanya | Meenakshi Chaudhary | Karthik | Sparsh · 3 src (1 trusted) · FIRST SOURCE T-Series Tamil 13:50 https://www.youtube.com/watch?v=K509sDpjjVk · heat 1100.99x (165702 views)
- [13.0] Respectaa - Video Song | Scene | Suriya | Nazriya Nazim | Naslen | Sushin Shyam | Jithu Madhavan · 1 src (1 trusted) · FIRST SOURCE Sony Music South 17:00 https://www.youtube.com/watch?v=DdyGfq0-2uo · heat 7.65x (440011 views) · breaking asked
- [13.0] Aasa Aththaan Video Song | Pocket Novel | TK | GV Prakash | Vijay Sethupathi | Malavika | Wamiqa · 1 src (1 trusted) · FIRST SOURCE Think Music India 17:01 https://www.youtube.com/watch?v=x_gMjS-JiJ0 · heat 24.93x (2631092 views) · breaking asked
- [13.0] Maayangal Saathiyam - Video Song | Scene | Suriya | Nazriya | Naslen | Sushin Shyam | Jithu Madhavan · 1 src (1 trusted) · FIRST SOURCE Sony Music South 17:00 https://www.youtube.com/watch?v=lgqlPWcLYCM · heat 8.91x (273624 views) · breaking asked
- [13.0] Train – Release Promo 2 | Vijay Sethupathi | Mysskin | Shruti Haasan | Kalaippuli S Thanu · 1 src (1 trusted) · FIRST SOURCE Kalaippuli S Thanu 20:21 https://www.youtube.com/watch?v=R6kPYBFOWg8 · heat 100.66x (35839 views) · breaking asked
- What people like on @update.machi (14 days, middle heat): projects 0.7x (2), box office 0.1x (3)

## Changes in force (newest first)
- #37 · 1 Dec 2026 · rule (playbook) · v1 playbook (92 lines, mixed series, old lessons, rules Harish later replaced) → v2, one short section per series; removed: "music bo
- #36 · 1 Dec 2026 · rule (every series) · #20 "captions always carry #fyp #trending #viral #explorepage #reels" → fresh hashtags for each reel: 3 to 5, at least 2 about th
- #35 · 1 Dec 2026 · rule (every series) · songs named only on updates → every reel names a catchy, trending Tamil song from Instagram's list ("ig_audio") so it posts with 
- #34 · 1 Dec 2026 · rule (every series) · busy screens, nothing still for more than a second → legible at reading pace: big, simple text; each screen about 1.2 s plus 3.5 
- #33 · 1 Dec 2026 · series (film-breakdown) · #31 ("at least 4 of 5 breakdowns on Tamil films") covered only planned reels, so the back-up bank stayed Hollywood → the bank

## Open alerts
- 2026-12-02 16:42 IST: A note from the thinking run

## Money and limits
- Images ₹0 of ₹500 this month
- Runner minutes: 1648 used this month. No limit (the repository is public): plan the full day, reserves included, nothing held back for minutes.
- Storage: 10.89 GB of 15 GB

Plan forms: templates/<template>/plan_form.json · motion library: rules/motion.md · check: python -m engine.plancheck <file>
