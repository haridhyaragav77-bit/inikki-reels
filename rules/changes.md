# Change log

Every change the agent makes or Harish asks for gets a number, a reason, evidence and an Undo (AGENT.md 1, 9).
Newest first. #1 to #3 come from the first build (11 Nov); #4 to #8 are Harish's five rounds of feedback on the reels (13 Nov).
Short format for small changes:

`#n · date · scope (series / role / rule / schedule / brand) · before → after · why (evidence) · status (test on 5 reels / rule / undone)`

---

`#37 · 1 Dec 2026 · rule (playbook) · v1 playbook (92 lines, mixed series, old lessons, rules Harish later replaced) → v2, one short section per series; removed: "music bold, never subtle / loud recognisable tracks" (replaced by licensed music only and #35), "nothing sits still for more than a second" (against #34), "two ideas in one breakdown" (against #25), "usually 45 s or less" for breakdowns (AGENT.md 5.9: about 50 s), Viral Story structure (paused 12 Nov), the 13-15 Nov lessons and the "starting guess" post times (the series settings decide) · why (monthly pruning, AGENT.md 9.3) · rule · undo: restore rules/playbook.md from the commit before "monthly 2026-12-01"`

`#36 · 1 Dec 2026 · rule (every series) · #20 "captions always carry #fyp #trending #viral #explorepage #reels" → fresh hashtags for each reel: 3 to 5, at least 2 about the reel, at most one generic tag and never on two posts in a row, at most 2 shared with the post before · why (Harish, 1 Dec, AGENT.md 5.10 row 12; the plan check now refuses the old five-tag set: 4 of today's reels were held for it) · rule, set by Harish; #20 retired · undo: Harish changes the rule; delete line #36 in rules/playbook.md`

`#35 · 1 Dec 2026 · rule (every series) · songs named only on updates → every reel names a catchy, trending Tamil song from Instagram's list ("ig_audio") so it posts with a credited song; inside the file only our own free tracks; on updates the song is the hook · why (Harish: standing rule of 1 Dec; AGENT.md 5.4 "a credited song on every reel" and "licensed music only") · rule, set by Harish · undo: Harish removes the standing rule; delete line #35 in rules/playbook.md`

`#34 · 1 Dec 2026 · rule (every series) · busy screens, nothing still for more than a second → legible at reading pace: big, simple text; each screen about 1.2 s plus 3.5 words a second; one idea per screen; few things moving at once; no fast flashing behind text · why (Harish: standing rule of 1 Dec) · rule, set by Harish · undo: Harish removes the standing rule; delete line #34 in rules/playbook.md`

`#33 · 1 Dec 2026 · series (film-breakdown) · #31 ("at least 4 of 5 breakdowns on Tamil films") covered only planned reels, so the back-up bank stayed Hollywood → the bank follows #31 too: at least 3 of its 4 reels are on Tamil films, and a failed breakdown is replaced by a Tamil one when the bank has one · why (29 Nov: both planned breakdowns failed to render and the stand-ins from the bank were Memento 32 views and Parasite 26, against a page middle of 150; the bank still holds mostly Hollywood: Prestige, Parasite, Memento, Taxi Driver were added 26-29 Nov) · test, judged with #31 after 10 breakdowns · undo: delete the "bank" sentence of the #31 line in rules/playbook.md`

`#32 · 1 Dec 2026 · series (movie-updates) · the key number or fact could come late, after context and dates → the update's one number or biggest fact is on screen by second 3 (the first body screen); context and "what's next" follow it; a list of small films leads with the one film people know best · why (weekly-learn: watch-through is the series' weakest priority metric, 28.0% against its 14-day 28.2%, amber, 22 reels; updates that lead with a big number keep 40-44% to the end (Suriya ₹643 Cr year 44.4%, VJS at the Emmys 43.8%, O.M first weekend 40.2%), lists and promos with no number keep 16-19% (Raawadi promo 16.1%, Friday three films 19.2%, weekend OTT drops 19.1%); fix "move the payoff earlier" from AGENT.md 2.4; lengths are already 14-20 s, so length is not the cause) · test on 1 update in 5 until 10 reels, judged on watch-through · undo: delete the "Soft rule, movie-updates (change #32" line in rules/playbook.md`

`#31 · 29 Nov 2026 · series (film-breakdown) · "Hollywood welcome" (#16), 5 of the last 11 breakdowns were Hollywood → at least 4 of 5 breakdowns on Tamil films; Hollywood only when it is in this week's Tamil news · why (week of 29 Nov: Tamil breakdowns' middle reel 1441 views (Virumaandi 2524, Maaveeran 1656, Master 1593, Viduthalai 1289), Hollywood 124 (F1 231, Se7en 204, Prestige 124, Fallout 36, Shawshank 19); Viduthalai won at 21:44, so the slot alone does not explain it) · test, judged on views and skip rate after 10 breakdowns · undo: delete the "Soft rule, film-breakdown (change #31" line in rules/playbook.md`

`#30 · 29 Nov 2026 · series (film-breakdown) · endings with no easy reply → the last screen shows a 1/2/3 choice about the reel's point, on screen and as the pinned first comment, never about stars; the voice does not read it, so the loop stays seamless (#28) · why (weekly-learn: comment rate is the series' weakest priority metric, 0.5% against its 14-day 0.6%, amber, 11 reels; fix from AGENT.md 2.4) · test on 1 breakdown in 5 until 10 reels · undo: delete the "Soft rule, film-breakdown (change #30" line in rules/playbook.md`

`#29 · 29 Nov 2026 · series (film-breakdown) · words could repeat back to back in the script or voice → no word said twice in a row; listen back to the voice track, redo any line where a word repeats · why (Harish: "No word may be said twice in a row in the script or the ElevenLabs voice", standing since 20 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #29 in rules/playbook.md`

`#28 · 29 Nov 2026 · series (film-breakdown) · endings could add a bridging line or stop on a dangling word → the last spoken line runs straight into the hook, never ends on a word like "yenna" · why (Harish: "The loop is seamless: the last spoken line flows straight into the hook with no extra bridging line", standing since 20 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #28 in rules/playbook.md`

`#27 · 29 Nov 2026 · series (film-breakdown) · real people named with no introduction → each is introduced simply by who they are ("Bommi is based on Bhargavi, Gopinath's wife") · why (Harish: "introduce them simply with who they are ... so the name never feels strange", standing since 20 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #27 in rules/playbook.md`

`#26 · 29 Nov 2026 · series (film-breakdown) · stock grids and diagrams reused → graphics made fresh for each reel, each screen shows exactly what its line says, the visual suits the subject (a person gets a portrait card with name and role) · why (Harish: "Motion graphics are made fresh for each reel like the Joker and F1 samples ... never axonometric grids or diagrams used just because they", standing since 20 Nov; the note is cut off there in the Control Room) · rule, set by Harish · undo: Harish removes the standing rule; delete line #26 in rules/playbook.md`

`#25 · 29 Nov 2026 · series (film-breakdown) · points could be vague and the hook unclear → several points allowed, each clear, focused, worth it and in plain words; the hook says what the reel is about · why (Harish: "each point must be clear, focused and worth the viewer's time, stated in plain words", standing since 20 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #25 in rules/playbook.md`

`#17 · 19 Nov 2026 · series (film-breakdown) · stock graphics reused across reels, scripts that let viewers drift → illustrated graphics drawn for the film's idea (at most twice per kind), an open question answered near the end and a new hook every 10-15 s, sources in priority Expert FX > Level Up Learning Filmmaking > World Filmology · why (Harish: "the motion graphics seem very simple", "keep fighting to keep them hooked") · test on 3 sample reels · undo: remove the three rules added to the series card`

`#16 · 19 Nov 2026 · series (film-breakdown, trailer-breakdown) · a named technique as the hook, 40-62 s, one film once in 21 days → lead with one specific detail or a true story (technique as the why), new angles hidden details and behind the scenes, film weeks of up to 3 parts, Hollywood welcome, 60-90 s, new graphics detail / chain / quote / source / part badge · why (Harish: "the analysis sometimes hits and sometimes doesn't"; the studied channels' hits sell details and stories: Expert FX's Vada Chennai detail shorts and World Filmology's behind-the-scenes stories, AGENT.md 10.3) · test on 5 reels · undo: restore the series cards from the commit before this one`

`#15 · 15 Nov 2026 · series (movie-updates) · stills cropped tight and titles that did not say the news → soft rule: keep faces and the key subject whole (crop only to cut baked-in text or channel marks, never into heads), and the title says the news in plain words (who + what, a number if there is one) · why (Harish: "Images cropped too much, poor titles", 2/5 on 2026-11-14-update-shaji-kumar-tribute) · test on 5 reels · undo: delete the movie-updates soft rule in rules/playbook.md`

`#14 · 14 Nov 2026 · rule (news watch) · a small film's trailer could not reach the score that wakes the Breaking run → fast pages (@chennaiist) are read at every pass; a trailer, teaser, first look or release date wakes it with 2 trusted sources, or one fast page naming the official account · Harish: the Ohm trailer was out and the page had nothing · rule · undo: Setup → "Watch fast pages" off, or `fire_score_drop: 8` in sources.yaml`

`#13 · 14 Nov 2026 · rule (all series) · hooks and titles were timeless → every brief opens with Today (day, hour, season, festivals, title angles); Watch This Next must use it · Harish: "Friday night, date night movies; midweek solo night" · rule · undo: Setup → "Calendar awareness" off`

`#12 · 14 Nov 2026 · rule (film-breakdown, trailer-breakdown) · every breakdown had the same gold stage and the same six screens in the same order → each names a design kit not used in the last 3 and a build not used in the last 2; 4 new graphics (timeline, meter, versus, web) · Harish: "repetitive pattern; unique motion graphics are the USP of the page" · rule from 15 Nov · undo: remove `unique_design` from the two series cards`

`#11 · 14 Nov 2026 · series (movie-recommendations) · weak hook frame, 7.6 s per film, plot never shown → title big in the middle of a moving poster wall with a timely kicker; a plot beat (2-3 beats, no spoilers) after each film card; title 3.2 s, film 7.4 s with the plot beat inside, recap 5 s at most · Harish: "people look at the centre of the screen; add the plot; move faster" · rule from 15 Nov · undo: remove `pace` from the series card (the look itself: revert templates/poster-wall/template.js)`

`#10 · 14 Nov 2026 · rule (voice) · Microsoft voice on every reel → ElevenLabs is the main voice (Ashwin, speed 1.1), Microsoft the backup; one take per line, kept and reused · Harish: "ElevenLabs was connected but not used; do not do 2 drafts" · rule · undo: Setup → Main voice → Microsoft`

`#9 · 13 Nov 2026 · schedule (movie-recommendations) · Watch This Next 17:00 → 15:30, Fri–Sun · the story slot keeps one time every day; 17:00 is a flex slot and would clash with release-day reviews on Fridays · rule · undo: slots back to ["17:00"] in the series card`

## #8 · 13 Nov 2026 · Harish's feedback, round 5 · set by Harish (hard rules)
**Why:** viewers may miss the voice; the breakdown didn't pin down exactly what the insight was; the Letterboxd rating was hard to read; reels need the page name.

**What changed:**
1. Voiced reels open with "TURN SOUND ON" (AGENT.md 5.3).
2. Every breakdown pins a named technique (frame story, ticking clock, match cut, leitmotif...): named on screen, defined, shown, explained, recapped (5.7).
3. Breakdowns aim for about 1 minute; shorter is fine (5.9).
4. Watch This Next: a bigger rating ring and a clear LETTERBOXD label.
5. Every reel ends with @inikki_reels (5.3).
6. This set of five reels is the new reference for each look; the earlier reference reels are retired (6.6).

**Undo:** revert this commit.

## #7 · 13 Nov 2026 · Harish's feedback, round 4 · set by Harish (hard rules)
**Why:** the Vikram Vedha reel had no subtitles; Instagram's right-side buttons and bottom profile/caption area can cover words; reels must reach Drive.

**What changed:**
1. Breakdowns carry Tamil + Tanglish subtitles synced to the voice, the spoken word lit (AGENT.md 5.3).
2. Breakdowns keep every word and key visual in the Instagram-safe column, with a band for subtitles (5.3, 6.6).
3. Everything goes through Drive: the "Make reels" cloud workflow renders and uploads full-quality reels to Drive and reads music from it (4.3, 19). Phone previews go to `rehearsal/<date>/` until the one-time Drive sign-in is added.
4. Every reel's sound is levelled to a fixed loudness: bold, but never so loud that Instagram squashes it.

**Undo:** revert this commit.

## #6 · 13 Nov 2026 · Harish's feedback, round 3 · set by Harish (hard rules)
**Why:** the motion graphics and style got a big yes. The Updates and Watch This Next music was too quiet to work as a hook. Recommendations needed proof (Letterboxd, reviews) and where to watch. The Inji Vellam reel was missing its official poster.

**What changed:**
1. The look and motion graphics are approved: keep this style.
2. Music is bold, never subtle: catchy, loud, recognisable, starting on its strongest part (AGENT.md 5.4).
3. Every recommended film shows proof (Letterboxd rating + one award, festival or famous fact) and where to watch in India from JustWatch; films not streaming in India are swapped (5.7, 6.6).
4. Breaking news always scouts the official poster and stills; with no visuals, lead with the biggest name (6.6).
5. Voice and rendering run only in the cloud, never on Harish's laptop (4.4).

**Undo:** revert this commit.

## #5 · 13 Nov 2026 · Harish's feedback, round 2 · set by Harish (hard rules)
**Why:** the motion graphics need much more animation, the new way of making reels must be the standard everywhere, and Movie Review and Breaking News need their own looks too.

**What changed:**
1. Lots of animation: nothing sits still for more than a second; enter, move and leave with motion; hits on the beat; moving transitions. The inspect stage checks for frozen pictures (AGENT.md 5.8, stage 8; motion library "Animation toolkit").
2. One standard for every reel, in every series and every Lab pilot (AGENT.md 5.10). New series must set their title screen, look, motion, music, voice and worth-it questions first. A niche switch keeps the standard.
3. Movie Review gets its own **Verdict** look; Breaking News gets its own **Flash** look (AGENT.md 6.6). 7 templates in all.
4. Every series file now names its title screen, music, motion graphics and extra worth-it questions.

**Undo:** revert this commit.

## #4 · 13 Nov 2026 · Harish's feedback on the first reels · set by Harish (hard rules)
**Why:** some breakdowns opened with about 5 seconds of silence, then calm music played under intense moments. Graphics were wordy and repeated, and didn't help people follow along. Scripts were built around the pictures that could be found, not around an insight. The opening text didn't say what the reel was about. Updates, Breakdowns and Recommendations all looked the same. Updates gave away spoilers.

**What changed:**
1. Value is the hero: insight → script → motion graphics → visuals last. A worth-it test runs before every script (AGENT.md 1, 5.7).
2. Topic scoring: Value 25 and Relevance 20 lead; "visuals ready" drops from 15 to 5. Cult classics and current films first (5.1, 10.1).
3. Breakdowns cover any craft: screenplay, camera, set, editing, sound, acting.
4. Screen 1 is a big title saying the film and what the reel is (5.3).
5. Motion graphics show the idea, stay on pace with the voice, use 3 words or fewer, never repeat in a reel, and come from a shared library (5.8, `niches/tamil-cinema/motion_library.md`).
6. Music starts on frame 1 and follows the story in 2–3 sections. The inspect stage checks both (5.4, stage 8).
7. Length is set by the content: usually 45 s or less, breakdowns up to 75 s (5.9).
8. Updates: no spoilers, a title saying exactly what the update is, often music-only (series file).
9. Each series gets its own look: Stage, Bulletin, Poster Wall (6.6).
10. New trial series: Watch This Next (movie recommendations), Fri–Sun 17:00 (6.2).

**Undo:** revert this commit. Taste rules from Harish are kept even if numbers disagree, but the Advisor will show both (AGENT.md 8.4).

---

`#3 · 11 Nov 2026 · series (viral-story) · the person was named in the hook → unnamed until a reveal near the end ("None other than …") · Harish: curiosity, and the inspired-by pictures do not match the real face · rule · undo: remove the first rule in the series card`

`#2 · 11 Nov 2026 · rule (all series) · reels opened on a calm first frame → every reel opens on a visual hook, pictures change with a transition, Guess the Movie scenes are 3D (AGENT.md 5.8) · Harish, after the first golden reels: "premium, a visual hook, brighter" · rule · undo: set hook to none in the series cards`

`#1 · 11 Nov 2026 · brand · page Night Navy → Marquee Indigo with Screen Violet light; muted text a step lighter · Harish: "slightly more brighter colours because people are scrolling" · rule · undo: in brand_tokens.json put gradient.previous_card_background back as card_background and remove indigo and glow from brand.yaml`

`#18 · 21 Nov 2026 · series (film-breakdown) · slow hooks, weak pictures, a short reel whose point did not land → the hook says the surprising fact on screen 1 over a picture of its person or scene, each body screen proves one plain claim with the film's frame, at least 55 s · why (Harish on Amaran: "Hook slow", "Visuals weak", "Too short", "Bad content") · test on 5 reels · undo: remove the "Soft rule #18" line in the series card`

`#19 · 21 Nov 2026 · series (film-breakdown) · point-of-view angles with nothing to check on screen → marked down as "Avoid" in the playbook · why (Harish on Amaran: "Not worth it", "Content doesn't make sense", 2/5 three times) · rule (next plan) · undo: delete the film-breakdown line under Avoid in rules/playbook.md`

`#20 · 22 Nov 2026 · rule (every series) · hashtags varied per reel → captions always carry #fyp #trending #viral #explorepage #reels · why (Harish: "When posting always use "#" captions as #fyp #trending #viral #explorepage #reels", standing since 13 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #20 in rules/playbook.md`

`#21 · 22 Nov 2026 · series (breaking-news) · pictures could be any search hit → every picture passes an image check (right film or person, official or trusted source), else a name-led graphic · why (Harish: "Make sure there are gradrail for images picked and avoid risks of random images being picked", standing since 13 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #21 in rules/playbook.md`

`#22 · 22 Nov 2026 · series (film-breakdown) · music could compete with the voice → music clearly under a natural, well-paced, loud-and-clear voice, both still working together · why (Harish: "Make music sublte and less louder than the voiceover ... make them play well together", standing since 13 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #22 in rules/playbook.md`

`#23 · 22 Nov 2026 · series (movie-recommendations) · short screens, plot not shown → slightly longer reels at reading pace with a motion-graphics plot beat per film, no spoilers · why (Harish: "Make reels slightly longer, match the reading pace ... add a motion graphics of the plot", standing since 13 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #23 in rules/playbook.md`

`#24 · 22 Nov 2026 · series (movie-review) · opening did not say "review" clearly → screen 1 says it is a movie review, first frame shows the lead actor's face or poster, richer visual hook · why (Harish: "Change series to be more direct of its content which is movie review ... make sure a popular element like the actors face, post is on the first fram", standing since 13 Nov) · rule, set by Harish · undo: Harish removes the standing rule; delete line #24 in rules/playbook.md`
