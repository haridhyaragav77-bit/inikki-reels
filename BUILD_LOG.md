# Build log (plain words, newest first)

## 5 Dec 20:15 — Drive storage is now 30 GB
- Cap 30 GB (was 15): warning at 22 GB, tighter clean-up at 26 GB, clip library 10 GB, image library 4 GB. Finished reels still kept 30 days. AGENT.md 14.4.

## 5 Dec 19:45 — A loud catchy beat under the voice; ElevenLabs credits spread over the month
Harish: "a good catchy beat, loud enough; Tamil song covers without singing are very important; updates need not be Tamil.
10,000 ElevenLabs credits a month: set it up with as little of me as possible."
- Under a reel that speaks: the Engine finds instrumental covers of the Tamil hits (flute, piano, violin, BGM) and, for updates,
  Instagram's instrumental beats, every day, no approval needed. The Post run swaps the plan's sung song for its own cover, else
  another cover, else a beat. 65% loud under the voice; our own music under an update's voice 60% (was 28%). AGENT.md 5.10 #17.
- ElevenLabs: Dec 1-4 used about 3,100 credits (about 780 a day, 41 reels, many lines reused). 10,000 a month is about 330 a day:
  the Engine now spreads the credits evenly and uses the half-price flash model on a small plan; the rest is the free Microsoft voice.

## 5 Dec 19:00 — No singing under our voice; held reels posted
Harish: "the Rajini update had Monica, a song with singing, over the voiceover. Make sure it never repeats."
- It was a repeat: since every update speaks (5 Dec), each still got an approved sung song at 25% under the voice (all 6 of today's
  updates, and voiced breakdowns before: Badass, Naa Ready, Pavazha Malli). Now a reel that speaks takes only an instrumental song
  (Rolex/Vikram bgm, Vikram bgm) or none; the Post run drops a sung one even if a plan names it, and the plan check refuses it (AGENT.md 5.10 #17).
- Song under the voice: 55% loud (was 25%; Harish: 50 to 65%).
- Poster test: Wikipedia's page-image lookup returns only free pictures, so the poster is now read from the page's infobox.

## 5 Dec 18:00 — Why 4 reels were held today, fixed; the poster test
Harish: "we had multiple held reels today. Why? Fix it so it never repeats", and "post one update with the poster, just our voice".
- Held: 3 updates (Avengers: Doomsday, O.M., Rajini's birthday re-releases) and the Visaranai breakdown, all for "text on text".
  Updates: the emojis stood beside the face badge and stayed there when the film's long name took the badge's place, so they sat on
  the name (short names like TRAIN escaped). They now glide into a row under the name; a VS title keeps its row above. Visaranai:
  the "4 MEN" label sat under the big "13 DAYS"; a scene's label now steps aside when the big word lands.
- Never again: the fix-it loop now takes the emojis away and remakes the reel when the only clash is an emoji (words on words still hold).
- Poster test (AGENT.md 5.10 #16): the Avengers: Doomsday update shows its Wikipedia poster, our Microsoft voice on every screen.
  Only reels named in `stay_green.poster_test` may do this. Watch its post for a flag.
- Also seen: ElevenLabs refused today ("failed or incomplete payment"); the free Microsoft voice spoke instead, so the breakdowns came out short.

## 4 Dec 21:00 — Faces, not posters; every reel speaks (AGENT.md 5.10 #15)
Harish: posters are the most sensitive picture, the flags come mostly from updates and reviews; the actor's face is fine from a
generic photo, trailer clips are fine without the main characters; the Microsoft voice on every video makes it ours. From 5 Dec.
- Updates and reviews: the actor's face only from a free photo. The plan names the actor's Wikipedia page ("commons": "person:..."),
  the Engine finds its photo, checks the licence on Commons, refuses press photos, and writes the real author and licence into the
  caption; no free photo → the plan's fallback scene frame, else the reel is held. Trailer frames only without the leads
  ("shows": "scene"). No poster on any reel. Plan check `check_faces`; the face test became this rule.
- Every reel speaks: updates, Quick and Trusted Reviews, Breaking News, Watch This Next, in the free Microsoft voice (`check_speaks`).
  Verdict, Flash and Poster Wall got the subtitle band (shared `lifted`/`fullFrame` in motion.js; the ticker gives way); the voice
  never cuts a screen below its planned time (`pacing.voice_keeps_length`). Guess the Movie and Artwork wait for their new looks.
- References remade with voice and the new pictures: review-quick, review-trusted, breaking-inji-vellam-date, watch-loved-vikram-vedha,
  update-own. Local renders checked frame by frame: nothing under the subtitles.

## 4 Dec 19:00 — Updates become our own: no film pictures, our voice, our finding
Harish: all three 4 Dec updates were flagged ("This content may not be original to you"; the account is not recommended to non-followers).
- Root cause: the flag is on the whole account, judged over about 30 days, so per-reel fixes looked like failures. The three flagged reels
  were movie updates whose biggest picture was a face from the official trailer, with no voice; breakdowns use frames too but were not
  flagged, because our narration and story surround them. Sacnilk was not the trigger (none of the three used it).
- From 5 Dec every movie update: no film picture at all, our voice on every screen in the free Microsoft voice (0 ElevenLabs credits) with
  subtitles, our own finding in lead.finding; 2 updates a day. Plan check `check_own_update`, reference `plans/reference/update-own.json`,
  AGENT.md 5.10 #14. Next: the Engine's own trackers (YouTube API views, Wikipedia page views) so findings come from our data.

## 3 Dec 16:30 — Timed jobs never hold posting again; the dispatcher renewed twice a day
- Security: GitHub prints the account that last touched a schedule on every timed run (`haridhyaragav77-bit`, Harish's account from before the 30 Nov move), and the look-around held a whole day's posting for it. A timed run now always counts as GitHub's clock; anyone starting a job by hand, by a push or a comment still holds posting.
- Tokens (audit): the dispatcher grows about 38,000 tokens per hourly wake (392,000 by 15:38 IST). A second renewal at 14:47 IST halves that. Workshop chats are the biggest single spend: one task per Workshop chat (AGENT.md 15.1, workshop skill).

## 3 Dec 16:00 — The 15 bank breakdowns fixed, with no new voice credits
Harish: "do them, because then we run out of content."
- Pictures: every YouTube thumbnail (poster art) swapped for a frame from inside an official video: the same trailer, or
  Think Music's Pandi Naatu Kodi video for Assault Sethu (Jigarthanda) and Raaj Kamal Films' and Sony Music South's Vikram
  teasers for Kamal. Nayakan's frames are cropped clear of the re-release channel's mark and text.
- No asks: "Send this to…" lines and "Tell us" dropped from captions; "Comment 1, 2 or 3" and the 1/2/3 numbers off the end
  cards; numbered first comments became plain questions. 11 reels said "Comment-la sollunga" (Kaithi also "anuppunga"):
  `voice_drop` cuts those words out of the kept take and the subtitles (`engine/render/audio.py drop_words`), so the reels
  are remade with 0 ElevenLabs credits. The plan check now reads the spoken line for asks too (Tanglish and Tamil words).
- 11 bank reels had only generic tags (#fyp #trending #viral #explorepage #reels): each now has its own film, people and
  #iNiKKiBreakdown. Super Deluxe's spoof song is gone. Seven Tamil thrillers carry an approved song that fits (Vikram
  theme, Rolex theme, Badass) under the voice; the rest keep our free music.
- A bank reel made from an older version of its plan never posts before its remake (`post.stale_bank` compares the hash).
- What the Engine did: only 3 of the 15 were still waiting in the bank (Whiplash, Asuran, Nayakan); the other 12 had
  already filled slots and never post twice (no repeats). The 3 were remade the same afternoon, passed inspection, and
  are ready (bank target 4: the Refresh run adds one new breakdown under the new rules).
- The text-overlap check found labels on labels in 5 of the 12 used plans (scene labels side by side, a chain step
  number, ACOUSMÊTRE's accent reaching the kicker): fixed in the plans, and the technique kicker now moves up for an accent.
- Checked here: all 15 pass the stay-green check and the plan check at Make; Kaithi's audio made with the cut (the ask
  gone from the sound and subtitles); stills of 5 reels looked at; text-overlap check run on all 15.

## 3 Dec 15:20 — Stay green, for the whole agent: 14 approved songs, the rules in the plan check
Harish approved the rules and, after hearing each song as Instagram plays it, 11 more songs. Now code, not memory:
- The plan check (`check_stay_green`, from 4 Dec, every series): refuses a YouTube thumbnail (`maxresdefault` = the poster),
  any ask on screen, in the caption or the first comment (tag, send, comment, follow, vote, "1 or 2", 👇), a movie update
  without the face badge, and an Instagram song shorter than a music-only reel. Test `tests/test_stay_green.py`.
- Songs: 14 approved, each with its moods and length (`music.ig_audio.seconds`); 13 uploads blocked (voice-over intros:
  Instagram cannot start a song later, so Vaathi Coming and Aalaporan cannot be trimmed; Hukum, Kaavaalaa, weak Badass uploads).
  All in the song log. The brief lists each song with its name and length. Still no song for sad, emotional, comedy, nostalgia.
- The 15 breakdowns in the bank were all made before the rules (thumbnails, "Send this to...", "Comment 1, 2 or 3"):
  none of them fills a slot now (`post.stale_bank`), and the brief counts only bank reels that pass.
- Rules written down: AGENT.md 5.2, 5.3, 5.4, 5.5, 5.10 #13, 5.11; templates/README; playbook #34 (no asks; #30 retired);
  the movie-updates, breaking and breakdown series cards; skills plan-reel and score-reel; the Plan and Refresh run cards.
  The brand sign-off "SEND TO THAT FRIEND" is retired. Reference plan: `plans/reference/update-badge.json`.

## 3 Dec 14:00 — Stay green: face badge hook, no asks, no words on words; tonight's reels remade
Harish (13:16): Instagram stopped recommending the page for "unoriginal content" (the 08:30 Vrushakarma update). Causes found:
every plan used YouTube's thumbnail (the official poster) as its main picture; every update ended with a tag/send/comment ask
(Meta never recommends engagement bait); overlapping labels on the rocket. Harish approved the new look on four samples.
- Movie updates: title `hook: "badge"`: the film's face in a small round badge (a trailer frame, at most 3 s), our own number
  counting up as the hero, the lines laid out under it; VS openers use two round badges; an optional `source_line` on data screens.
- Breakdown title: the trailer frame framed, never edge to edge. End cards carry an information chip (`note`), never an ask.
- Every frame notes its text boxes; two lines on each other for 0.25 s fail the reel check (`no_text_overlap`). Fixed what it
  found (rocket labels, VS names, dateline over the match heading, the board stamp, cut-off card words). 6.8 no longer shows as 7.
- Today: 18:00 Friday race, 20:00 Soorarai Pottru (Prime Video mark cropped out), 21:30 Jailer cameo map and both reserves
  remade in the new look; breakdown voice lines unchanged, so no new voice credits.
Next: Harish approves a new song list, then the rules go into AGENT.md and the plan check (no thumbnails, no asks, badge size).
Tests: all 23 pass.
## 2 Dec 13:30 — Songs: Harish's answers, a song log, daily suggestions, more variety
Harish (13:18): Pavazha Malli is fine, Raga of Revenge is a bad song, Pesamale (on the Scene reel) is fine; "keep finding
more, suggest more songs, let me approve, keep a log, keep adding diversity".
- Pavazha Malli approved (romance, feel good, soft); Raga of Revenge blocked.
- `niches/tamil-cinema/knowledge/song_log.csv`: every song suggested, approved or blocked, with the date and why. The
  Refresh run adds up to 3 new hits a day (status to_hear), moods no approved song fits first; the panel lists them under
  SONGS TO APPROVE with their Instagram links. Only a Workshop session records his yes or no.
- The plan check refuses yesterday's song when another approved song fits the same mood.
- He chose to post the new Tamil Song War version at 21:30: it is no longer a reserve; the Nayakan breakdown moved to the
  bank with no song (its Raga of Revenge is blocked) and its 21:30 entry is skipped. Make now clears a reel's reserve and
  manual marks when its plan drops them.
Tests: tests/test_approved_songs.py; tests/test_history.py uses another film (Nayakan is in the bank now).

## 2 Dec 12:45 — Covers: the stars' faces big, no poster word cut at the edges
The remade updates' covers still showed the YouTube thumbnail in a card that keeps only its middle three quarters, so the
poster's own words were cut at both edges ("RAILE", "Hell Kadh", "KET VEL") and the faces stayed small (Hello Kadhal's
three stars full length). Now:
- Today: Pocket Novel and Makkal Kaavalan crop their title picture to the star's face, right of the poster's words; Hello
  Kadhal's faces sit on its big TRAILER letters, so its title uses the trailer frame with a clear face, zoomed onto it; the
  Tamil Song War version cuts the film's black bands off the left card.
- The title card takes `still_face` (0.3-0.7): it zooms 1.1-2.2 times onto the faces the engine found (engine/faces.py)
  and centres on them.
- From 3 Dec the plan check refuses a movie update whose title picture has neither a crop nor `still_face`
  (`check_cover`, `cover_rules`); at Make it is only noted. The planning runs can see YouTube pictures, so the skill,
  runs/plan.md, runs/refresh.md and the series rules tell them to look at the picture and crop it to the faces.
Tests: tests/test_viral_scene.py.

## 2 Dec 12:10 — Every update a viral scene of its own, a crazy hook with an emoji burst, words never out of frame
Harish (10:36-10:41): none of yesterday's ask reached the reels; every update needs its own viral render like the tennis match, a crazy hook ("TAMIL SONG WAR" with fire emojis popping), bigger actors on the cover, no word ever out of frame, all of it drilled in from the run to publishing. The gap: the plan-reel skill, runs/plan.md, runs/refresh.md and the series reference still said "same build as the reference (26 Nov): number, bars, ladder; not less, not more", and nothing checked the new rules. Now:
- Six new playful scenes in the bulletin look (fight, tug, race, rocket, speedo, levelup) next to the match; `title.burst` pops emojis around the title.
- The plan check refuses an update (reserves too) without a hype word and a burst on the title, without a playful scene, or with the scene of another update that day or of the last 3 (`hook_rules`, `fun_scenes`; at Make a repeat is only noted). Pacing minimums for the new scenes; fight and tug scoreboards follow the match rules; views on a race, rocket or speedo must say money: false.
- The Brain's notes (skill, run cards, series rules, story shape, title pattern), the brief (scenes lately, free scenes) and a new reference plan (plans/reference/update-viral-scene.json) all describe the same build. AGENT.md 5.8 and 5.4 first.
- The runtime shrinks any text line to the safe area at every moment (slams, word-by-word lines, pills, money lines); the end card's ticket steps below a long line instead of covering it.
- Covers: taken while the title still or the VS cards are fully in view; the still card is 880 x 600 on the remade updates, the VS cards 450 x 620.
- Today: Aasa Aththaan speedometer (15:30), Arya level up (17:00), Makkal Kaavalan trailer rocket (18:00, God Mode), a TAMIL SONG WAR boxing version of the 08:30 reel that waits for Harish's "post now". Sarpatta gives God Mode to the update (one song a day). The 11:00 slot had already posted the old-style Scene reserve (the reserves were held 4 minutes too late); the Train reserve stays held.
Tests: tests/test_viral_scene.py (new), all 23 pass.

## 2 Dec 11:20 — Songs: only the ones Harish approved, each on a reel whose mood it fits
Harish: the song war reel got a spoof song again, and songs often do not fit. Cause: Instagram has no official Tamil film songs, so the Post run matched user uploads by title, and anyone can upload a spoof under a hit's name; the backup song was picked by reel id, whatever the mood. Now (music.ig_audio.approved_only): a song goes on a reel only by its id from Harish's approved list (Pesamale; God Mode from the Scene vs O.M reel he liked), and only when the plan names the reel's mood and the song fits it (music.ig_audio.moods). No title match, no library search, no backup outside the list; otherwise the reel keeps our own free music. Don'u Don'u Don'u (the spoof) is blocked. New songs wait in music.ig_audio.to_hear until he says yes. The plan check refuses any other song from 2 Dec (tests/test_approved_songs.py).

## 2 Dec 07:30 — Today's updates brought up to Harish's rules; hook rules in the plan check
The 05:37 Plan run wrote plain news hooks without emoji, a versus angle (Alaakaa Loova vs Aasa Aththaan) without the VS opener, and Makkal Kaavalan without a song. Fixed by hand: emoji insight hooks on all four, a VS opener with both songs' stills, Bullet Song (The Warrior) for the cop film. New plan check `hook_rules` (movie-updates, from 2 Dec): an emoji on the title lines, title.vs for angle_type versus, ig_audio required.

## 1 Dec 18:05 — Money on the scoreboard reads as money
Harish: show ₹ and CR on money values. The plan check now refuses a money round on a match scoreboard (money: true, or ₹/CR in its label) unless each value looks like ₹139 CR; such values may be up to 10 characters and the template shrinks them to fit. For future reels only.

## 1 Dec 17:50 — Pace in between; VS leaves with the faces
Harish: 27 s is too slow, go in between; the VS stayed after the faces left. Pacing now 1 s + 4.5 words/s, match 2.2 s a round; tonight's update is 3.7 + 9.5 + 4.0 + 4.8 = 22 s. The VS title fades the faces, the VS and its ring out together, with no faint VS word behind.

## 1 Dec 17:35 — Reading pace, calmer motion
Harish: the reel is too fast and too much moves at once. New plan check `pacing` (config/engine.yaml, bulletin): each screen at least 1.2 s + words/3.5 (min 2.5 s), a match 2.6 s per round + 2.5 s. The match plays a 2-shot rally per round, then the ball rests while the numbers hold; the result gets its own time. The own backdrop drifts slower, with fewer specks and no light bands; the VS cards and players bounce slower. Tonight's 18:00 plan: 4.6 + 12 + 4.6 + 5.8 = 27 s.

## 1 Dec 17:15 — Scoreboard: big and simple
Harish: the reel goes by fast, so the scoreboard must be big, simple and legible. The match scoreboard is now a running tally (NAME 2 – 1 NAME, scores 112 px) with only the current round under it (label 46 px, numbers 62 px). New plan check: 1-3 rounds, names ≤10, labels ≤16, values ≤6. Movie Updates gets a "legible first" rule. Tonight's 18:00 Scene vs O.M plan drops its heading so the board has room.

## 1 Dec 2026, 17:00 — Fresh every time: hashtags, songs, angles, builds, emoji, a playful match scene (Harish)
The plan check now refuses (config/engine.yaml `hashtags`, `angles`, `music.ig_audio`): more than 5 tags, fewer than 2 about
the reel, more than one of #fyp/#viral/#reels, a generic tag on two posts in a row, 3+ tags shared with the post before; a
blocked song (Veezha Veera, a spoof upload) and one song on two reels a day; an update without `lead.angle_type`, the same
angle on a third update a day, the same screen build as either of the last two updates. Backup songs pick Harish's approved
ones first; spoof/parody/comedy uploads never match. Bulletin gets a `match` screen (two drawn players on a court with a
broadcast scoreboard) and emoji in text (the render machines install the emoji font); the title card keeps the still for
the whole 3 s title, which is the cover. Movie Updates' rules tell the Plan run all of this. Tests: tests/test_fresh.py.

## 1 Dec 2026, 14:30 — Original content built in: updates in our own look, checked before they are made (Harish)
Instagram's Original Content Guidelines: a reel whose picture is someone else's (full-screen stills, posters) with our text
on top is not original, and crediting does not change that. The Bulletin look gets `backdrop: ours`: our own background,
the film still only as a small framed tile for at most 3 s, no poster end card, and an optional voice with subtitles.
Movie Updates use it, music-only by default (no voice credits). The plan check (`originality` in config/engine.yaml,
AGENT.md 5.10 #11) refuses an update without our angle (`lead.analysis`), without 2 of our own charts, with a long or
repeated still, or without its sources in the caption; breakdowns pass by their voice; other series get a note for now.
Samples: plans/samples/2026-12-01-sample-original-*. Test: tests/test_originality.py.

## 1 Dec 2026, 13:00 — Today's reels remade with our own music and a credited Instagram song (Harish)
Today's unposted reels (updates, breakdowns, reserves) had film music in the file: their plans now name our own free track,
and the update's film song becomes its Instagram song (id from ig_trending.json). Breakdowns get a backup Instagram song.
Updates' song louder against our sound effects (`music_only.video_volume` 30). A film track with no free stand-in in the
library now takes our own tracks from engine/music_index.json.

## 1 Dec 2026, afternoon — A credited Instagram song on every reel, with a backup (Harish)
The 08:30 O.M update went up with Instagram's own song (the API works); the 11:00 Scene reel's song (Tum Tum) was not on
Instagram, so it fell back to the film-score folder and was flagged. Now every reel gets its no-music copy and an Instagram
song: the plan's, else a backup from the songs Instagram already took, chosen by the reel id (`music.ig_audio.backup`).
Also: a reviewed sample can be posted at once (post workflow `sample` + `drive_reel`); two code-made tracks of our own in
Drive music/free. Test `tests/test_backup_song.py`.

## 1 Dec 2026, noon — Undone: Trailer Breakdown pause, news cut to 2 a day, hook rules (Harish)
Harish did not ask for these; they are undone (Control Room undo, series file, rules). New hooks are shown first as sample
reels (plans/samples, Drive rehearsal/samples-1dec, never posted). The licensed-music fix and Trial Reels off stay.

## 1 Dec 2026, morning — Licensed music only, Trial Reels off, Trailer Breakdown paused: the "not original" flag (Harish)
Instagram flagged 10 reels "may not be original to you" and stopped showing the page to non-followers (reach about 1,000 a reel
before 24 Nov, about 150 after). Cause: the 30 Nov "own" music library is film background scores (MassTamilan files; the Scene
Respectaa reel matched "Sai Abhyankkar · OG Aadhiyaman"), plus reels made mostly of official song or trailer video. Now
`music.licensed_only`: only tracks marked free to use (Drive `music/free/`, or `"licence": "free"`) are mixed in; the rest are
swapped for a free track or dropped at Make and named by the plan check; a music-only reel with no music is held. Every series may
name an Instagram song (`music.ig_audio.series: all`). Trial Reels off (they reach only non-followers). Trailer Breakdown paused.
Hook and originality rules in rules/viral_factors.md. AGENT.md 5.4; test `tests/test_licensed_music.py`. Posting stays on hold
until Harish checks a test reel.

## 30 Nov 2026, near midnight — Why Trial Reels stopped: Instagram's daily cap (Harish)
A live test (an update as a Trial Reel with "Veezha Veera" attached) was refused with the same "unexpected error" as every
Trial Reel since 15:30 IST; normal posts still work. Instagram caps Trial Reels per day (unpublished, about 5) and blocks them
for a day or more over it; we had posted 8 in 16 hours. Now: at most 5 in any 24 hours, the rest normal; after a refusal,
normal posts for 3 hours, then try again (`post.trial_room`, `post.trial_reels.max_per_day`, `block_hours`). An update gets its
Instagram song as a normal reel too. Nothing was posted by the tests.

## 30 Nov 2026, close of day — Instagram's own trending music on every Trial Reel, like posting by hand (Harish)
Meta's Instagram Audio API attaches a song from Instagram's licensed library at upload. Before each Plan and Refresh run the
Engine lists Instagram's trending music and finds the Weekly run's trending songs in it (`engine/ig_audio.py`,
`data/music/ig_trending.json`, daily job `ig-music`); the Plan run picks one per movie update by mood (`"ig_audio"`; updates only, breakdowns keep our own music); Make saves a copy
without our music; the Post run uploads it as a Trial Reel with the song (voiced: song 25%, voice 100%). Refused: our own music,
as before. Test by hand: post → Run workflow → `ig_try` = auto (one made update as a Trial Reel, its
baked song swapped for Instagram's own). Tested live the same night: Instagram's "music" search holds no Tamil film song, but its **original sounds** do (the
audio "Use audio" reuses). The Engine picks the film's own song among them (not covers or mixes; `ig_audio.score`); Instagram
took 8 of 8 on unpublished test Trial Reels (Veezha Veera, God Mode, Raga of Revenge, Monica...), copyright check clean.
An update's planned song now becomes its Instagram song at Make; the file gets our own music (job `ig-music-probe`).

## 30 Nov 2026, close of day — Trial Reels retried, not dropped; no film songs baked into the file (Harish)
From 15:30 IST every Trial Reel was refused at publish ("An unexpected error has occurred. Please retry your request later.")
and posted as a normal reel on the first refusal (21:30: Pariyerum Perumal, Soorarai Pottru). Now the same upload is published
again after 30/60/120 s, then from a fresh upload with its Drive link open until published; only then a normal reel, with an
alert. Trial Reels are uploaded at their slot, not hours ahead (`post.trial_retry`, `post.early_upload_trial`, `engine/post.py`).
Film songs baked into the file (Monica, Veezha Veera...) got copyright matches and the unoriginal label: `music.own_only` puts the
file's music back on our own library from its strongest part (the fallback); a plan naming a film song is swapped at Make (`engine/own_music.py`),
refused while planning. AGENT.md 5.4, 5.5 (Trial Reels); test `tests/test_trial_music.py`.

## 30 Nov 2026, late — Second security audit: outside text never becomes a command (Harish)
History rewritten (no personal email, no Drive numbers), logs before the fix deleted, music lists by file name. Then: yt-dlp gets only
YouTube and Instagram pages after "--" (a planted "--exec=" link could have run a command on the laptop or a job); plan pictures over
https only, under engine/.cache only; public-bound files lose Drive numbers; the Control Room link kept out of the repository
(`tools/clip_helper.py`, `engine/clips.py`, `engine/study.py`, `engine/render/assets.py`, `engine/mask.py`, `engine/guard.py`; AGENT.md 21).

## 30 Nov 2026, night — Audit: breakdowns failing, said wrong and too alike; save retries; security (Harish)
| Piece | Where | In one line |
| --- | --- | --- |
| Breakdowns failed to render | `templates/_shared/runtime.js` (`cue`, `prog`) | A cue given as a plain word ("cues": {"phrase": "உயிர்"}) became a time that is not a number (a text has its own `.at()`), and the drawing stopped: both breakdowns of 30 Nov. A word is now read as a word, and a NaN time draws nothing |
| A missing music track held a reel | `engine/render/audio.py` (`track_ok`, `stand_in_track`) | 29 Nov: two breakdowns held for tracks gone from Drive. Now a stand-in of the same mood plays; a broken cached copy is fetched again |
| Years and dates said wrong | `engine/tamil_numbers.py`, `audio.py`; AGENT.md 4.4 | "1993-ல", "ஜனவரி 29", "₹644 கோடி" said as Tamil words for both voices; subtitles keep the digits (timings joined back) |
| Breakdowns too alike | series card `breakdown_variety`, `graphics_cooldown`; `engine/plancheck.py` (`check_breakdown_variety`), `engine/brief.py`, `engine/music_index.py` (`data/music/library.json`), `engine/drive.py`; AGENT.md 5.4, 5.8 | Measured: 2 tracks in 9 of 14, every hero a scene, the same closing line. From 1 Dec: 7-day music rule, the Drive library's strongest tracks, hero kind at most twice in a row, no look-alike scene or closing line, one angle per day. Decided while planning; Make never holds for it |
| Saves lost when two jobs pushed at once | `daily.yml`, `music.yml`, `study.yml`, `engine/edits.py`, `watch.py`, `sync.py` | The retry's rebase had no git name and failed: the 29 Nov nightly (brief, metrics), two study runs, two music runs |
| The clock had no quick watchdog | `tools/run_due.py`, `runs/renew/dispatcher.md`; AGENT.md 4.3 | GitHub fires the hourly watchdog only every 7-9 hours; the hourly check now restarts a stopped metronome |
| Security | `engine/mask.py`, `engine/settings.py`, `requirements*.txt`; AGENT.md 21 | Private Drive and Sheet links hidden in job logs and summaries; Python packages at exact versions (yt-dlp open). History and all 27 branches scanned: no key, no email in files. Workshop sessions no longer merge with GitHub's merge button (email privacy) |
| Tokens | `engine/brief.py`, `runs/renew.md`; AGENT.md 15.1 | Older-look clip lists left out while those series are paused (about 1,500 tokens a Plan or Refresh run); the chat manager lists 20 chats |
| Tests | `tests/test_tamil_numbers.py`, `tests/test_variety.py` (new), `test_guard.py`, `test_run_due.py` | |

## 30 Nov 2026, 18:00 — Brain on the new account: one standing chat manager; self-test line made plain
On this account a chat that a scheduled task starts fresh gets no chat tools (it cannot start a chat or move a task), so the
fresh chat manager stopped at step 1 and changed nothing. Now one standing chat manager, made by a Workshop session, is woken
by its 03:17 task with `RENEW`; it never makes its own successor (AGENT.md 4.2, `runs/renew.md`, `renewer.md`, `tasks.json`,
`chats.json` keeps it). The Haiku dispatcher read "RUN selftest" as check-only; `dispatcher.md` now says to always start it.
Results: RENEW passed (new dispatcher, 6 tasks moved; Claude's safety check refused 2 deletes and 1 archive, finished by the
Workshop); self-test passed (plan check OK, synced to main); metronome restarted (the transfer had cancelled it at 16:43).

## 30 Nov 2026, 17:40 — New home: inikkiplan-web/inikki-reels, Brain on the new Claude account
The repository was transferred to `inikkiplan-web/inikki-reels` (secrets and safety settings came with it); the old account's
scheduled tasks are off. Every address now points to the new home: AGENT.md (4.2 and 19 say so), GUIDE.md, smoke check,
laptop helper and its .bat, the chat manager and dispatcher cards, the page, privacy and terms. Control Room page published
from the new account (its link is kept out of the repository since the 30 Nov audit; GUIDE.md, README.md, control-room/instructions.md).
New cloud environment `inikki-reels` (limited network, package managers, 7 hosts; AGENT.md 4.2). Guard and all tests passed.

## 30 Nov 2026, 09:40 — No reels this morning: the chat chain ran out (fixed)
Each day's chat manager made the next one, so the chain grew one step a day; Claude allows 8. The dispatcher was step 8 and
was refused when it tried to start the Plan run (05:37 and every hourly catch-up). Plan run started by hand at 09:39.
Now the scheduled task starts a fresh chat manager each night (`runs/renew.md` step 7, `renewer.md`, `tasks.json`, AGENT.md 4.2).

## 30 Nov 2026, 00:10 — Trial Reels: the real cause (Harish's tests)
A reel sent straight up (resumable upload) posts as a normal reel even with `trial_params` and `share_to_feed: false`.
Sent as a link (`video_url`), the same reel landed in Trial reels (test DgVea23hnBD, confirmed by Harish). Now every Trial Reel
goes up from a Drive link that is open only until Instagram has fetched it (`post.create_from_link`,
`Instagram.create_reel_from_url`). If that fails, the reel posts normally in its slot.

## 30 Nov 2026, past midnight — Trial Reels really trial (Harish: "it posted on my main grid")
Instagram reads `trial_params` (a wrong value is refused) but the reels kept going to the grid: `share_to_feed` was sent as true,
or left out (it then counts as true). The one real trial on the account (made in the app) reads `is_shared_to_feed: false`.
Now a Trial Reel is created on API v25 with `share_to_feed: false` (`engine/instagram.py`). Check without posting:
daily job `trial-check` (`engine/trialcheck.py`). First real test: the 08:30 post on 30 Nov.

## 30 Nov 2026 (night of 29 Nov) — Audit; every reel a Trial Reel; Breaking with no key; on-time trailers (Harish)
Report: `lab/results/2026-11-30-audit.md`. Claude use on 29 Nov about $7.20 (list prices); the dispatcher alone $1.46.
| Piece | Where | In one line |
| --- | --- | --- |
| Every reel a Trial Reel | `config/engine.yaml` `post.trial_reels.series: all`; `post.publish`, `post.create`; page Setup; tests | Hashtags stay in every caption; refused at upload or at publish → the same reel posts normally in its slot |
| Breaking with no key | `engine/watch.py` (`fire_breaking`, `save_leads`), `watch.yml` (may save), `tools/run_due.py` (`breaking`), `runs/breaking.md`, `config/agent.yaml` | The wake keys were never set and the task's chat was gone: no lead ever woke it. Now the lead is saved in `data/control/breaking.json` and the hourly check starts the run |
| Hourly check | `runs/renew/tasks.json` (07:37-22:37) | Missed runs start sooner; Breaking rides on it |
| One-line dispatcher | `runs/renew/dispatcher.md`; `runs/renew.md` (40 chats, old tasks cleared) | It read old reports: 285,000 tokens a message by evening |
| On-time trailers and fetch | `runs/renew/tasks.json` clock (`TICK trailers` 04:52, `TICK fetch` 23:05); `fetch.yml` (no GitHub timer) | They ran 4-7 hours late, after the Plan run they feed |
| Advisor voice by name | `runs/refresh.md`, `weekly.md`, `monthly.md` | Digest and reports use skill `advisor-voice` |
| Anthropic's advisor | AGENT.md 15.1 | Measured: it would add use here, not save it; left off |
| Tests | `tests/test_run_due.py` (new), `tests/test_quality.py` | |

## 29 Nov 2026, night — Reviews are Trial Reels too (Harish)
`post.trial_reels.series` adds movie-review and trusted-review; only movie updates and breaking news go to followers first.

## 29 Nov 2026, evening — Heat, followers first for news, no repeats, no length rejections, YouTube fetch (Harish)
| Piece | Where | In one line |
| --- | --- | --- |
| Update Machi only | `sources.yaml` `scouts` (@update.machi; Chennaiist, Karanta paused) | Only its film posts count |
| Heat | `engine/firsts.py` `velocity`, `heat_batch`; `watch.py` (likes, comments, views; rank + heat; HOT wake; `liked_by_kind`); `sources.yaml` `watch.heat` | News ranked by importance and how fast people like it; hot posts wake the Breaking run |
| One news list | `brief.news_lines`, `runs/plan.md`, `runs/refresh.md`, updates card | Top 8 with tags replaces three sections (fewer tokens); updates and industry news picked from the top |
| Followers first for news | `config/engine.yaml` `post.trial_reels` (`enabled`, series), `post.trial_of`, `tests/test_quality.py` | Trial Reels had never been on (YAML read `on:` as a yes/no word); now breakdowns and Watch This Next only |
| No repeats | `engine/history.py`, plan check, `post.repeat` in the filler, brief line, bank on the page | Vikram Vedha: reference reel 13 Nov, posted again 28 Nov; nothing checked breakdown films |
| No length rejections | series cards `length_free`, plan check, `render.py`, `post.long_enough` | Only the breakdowns' length rule goes |
| YouTube fetch | `tools/clip_helper.py` (titles of any length), `engine/autofetch.py` (reasons kept, flagged sign-in = refusal), GUIDE | 0 of 8 for 5 nights: a matching bug, and YouTube blocking the saved sign-in (Harish: new cookies from a private window) |
| Tokens | `config/engine.yaml` `brief.max_tokens`, `status/brief.json`, Usage tab | Brief size shown; the Breaking routine must start a fresh session (it is bound to a 13 Nov long chat) |

## 29 Nov 2026 — Priority 3: news speed; Priority 4: visual guardrails (Harish)
Study: `lab/results/2026-11-29-news-speed.md`. The Train trailer was on Saregama Tamil's channel at 17:03 on 27 Nov; the watch
(then only with the posts) saw it at 21:31 and never woke the Breaking run. Chennaiist: 266 posts in 15 days, few film news,
first once. Karanta and Update Machi: names not confirmed (live check: no Karanta name exists; @updatemachi exists but has 1
post, so a name now needs 3+ recent posts); the watch tries likely names daily; Harish to send the exact names.
| Piece | Where | In one line |
| --- | --- | --- |
| First sources | `engine/firsts.py`, `sources.yaml` `first_sources` | 34 official YouTube channels (free feed) every pass, 6 official Instagram accounts a pass in turn; kind + big name + calendar film = score |
| Official proof, fast wake | `engine/watch.py`, `runs/breaking.md`, `plancheck.check_first_source` | An official drop at score 4, within 3 h, wakes the Breaking run with the link; `lead.first_source` counts as proof; 3 wakes a day, 07-23 |
| Watch every 20 min | `.github/workflows/watch.yml`, `runs/renew/tasks.json` ("TICK watch"), `post.watch_due` | 05:00-23:40 by the metronome; the Post run reads the news only if the watch is over 50 min old |
| Off-screen industry news | `sources.yaml` `watch.industry`, `gossip_words`, 2 news searches; brief, panel, page | Deals, money, projects, people, rules; gossip dropped, politics as before |
| Fast pages | `watch.resolve_scouts`, `is_film_post`, `after_official_min`; panel and page | Karanta, Update Machi by candidate names; film posts counted strictly; minutes after the official upload |
| Face-safe crops | `engine/faces.py` (OpenCV YuNet, fetched with a checksum), `engine/render/assets.py`, `render.mjs`, `templates/_shared/runtime.js` `keepFaces` | Every crop in every look keeps the main faces inside; doubtful boxes and crowds left out; golden check passes on 5 looks |
| ₹ only for money | `templates/bulletin/template.js`, `plancheck.check_money`, series card | Bars and ladder honour `unit`; plan check refuses ₹ on dates/counts and a money unit on a non-money fact; unit required from 30 Nov (caught the 22 Nov Pongal ladder: ₹1 CR, ₹2 CR, ₹3 CR for a count of films) |
| Cover on every reel, fix-it loop | `engine/visual.py`, `engine/render.py`, `engine/make.py`, `config/engine.yaml` `visual` | Cover moment checked (blank, dark, blurred, face), best title moment if not; ₹ fixed before the plan check; a lost face re-centred and the reel made once more with the same voice; notes list "Fixed by itself" |
| Tests | `tests/test_watch.py` (extended), `tests/test_visual.py` (new) | |
| Found on the way: music | `engine/music_index.json`, `drive.sync_music` | All 16 library tracks still pointed at the old Google account's files (deleted): today's 20:00 and 21:30 breakdowns failed ("File not found"). New ids from the music folder; a missing track is now named, not a crash of the whole step |

## 26 Nov 2026, evening — Updates built as on 20-21 Nov (Harish)
Skill `plan-reel` now spells out the 20-21 Nov update build (title, 2-3 moving fact screens, end; 6-9 hits), used by
the Plan run and the evening Refresh rewrite alike (`runs/refresh.md`).

## 26 Nov 2026, later — Opus medium, no animation floor (Harish)
Plan and Refresh on Opus at medium effort, not high (cheaper; Opus was what made the good reels). The motion floor is
removed from the plan check: a hard minimum could push plans to over-animate. The Plan run builds each reel like its
series' reference plan, not less, not more. Trial Reels and the cover fix stay.

## 26 Nov 2026 — Motion back, Trial Reels for every reel, safer covers (Harish)
Root cause of the quality drop: on 23 Nov the Plan and Refresh runs moved from Opus to Sonnet to save tokens. Same story,
two plans: 21 Nov (Opus) Suriya ₹643 Cr had two animated bar charts; 25 Nov (Sonnet) Suriya ₹770 Cr was three plain text
cards with the numbers typed on. All 6 updates of 25 Nov were text cards only; sound hits fell from 7 to 5 a reel. Fixes:
Plan and Refresh back on Opus (`thinking_models`), and a model-proof `motion_floor` in the plan check (`check_motion_floor`,
series cards). Every reel now posts as a Trial Reel, non-followers first (`post.trial_reels`, falls back to a normal post if
Instagram refuses). Cover frame kept clear of transitions; no cover time = 2.6 s, not 1 s. Report:
`lab/results/2026-11-26-quality-drop-root-cause.md`.

## 25 Nov 2026, night — Breakdown length eased (Harish)
Aim about 50 s (`length_s` [50, 90]); the plan check refuses under 48 s (`plan_min_s`); 45 s is the hard floor
(`strict_length.floor_s`): inspection holds a made breakdown under it and the post job never uses a back-up under it.

## 25 Nov 2026, evening — Laptop run only as a rare fallback
The Manual work tab shows the laptop run only after the cloud fetch failed 3 nights in a row (`manual.fetch_fails`,
`autofetch` counts `fails_in_a_row`); one alert when that happens. Tab text and GUIDE.md say so.

## 25 Nov 2026, later — No short breakdown by any route
Plans aim at 64 s or more (`margin_s`), inspection holds a made breakdown under 58 s, and a saved reserve or bank breakdown
under 60 s is never posted (`post.long_enough`). Cloud fetch tested live: 15 of 18 items fetched with the YouTube sign-in.

## 25 Nov 2026 — Breakdowns never short; fresh reels first; three trusted critics; cloud fetch with yt-dlp; clearer notes
Breakdowns came out 40-50 s because plans asked for 40-70 s and the plan check could not measure a voiced stage reel. Now
`length_estimate` (0.076 s a Tamil letter, measured on 20-23 Nov reels) and `strict_length` refuse a breakdown under 60 s
from 26 Nov (`plancheck.check_look`). Posting is fresh first: a held or failed reel's slot goes to a reel made today that
missed its time, then a same-series reserve, then the bank, and any other reserve last (`post.pick_filler`; 23 Nov an
update reserve had taken a breakdown slot); the Plan run writes new breakdowns instead of re-using bank plans. Trusted
critics: Baradwaj Rangan, Prashanth Rangaswamy, Sudhir Srinivasan only; O.M and Sathyavan Savithiri reviews skipped
(`critics.yaml` `skip_reviews`); a late review is "skipped", not "missed". "A note from the thinking run" showed the
oldest 13 Nov lines every time; it now shows only the new lines (`sync.new_notes`). New nightly cloud fetch
(`engine/autofetch.py`, `fetch.yml`, 23:05 IST): yt-dlp tries the laptop list, signed in with the secret YOUTUBE_COOKIES.

## 24 Nov 2026 — Only 1 of 6 reels: empty slots filled from the bank; every push runs all tests
The Plan run planned 1 reel and stopped (thin news), and the post job left the 5 empty slots silent while 4 bank reels were
ready. Root cause of repeat failures: only the Guard's test ran on push, so bugs like the 23 Nov brief crash reached main.
Fixes: `post.fill_empty_slot` (reserve, then bank), "Fill the day" in `runs/plan.md`, `tests/test_brief.py`, all tests and a
code check on every push (`tools/check_code.sh` in `guard.yml`). Later the same day (Harish): the Today tab shows each empty slot with the reel that will fill it, and the bank list (`post.fill_preview`, one picker shared with the post job). Report: `lab/results/2026-11-24-missing-reels-root-cause.md`.

## 23 Nov 2026, evening — Chat manager; model and effort as one setting
The daily renewer became the chat manager (`runs/renew.md` step 6, rules in `runs/renew/chats.json`): it archives finished
runs, old helper chats and Harish's finished chats, never deletes, keeps THE CONTROL ROOM and named chats. Model and effort per
thinking run: `thinking_models` in `config/agent.yaml`, printed by `tools/run_due.py` for the dispatcher; changeable from the
Control Room chat ("plan on opus"). Plan and Refresh: Sonnet high. Closed by hand today: 4 old chats.

## 23 Nov 2026 — Token audit: the clock leaves Claude
Measured today (list price): clock chat about 765,000 tokens a tick, 13 ticks, about $10 a day; dispatcher about 550,000 a
message, about $5 a day; Plan run (Opus) $4.50; Refresh about $2. Two doorbell chats cost twice the thinking. Causes: the
weekly renewal answered "noted" to its own RENEW (scheduled messages arrive as notifications), and long chats with ticks
hours apart pay their whole context again at every tick (the cache has expired).
| Fix | Where |
| --- | --- |
| Clock → GitHub metronome, no Claude | `tools/metronome.py`, `.github/workflows/metronome.yml`, `metronome-watch.yml` |
| Renewer acts on RENEW inside a notification; renewal daily; cheapest model | `runs/renew/renewer.md`, `runs/renew.md`, `tasks.json` |
| Catch-up checks 5 → 2 a day | `runs/renew/tasks.json` |
| Plan and Refresh on Sonnet (AGENT.md 15.1 already said so) | `runs/renew/dispatcher.md` |
| Skill to repeat the audit cheaply | `.claude/skills/token-audit` |

## 22 Nov 2026 — Inbox files from the other Google account
The Engine could not bin Control Room inbox files the page made from another Google account (403), so every job listed them again. `relay._bin` now moves such a file to `control/applied` instead, and prints one line, not one per file.

## 22 Nov 2026 — Study job transcribes again
PyAV 19 dropped an option faster-whisper still uses, so every short failed ("metadata_errors"). `requirements-study.txt` now pins `av<19` and `faster-whisper<1.3`.

## 22 Nov 2026 — Storage is 15 GB, not 30
Harish: the account has 15 GB. Cap 15, warn 11, tight 13; finished reels 30 days (14 tight); clip library 5 GB, pictures 2 GB.

## 22 Nov 2026 — Laptop run as a double-click
`tools/iNiKKi Laptop Run.bat`: saved once in a Desktop folder iNiKKi; it fetches the newest `clip_helper.py` and runs it. Manual work tab: "How to do the laptop run" (set up once, every 15-20 days, stuck?); the laptop card says "double-click" instead of a command.

The design is AGENT.md. This file only says where the build stands, so a new Workshop session can pick up without re-reading everything.

## 22 Nov 2026 — Priority 2: Quick and Trusted Reviews with stars out of 5, a complete release calendar
Harish: a solid answer out of 5, two versions (quick, trusted), trusted reviewers, reviews automated, every release and every date change known.
| Piece | Where | In one line |
| --- | --- | --- |
| Trusted reviewers, scale, answers | `niches/tamil-cinema/knowledge/critics.yaml` (Harish owns; not Brain-writable) | 6 reviewers, min 3, verbal word scale, GO 3.5+ / WAIT 2.5+ / SKIP |
| Two review series | `movie-review` (Quick Review, release day), `trusted-review` (new, days 1-4); lineup `always: true` | Reviews stay on when extras are off (`dayplan.off`) |
| Stars screen | `templates/verdict/template.js` `stars`; references `plans/reference/review-quick.json`, `review-trusted.json` | Stars fill to the score, the number counts up, the answer stamps down |
| Score by code | `engine/plancheck.py` `check_rating` (plans from 23 Nov) | Average of own stars / verbal scale; refuses a made-up score or answer, an off-list or missing trusted reviewer, a quote without its source |
| Calendar | `engine/releases.py`, `data/releases_seen.json`; brief "Releases and reviews"; Weekly sweep of 8 weeks | Date changes kept by code, headlines that may move a date flagged, reviews due listed, a missed review raises an alert once |
| Control Room | `engine/panel.py` `releases`, page Next tab | Reviews per recent film (planned, due, missed) and the 21-day calendar with moved dates |
| Tests | `tests/test_reviews.py` (new); golden check on both review references | |

## 22 Nov 2026 — Priority 1 (A to F): breakdowns with one point and their own visuals, one laptop run, trending songs, 30 GB
Harish: breakdowns kept sliding back to the old look (report: `lab/results/2026-11-22-breakdown-root-cause.md`); drop the fixed structure; one Python script every 15-20 days with trending music; 30 GB Drive.
| Piece | Where | In one line |
| --- | --- | --- |
| One clear point | AGENT.md 5.7, series cards `one_point`, `avoid_phrases`, `engine/plancheck.py` `check_point` | From 23 Nov: `lead.point` (one sentence, 25 words), `src` on every screen (facts line by line, 2+ sources), no "3 secrets" formulas; the spine and the fixed technique screen are gone |
| Scene builder | `templates/stage/template.js` `scene`, `templates/README.md`, `check_scene` | A custom visual from the plan: 58 drawn icons, paths, fall/blast/light/swap, links, counter, camera push-in; selftest keeps icons in sync |
| Hero and cooldown | series cards `hero_kinds`, `graphics_cooldown`, `check_cooldown`; brief "Cooling now" | Every breakdown has a hero drawn for its film; the speedometer once in 10 breakdowns, other stock screens not twice in a row |
| References | `plans/reference/breakdown-f1-real-racing.json`, `breakdown-scene-viduthalai.json` | F1 (cleaned of the formula) and Viduthalai with two scenes; `reference: true` skips the sequence checks |
| Laptop run | `engine/laptop.py`, `engine/manual.py`, `tools/clip_helper.py`, daily `laptop --publish`, `--sort` in trailers/study/music jobs | One card, one command (`py clip_helper.py`), its list in `data/laptop/todo.json`, self-update, Drive for desktop or one drag into `from-laptop/`, 15-20 day cycle |
| Trending songs | `niches/tamil-cinema/knowledge/trending_songs.yaml` (Weekly run), `engine/music_index.py` (`hook_s`, `data/music/trending.json`), `post.py` | Music-only reels, from the song's loudest 8 s; a copyright match on a trending song posts (organic only, never boosted) |
| Storage | `config/agent.yaml`, `config/engine.yaml` retention | 30 GB cap, warn 25, tight 28; finished reels 60 days; clip library 12 GB |
| Control Room | `control-room/page.template.html`, `engine/panel.py` | Manual work text, reel rows show a breakdown's point, hero visual and song, Setup › Trending songs, storage of 30 GB |
| Tests | `tests/test_breakdown.py` (new), `tests/test_manual.py` (rewritten), golden check on both references | Local frames anywhere: `python -m engine.render <plan> --local --snap 1,4,8` (`engine/render/standin.py`) |

## 22 Nov 2026 — Why breakdowns slide back to the old look (report only)
Harish's priority 1A. Report: `lab/results/2026-11-22-breakdown-root-cause.md`. In 15 agent-made breakdowns the speedometer (`meter`) was used 8 times; the staircase, evidence board and race track 0 times. Causes: the custom visuals were coded by hand per film in the Workshop (the Brain cannot build); the series card's `graphics:` and `reference:` still point at the old screens; the motion library describes 68 graphics but Stage draws 20; the spine fixes 5 of 9 screens; facts are counted, not checked per line. Nothing changed yet; fixes wait for approval. Harish, 22 Nov: runner minutes are no concern (public repo); trending audio is fine for organic posts (copyright matters only for paid boosts).

## 20 Nov 2026 — Manual work tab
Harish asked for one place for every laptop job, with urgency, the command and a Done button.
| Piece | Where | In one line |
| --- | --- | --- |
| The list | `engine/manual.py`, `config/engine.yaml` `manual` | Trailers, library top-up, shorts to study, Drive sign-in: what, why, due, what suffers, the command |
| Warnings | same | An alert 2 days before a job turns urgent and again when urgent, once each (Drive `status/manual.json`) |
| Done | `engine/relay.py` `manual_done`, Drive `control/manual.json` | Marks the job and starts the trailer intake or the study job at once |
| Page and panel | `control-room/page.template.html`, `engine/panel.py` | Tab with a count badge, a line on Today, MANUAL WORK in the chat text |
| Tests | `tests/test_manual.py` | Levels, the 2-day warning, Done through the inbox, the panel section |

## 20 Nov 2026 — Post order by urgency; breakdowns in the evening
Harish: Om's release-day post should have gone first. Run cards and brief: the most time-critical reel takes the earliest slot (a film out today: 08:30, else the next), reviews from 17:00, evergreen reels in the evening. Day plan via the Control Room inbox: updates 08:30, 11:00, 12:30, 18:00; breakdowns 20:00, 21:30. Om's out-now reel posted with 'post now' today.

## 20 Nov 2026 — Release calendar: reviews on release day, "releases tomorrow" the day before
Release-day reviews were never planned (no calendar of releases). `niches/<niche>/knowledge/releases.yaml` (Brain-writable via Sync) feeds a "Releases" section in the Plan and Refresh briefs: on release day the Refresh run writes up to 2 First Verdict reviews (17:00 + next evening slot); the day before, one "releases tomorrow" Flash reel; a release on its day is never breaking news. Watch This Next was paused through the Control Room inbox (the pause had never reached the Engine: not in control/log.jsonl), and today's two Watch reels skipped.

## 20 Nov 2026 — Why today's Plan run did not start; the page read a stale file
The dispatcher's check (`tools/run_due.py`) counted the Workshop's booked Joker plan in plans/2026-11-20/ as "today is planned", so the 05:37 Plan run started nothing (no plans, no reels, nothing new on the page). Booked plans no longer count. The Control Room page fell back to the old Drive's panel.txt (stopped 17 Nov) when its search failed; it now defaults to the Engine's current panel.txt and never keeps a stale id; the old panel files were binned.

## 19 Nov 2026 — Control Room shows failed runs, YouTube, sources and the new runs
`status.job_end` keeps every failed run (last 40, with its log link); the panel carries `failed_runs` (7 days), `youtube`, `study` (sources by priority, last study result) and `fresh_updates`; the page shows a red notice on Today for failures in the last 24 hours, Setup → "YouTube and sources" and "Failed runs (7 days)", and "Open on YouTube" on each reel. The study job is labelled in Next. Page republished (artifact version 10).

## 19 Nov 2026 — Posting on time: why 2 reels were held, and the fixes
At 09:17 the Guard held posting because GitHub's Pages robot (github-pages[bot]) rebuilt the docs pages; it stayed held until Harish pressed Resume at 14:11, and held reels never came back by themselves. Fixes: github-pages[bot] is a trusted actor; after Resume, reels the switch held today are released and post oldest first, one per run, up to 8 hours late (`release_switch_holds`); an Instagram "processing failed" upload is tried once more with a fresh upload.

## 19 Nov 2026 — Fresh evening updates; post a bank reel now; Level Up handle
The Refresh run (16:37) rewrites the evening movie updates (slots from 17:00) with the day news (`fresh_updates`, brief + run cards). `engine.post --now` also takes a ready bank reel (posts it today, marks it used). Level Up Learning Filmmaking = @levelup_filmmaking. The old Thani Oruvan bank reel posts tonight and leaves the bank.


## 19 Nov 2026 — Approved: one-take voice, loop ending, source rotation, update variety, ₹ fix; 3 reels booked
Harish approved the v2 samples. Voice: the whole reel in one ElevenLabs take, cut between lines by letter times (`voice._one_take`, `voice.elevenlabs.one_take`); pronunciations now reach the approved looks (`render/audio.py`). Breakdowns end on a loop (CTA runs into the hook; the end screen fades to the opening frame). Sources: Kadhai Club and World Filmology on Instagram (read through Instagram's API in the study job), rotation by `lead.inspired_by` (`check_rotation`). Movie updates: `lead.film`, the same film once in 3 days unless `lead.new_event` (`check_variety`), the brief lists films covered lately; the ₹ sign only for money units (bulletin `money`). The three approved reels are booked at 20:00 on 20, 21 and 22 Nov (`plans/2026-11-2x/`, `"booked": true`; the Plan run keeps them). Samples folder removed.

## 19 Nov 2026 — The spine, the wide net, YouTube frames; samples v2
Harish: content and graphics good, scripts weak and slow. Breakdowns now follow a checked spine (hook > lead > body > loop > body > loop > body > cta, `beat` on each screen, `check_spine`), "bend the source" rules, voice 1.2x and short gaps (series card). Sources: 8 more channels read for topics (`study: titles`), a weekly source scout (`channels.scout`, `data/study/candidates.md`). Frames from YouTube for every wanted film (`engine/ytstills.py`, in the trailer job). Samples v2 in `plans/samples/*-v2.json`.

## 19 Nov 2026 — Illustrated graphics, drop-off-proof scripts, 3 sample reels
Harish: the graphics felt simple and repetitive; sources in priority Expert FX, Level Up Learning Filmmaking (Instagram), World Filmology; fight the drop-off; up to 90 s. New illustrated Stage screens `board` (evidence board), `climb` (staircase figure), `track` (race circuit), `layers` (what is under the surface); a breakdown may use a kind at most twice (plan check). Three voiced samples for review in `plans/samples/` (Joker stairs, Thani Oruvan villain, F1 real racing), rendered to Drive `rehearsal/samples/`; nothing posts. Library rollout waits for Harish's approval.

## 19 Nov 2026 — Breakdowns lead with a detail; channel study; YouTube Shorts
Harish asked to learn from Expert FX and World Filmology (Tamil, audio only) at no cost. Breakdowns now hook on one detail or a true story, with the technique as the why; new angles (hidden details, behind the scenes), film weeks (`part`), Hollywood films, 60-90 s (AGENT.md 5.7, 5.9). Four new Stage screens `detail`, `chain`, `quote`, `source` and the PART badge (`templates/stage/template.js`, reference `plans/reference/breakdown-graphics-demo.json`). Channel study: `engine/channels.py` (YouTube's free public feed, optional `YOUTUBE_API_KEY`) and `engine/study.py` (Whisper on GitHub's runner; audio from Drive `study-audio/`, a plain try, or the laptop helper's `--study`), workflow `study.yml` (AGENT.md 10.3). YouTube Shorts after Instagram in each Post run: `engine/youtube.py`, secret `YOUTUBE_OAUTH_REFRESH_TOKEN` from `tools/drive_signin.py --youtube`, private until Google's audit (AGENT.md 5.15). Whisper was not run in the Workshop (its model download is blocked here); the first `study` run is the test.

## 19 Nov 2026 — Control Room follows the Drive move; notices, digest, news, insights
The page read the old Drive's status file (stopped on 18 Nov), so runs, ✕ and sends looked broken. It now finds the newest `panel.txt` and sends to the inbox the panel names (Harish connects Claude's Google Drive to the new account once). Today: notices with a working ✕, "Today in short" digest, "News now" with check times; insights that change the day plan have Apply. Chennaiist is tier 1 (counts as trusted for breaking news). `control-room/page.template.html`, `engine/panel.py`, `engine/insights.py`, `engine/watch.py`, `sources.yaml`.

## 18 Nov 2026 — Drive runs on the sign-in only
The Drive sign-in (`GDRIVE_OAUTH_REFRESH_TOKEN`, new account, app In production) is now the required Drive key; the old robot key `GDRIVE_SERVICE_ACCOUNT_JSON` (old private-email Google project) is optional and is being deleted with that project.

## 18 Nov 2026 — Moving Drive to a new Google account
The sign-in app is now In production (no 7-day expiry). Drive moves to a new Google account: the old folder is shared with it, and the one-time job `daily` → `drive-copy` (`python -m engine.drive copy-old`) copies everything inside Google into the new folder; it is safe to run again. Then the old share and the old Cloud project are removed.

## 18 Nov 2026 — Home and privacy pages for the Google sign-in app
Google would not let the sign-in app be published (so its sign-in kept expiring every 7 days) without a home page and privacy policy. `docs/index.html` and `docs/privacy.html` are served by GitHub Pages and named on the app's Branding page. Drive is moving to a new Google account; the engine follows whoever owns the folder.

## 18 Nov 2026 — Dependabot allowed to start jobs; Drive sign-in expired
GitHub's own package checker (`dependabot[bot]`) started a job on 16 Nov, which the daily look-around counts as a stranger and holds posting. It is now in `guard.trusted_actors` (it gets none of our keys). Separately, every job from 17 Nov fails because the Drive sign-in (`GDRIVE_OAUTH_REFRESH_TOKEN`) expired: the Google app was still in Testing (7-day limit). Harish publishes the app and makes a new sign-in (AGENT.md 19.2). The Engine now signs its saves with GitHub's own bot address, so a stranger's account named "engine" no longer shows as a contributor.

## 16 Nov 2026 — Public: minutes are free, and everything says so
The repository went public on 16 Nov (old logs, saved files and the Gmail in history were cleared first). The health job already lifts the slow-down; now the brief tells the Brain there is no minute limit (plan the full day, reserves included), and the panel and the page's Usage card show "no limit" instead of "of 2,000". `engine/brief.py`, `engine/panel.py`, `control-room/page.template.html`. Reserves were set back to 2 a day through the Control Room inbox at Harish's request.

## 16 Nov 2026 — Weekend check and weekly fresh chats
Weekend: every Plan (14, 15, 16 Nov), Refresh (14, 15) and the Weekly run (15) started on time; the catch-up checks found nothing missed.
Found: the dispatcher's check pulled into a local branch, a git hook then complained at every tick and the chat argued back;
by Monday each tick re-read about 285,000 tokens. Fixed: the check reads main without a branch and ignores git warnings,
and `runs/renew.md` replaces the clock and dispatcher with fresh chats every Monday 03:17 IST (rules in `runs/renew/`).

## 15 Nov 2026 — Ready to go public: audit and the Guard
Harish asked to make the repository public (free runner minutes) with security designed in. Design: AGENT.md 21.

**Audit (every branch, full history):** no key anywhere; Drive folders shared only with Harish and the robot account; no job runs for a stranger. Found and fixed: the smoke test printed the Drive sign-in email into job logs (old logs must be deleted before the switch); an error message showed the first 4 characters of a secret; typed job inputs were pasted into commands; actions were not fixed to exact versions; finished reels were kept with public runs; preview branches were never deleted.

| Piece | Where | In one line |
| --- | --- | --- |
| Masking | `engine/mask.py`, on from `engine/__init__.py` | Keys, key-shaped strings and emails become `[hidden]` in everything printed or saved |
| Key check | `engine/guard.py` `scan` / `staged` / `preview`, `.github/workflows/guard.yml` | Every push and pull request (no keys, read-only), every Engine commit, every preview branch, every Brain file |
| Only Harish's commands | `engine/relay.py`, `guard.trusted_people` | An inbox file from another account is refused, binned, and posting goes on hold |
| Daily look-around | `guard.watch` inside `engine/health.py` | Keys in files, Drive sharing (an open link is closed), who started jobs, posts not made by the Engine, voice credits; old preview branches deleted; Drive `status/security.json` |
| Job files | all of `.github/workflows/` | Exact action versions, inputs never inside a command, least permissions, reel copies only while private |
| Free minutes | `engine/health.py` | The health job sees the repository is public and stops the runner-minute slow-down |
| Tests | `python -m tests.test_guard` | 70 checks with made-up keys and a pretend Drive, including the job-file rules |

**Left for Harish (GitHub settings, AGENT.md 21.6):** secret scanning + push protection, outside-contributor approval, delete old job logs, Issues off, a spending limit at OpenAI, then flip to public. **Not done:** his Gmail is still in 7 early commits (needs a rewrite of `main`, only if he asks).
## 15 Nov 2026, night — Reserves control, clearer series names
Harish saw a reserve (Watch This Next, "Sudani from Nigeria") listed as an 8th reel and could not control reserves. Added Reserves Off/1/2/3 to Setup → Reels per day (`reserves.per_day`, default 2; the brief asks for that many, Make skips any extra). Every row now shows the full series name and a one-line promise (new `promise:` in each series file). The page also fills the day plan from its built-in copy when the status file is older.

## 15 Nov 2026, evening — Reels per day, per series (the day plan)
Harish asked to set how many reels each series posts a day, pick their times from a list, and switch the extras off, from Setup. Built: Setup → Reels per day (Off/1–4 buttons per series, a time list per reel, Extras On/Off and "up to N" per extra, a live total, one Save, one Undo). Engine: `engine/dayplan.py`, relay action `day_plan`, the plan run, Make and Post follow it (AGENT.md 12.3). Times are only the 8 that already have timers, so no new runner minutes. Tests: `tests/test_control_room.py` 2b. **To watch:** the first plan run after a Save lists the new counts.

## 15 Nov 2026, later — Moving work from GitHub to Claude: checked, not done
Harish asked to move part of the work to Claude near the limit. Checked: Claude already does the thinking and the clock; making and posting need keys and a strong machine; only about 4 minutes a day could move (two briefs, two flex-slot checks), for more Claude usage and a new way to fail. Decision and reasons are in AGENT.md 15.3. Nothing in the Engine changed. The weekly renewal of the clock and dispatcher chats is a separate task already set for 16 Nov.

## 15 Nov 2026 — Runner minutes: the same day for about half the minutes
Harish: 5 reels a day plus news and reviews inside 2,000 minutes, with no saver, no loss of quality, and reels must still post when Claude has no usage left.

Measured first (GitHub run history): a live day cost about 115 minutes. Posting was the biggest part: 20 Post runs for 8 reels (the clock and GitHub's late timer both run one per slot), most of them billed 2 to 4 minutes for doing nothing. Building used about three quarters of the month so far.

| Piece | Where | In one line |
| --- | --- | --- |
| Cheap empty Post runs | `engine/post.py` `watch_due`, `main` | No second news read within 50 minutes, no Drive writes when nothing changed |
| Late timer waits only when needed | `engine/post.py` `clock_alive`, `wait_for_slot`; Drive `status/clock.json` | Clock on time → the late run leaves a close slot to it; clock missing → waits and posts on time as before |
| Upload when made | `engine/post.py` `prepare`, `prep_usable`, `publish`; `engine/make.py` | Unpublished upload at Make; the slot's run publishes; any doubt → uploads then, as before |
| Quicker status step | `engine/panel.py` `Once` | Each Drive file read once, one listing per folder |
| Make is one job | `.github/workflows/make.yml`, `engine/make.py` `still_waiting` | The check is the first step, not a second billed job; a reel skipped to save minutes no longer starts the heavy tools on every run |
| Nightly not doubled | `.github/workflows/daily.yml`, `engine/status.py` `recent` | The late copy stops when the clock already ran it |
| Golden test once | `.github/workflows/make-reels.yml`, `engine/tools/pick_plans.py` | Branch only, and only the looks a push touched |
| Honest counter | `engine/health.py` | A day that cannot be counted is tried again, never saved as 0; month recounted |
| Tests | `tests/test_minutes.py` | 37 checks, no keys |

**Not changed:** encoder, frame rate, voice, music, slot times, the 3-hours-late rule, both timers.
**To watch:** the first live day's minutes on the Usage tab (expected about 60); the first "using the upload made ahead of the slot" line in a Post run.

## 14 Nov 2026, later — Control Room v2, ElevenLabs voice, unique designs, calendar, scouts
Harish asked for: a far better Control Room (series as a framework, easy small changes, add/test/train/retire a series, more switches, usage), ElevenLabs actually used, a stronger Watch This Next, unique breakdown designs, calendar awareness, the missed "Ohm" trailer fixed, and a simple outer loop with insights.

| Piece | Where | In one line |
| --- | --- | --- |
| ElevenLabs is the main voice | `engine/voice.py`, `engine/render/audio.py`, `config/engine.yaml` `voice` | ElevenLabs with word timings, Microsoft as the backup for the whole reel; one take per line, kept in Drive `work/voice-cache` and reused; credits read before each reel. Checked on GitHub: the key works (smoke test). |
| Series framework | `config/framework.yaml` | Every series is 7 blocks; the page's editor, the add-a-series questions and the relay's checks all come from this one file |
| Relay actions | `engine/relay.py`, `engine/control.py` | `series` (any framework field), `series_add` (a draft: watched, never posted), `series_remove`, `test`, `sample`, dotted `set` for switches; undo leaves nothing behind |
| Control Room page | `control-room/page.template.html`, `build.py` | Tabs Today · Next · Series · Insights · Usage · Setup · Guide; a series opens as its 7 blocks with Edit; sections reorder with ↑ ↓ ＋ ✕ |
| Test reels | `engine/make.py` `tests`, `engine/edits.py` | "Make a test reel" renders the series' reference plan into Drive `rehearsal/tests` and starts Make at once |
| New series become files | `engine/brief.py` `series_files`, `daily.yml` | A series added on the page is written to `niches/<niche>/series/<id>/series.yaml` by the next brief job and planned at its times |
| Usage | `engine/health.py`, `engine/panel.py` `usage` | Runner minutes with month-end forecast and stages (save → tight → last), voice credits, Claude's quiet times |
| Insights | `engine/insights.py` | No-AI findings and a "do next" list from the nightly numbers; in the page and in the weekly brief |
| News watch | `engine/watch.py`, `sources.yaml` `scouts` | Fast pages (@chennaiist) read through Instagram's API; a trailer is one story across sources and wakes the Breaking run with 2 trusted sources or a scout naming the official account; source study in `status/scouts.json` |
| Calendar | `engine/almanac.py`, `knowledge/calendar.yaml` | Day, mood, season, festivals, slot-hour words and title angles at the top of every brief |
| Watch This Next | `templates/poster-wall/template.js`, its series card `pace` | Centre-weighted hook frame with a moving poster wall and a timely kicker; a plot beat after each film card; faster pace enforced by the plan check from 15 Nov |
| Unique breakdowns | `templates/stage/template.js`, series cards `unique_design` | 7 design kits and 4 new graphics (timeline, meter, versus, web); the plan check refuses a repeated kit or build from 15 Nov |
| Fixed in passing | `.github/workflows/render.yml` | The render workflow could not make the approved looks (the drawing tools were not installed there) |
| Tests | `tests/test_control_room.py`, `test_voice.py`, `test_watch.py` | 41 + 10 + 8 checks, no keys needed |

**Checked on GitHub (14 Nov, branch run, nothing posted):** the Vikram Vedha breakdown and Watch This Next reference reels were made with the new code and passed every inspection (54 s and 33 s), into Drive `rehearsal/workshop-14nov`. ElevenLabs spoke the whole breakdown in one take: 325 credits for about 814 Tamil characters (about 0.42 credits a character), so a 1-minute breakdown costs about 325 credits. The news watch read @chennaiist through Instagram (12 posts). Health: every check green; 502 of 2,000 runner minutes used, heading for about 1,721 by month end.

**Changed after review:** a series added on the page starts as a **draft** (one reel every other day into Drive `rehearsal/drafts`, never posted), because "trial" already means posting to non-followers. Watch This Next films are 7.4 s at most including the plot beat (Harish's reading-pace rule of 13 Nov, a little faster per 14 Nov). The plan check and the voice read a series with the Control Room's changes (through the mirrored `data/control/overrides.yaml`).

**Not done / to watch:** a real ElevenLabs reel should be listened to once (speed 1.1, voice Ashwin; both are switches). The first plans under the new rules are written on 15 Nov: watch that morning's Plan run. The page must be published again from `control-room/page.html` to the same link. Sample reels and "train" still need the weekly run or a chat: studying a reel cannot be done without AI.

## 14 Nov 2026 — Cheaper session starts, missed runs catch up
Harish: every session burned half the usage limit just reading context, and a missed run never happened later.
| Piece | Where | In one line |
| --- | --- | --- |
| No whole AGENT.md | `CLAUDE.md`, run cards, `.claude/hooks/no_whole_big_reads.py` | Sessions read the map and one section; a hook refuses whole reads of files over 40 KB (AGENT.md is about 30,000 tokens) |
| Catch-up check | `tools/run_due.py`, `config/agent.yaml` `catch_up` | No-AI check of main: each run is done, not yet, due or too late; a late Plan plans only the slots with time left |
| Missed reels move, not cancel | `runs/plan.md` step 4, `tools/run_due.py` | A late Plan run gives missed reels the open times (flex slots too); leftovers go to the bank unless stale news |
| Dispatcher v2 | `runs/README.md` | Repository attached; `RUN catchup` five times a day starts only the runs that are due |
| Measured | — | A new session with no repository loaded about 60,000 tokens of plugin and connector lists before its first step; unused ones should be switched off (GUIDE 10) |

## 13 Nov 2026, night — Managing the agent (Control Room round)
Harish asked for: buttons before chat, far fewer tokens, easy refinement loops, a guidebook, and a safety audit.

**Built (AGENT.md first: 4.2, 4.3, 8.5, 8.6, 12.1, 12.5, 13.3, 15, 16, Blocks B and D)**
| Piece | Where | In one line |
| --- | --- | --- |
| Relay | `engine/relay.py`, Drive `control/inbox/` | The Control Room creates one small file per action; every job takes them in, applies, logs, bins. Undo for switch, settings, series, rules. |
| Panel | `engine/panel.py`, Drive `status/panel.md` + `panel.txt` | One status file after every job: reels, next runs, tomorrow, numbers, money, alerts, last actions. |
| Word changes | `engine/edits.py` | Change a hook or caption before posting; new version of a posted reel that waits for "post now". |
| Standing rules, ideas | `engine/brief.py` | Printed at the top of every brief. |
| Hold posts = approve first | `engine/post.py` | "Post now" releases one reel while posts are on Hold (never on Sleep). |
| Control Room page | `control-room/page.html` | Cards and buttons; reads the panel and writes the inbox through the Google Drive connector. No Claude tokens. |
| Clean chat per run | `runs/*.md`, dispatcher chat | Scheduled tasks send `RUN <name>`; a dispatcher on the cheapest model starts a new session that reads its run card. |
| Guidebook, skills | `GUIDE.md`, `.claude/skills/{apply-feedback,series-change,workshop}` | Every control, loop and ready prompt. |

**Found in the audit**
| Finding | Status |
| --- | --- |
| No scheduled GitHub job had ever fired (0 runs with event "schedule"); everything so far ran by hand. The 18:00, 20:00 and 21:30 slots of 13 Nov did not post. | Clock files re-saved on main by this merge; checked again after the 23:40 nightly. See the next entry. |
| Two "PIPELINE TEST" reels were still marked ready for 18:00 and 20:00 on the live page | Skipped through the new inbox (also the first real test of the relay) |
| Thinking runs woke one long chat: about 200,000 tokens re-read per step (Plan run 5.5 million tokens, about $2.7 at list price, for 3 reels) | Clean chat per run; self-test passed end to end |
| The Control Room had never managed to write a setting (the Drive connector can create files but not rewrite them) | Inbox design: create only |
| Dashboard sheet settings sat under `runner:` in `config/engine.yaml`, so the nightly dashboard job failed | Fixed |
| Image cap ignored a change from the Control Room; a reel Harish skipped was made again at the next Make run | Fixed |
| Dead branch triggers in five workflows | Removed |
| Approval levels "check_in" and "hands_on" and away mode are shown but the Engine does not act on them | Not built; "Hold posts" + "Post now" is the working approve-first mode |
| The Breaking run still wakes the long-lived chat (its API link is tied to that task) | Left as is: rare. To move it, make a new API trigger and update the two GitHub secrets. |

**The clock, checked at 02:30 on 14 Nov:** GitHub's timer does fire, but every tick arrives about 7 hours late (09:48 UTC came at 17:23, 10:42 at 18:00, 11:52 at 18:48, 14:18 at 20:53). The earlier "never fired" was this delay, seen 9 hours after the files reached main. Fix: Claude scheduled tasks send `TICK <job>` to a small clock chat that starts the GitHub job on time (AGENT.md 4.3, `runs/README.md`). GitHub's timer stays as a late backstop. A free outside pinger can replace the Claude clock (`GUIDE.md` 12).

**Tests:** `python -m tests.test_control_room` (no keys). On the real Drive: `daily` → `panel` and `control` from the branch; `RUN selftest` through the dispatcher reached main.

**Scheduled tasks now:** Plan, Refresh, Weekly, Monthly and Self-test send `RUN <name>` to "iNiKKi Brain · dispatcher". The four long-chat tasks are switched off (kept, named OLD). One one-time safety net for the first clean Plan run: 14 Nov 06:20.


## 13 Nov 2026: the approved looks, and the two builds joined into one
Harish reviewed reels in five rounds (rules/changes.md #4 to #8) and approved five looks: Stage (breakdowns), Bulletin
(updates), Poster Wall (Watch This Next), Verdict (review) and Flash (breaking). Their plans are the reference set in
`plans/reference/` (the Brain cannot change that folder); the reels are in Drive `reference-reels/2026-11-13/`.

That work was built on a second branch (claude/clever-clarke-b0wco6). This branch now holds both builds:

| Part | Now |
| --- | --- |
| Rulebook | One AGENT.md. Harish's approved rules win; the Engine's sections came across (pictures 5.11, Watch This Next 5.12, trailer breakdowns 5.13, older looks 5.14) |
| Reel maker | `engine/render/` (Node + Chromium) draws the approved looks; `engine/render.py` hands those plans to it and still draws the older looks (Diorama for Guess the Movie, Cinematic for Artwork) |
| Drive | One module, `engine/drive.py`, with a command line for the jobs (`python -m engine.drive check / sync-music / upload-out`) |
| Daily Make | Workflow "make" (now also on this branch): plan check, render, Drive `rehearsal/<date>/<reel>/`, ledger, status |
| By hand / golden test | Workflow "Make reels": chosen plans, or after a change to the looks the reference set into Drive `rehearsal/golden-check/` |
| Plans | The approved plan form (templates/README.md): `id`, `package` (caption, cover, slot). Make, Post and the golden test read both forms |
| Retired | The Card look and the Kaithi model (16-19 screens): plans moved to `archive/plans-v1/` |

Then, the same day:
- Plan check for the approved form (`engine/plancheck.py` check_look); skills plan-reel, score-reel (8 checks) and
  weekly-learn rewritten; role cards synced to AGENT.md.
- Tests in the cloud, all passed: golden (same picture twice, 5 looks, re-made into Drive `rehearsal/golden-check/`),
  the daily Make job on two copies of reference plans (both "ready" in Drive `rehearsal/2026-11-13/`, then the test
  plans were removed; in rehearsal they are only marked "rehearsed"), Instagram read, health.
- **Instagram:** the "API access blocked" spell has cleared on Meta's side. Health: "posting permission OK".
  The trailer job now runs once a day (04:52, as AGENT.md 5.11 says): both blocks came on heavy-reading days.
- **On main** (Harish's go-ahead): the schedules run from there. Phase: rehearsal.
- Learning loop: the week table now checks whether each recent change helped (14 days before and after, each
  series' own number) and marks REVERT at -20%; Harish's rules are only shown, never undone; the small numbers
  rule needs 10 reels and 14 days. The brief and the week table now see every change (#1-#9).
- Sync takes the recommended-films log; the brief gives picture instructions for the approved looks.
- The 5 thinking runs: made as scheduled tasks in the `inikki-reels` cloud environment (which has the repository).

Open: the Bulletin look cannot carry a voice yet (voiced updates are held by the plan check: music-only for now);
Guess the Movie and Artwork keep their earlier looks until rebuilt; a still from any trailer second (not only the
4 official YouTube frames) would give breakdowns more pictures.

## 12 Nov 2026 (evening): the trailer library, new series, sample reels
Harish ran the laptop helper: 23 of 38 trailers into Drive `clip-library/` (grids made by the adopt-only run).
His feedback and what was done:

| He said | Done |
| --- | --- |
| 15 films did not download (Vada Chennai, Asuran, Nayakan, Thalapathi...) | Helper: spelling- and spacing-tolerant titles (VADACHENNAI, Kaakka, Nayagan), sequels refused (Jailer 2 for Jailer), more official channels, three searches, a report file that goes to Drive with the trailers |
| Do the top-up about every 2 weeks; new trailers can come a day later | Drive `requests/trailers_to_get.md`: one ready command for new trailers and one for the library top-up; the digest's "Needs you" line points to it; the Plan run adds official links |
| Find updates before they drop | The news watch notes announced trailer dates; the brief shows trailers expected and new ones in the library |
| Trailer breakdowns of new trailers | New series `trailer-breakdown` (AGENT.md 5.12), flex slot |
| Breakdowns of English films too | 20 English films in the film bank and the helper |
| Replace Viral Story with Movie Recommendations (actors, Hollywood directors, musicians, Letterboxd) | New series `movie-recommendations` (AGENT.md 5.11), every "X recommends Y" sourced; viral-story paused |

Grid maker: dark or fast trailers read again more finely, long stretches split into 3.5-second moments, logo cards
dropped (Vikram 13 -> 25 moments, Maharaja 7 -> 26, Kaithi 15 -> 24); `regrid` remade all 23.
Bug found in review: a redone plan with the same reel id got this morning's stock photos back (pictures were reused
by reel id and number only); saved pictures now carry a fingerprint of the picture asked for.

Sample reels (Drive `rehearsal/samples-2026-11-12/`): Leo and Vikram Vedha breakdowns, Jailer 2 and Scene updates on
official stills (Scene with the makers' own figures), the first recommendation reel (4 films Rajinikanth praised,
each sourced). First render reviewed frame by frame; Leo had moments landing on title cards, fixed from the finer grid.

Lessons from four review rounds (all built into the Engine, so planning runs get them for free):
- Trailers dissolve between shots and carry star and director credits, so one frame per shot misleads. New: a
  **timeline sheet** per trailer (a frame every 1.5 s) for planning, and a **frames check** in the trailer job
  (frames at +0..+3 s of each planned start) for reviews.
- A line often lasts longer than its moment. New: `max_len` on a clip: the moment plays in gentle slow motion (at most
  1.6x) and holds its last frame, never running into the next shot or a credit card.
- The voice service failed once (edge-tts "No audio was received"); the reel came out silent as designed (fail soft)
  and was simply made again.

## 12 Nov 2026 (afternoon): Harish's review of rehearsal day 1, and the fixes
Harish: only the Kaithi reel was up to standard. Breakdowns were 27 s with vague topics, pictures did not match the words,
story pictures were weak, trailers must come automatically. Fixes (AGENT.md 5.9 and 5.10 first):

| Fix | Where |
| --- | --- |
| Breakdowns follow the Kaithi model: 45 s, 16-19 screens, 3 named points proven by real scenes; the plan check refuses anything else | AGENT.md 5.10, `engine/plancheck.py`, series cards |
| Breakdowns and updates use only the film's own trailer clips (no stock photos, no AI); no trailer, no reel | AGENT.md 5.9, plan check, `engine/make.py` |
| Trailers by code from the official studio, label, star and streaming accounts on Instagram (official API), each with a numbered shot grid; planning runs pick the exact second per line | `engine/trailers.py`, `.github/workflows/trailers.yml` (04:52, 12:52, 20:52 IST) |
| News drops go on a wanted list; Make fetches a plan's missing trailer first; trailers dropped into clip-library by hand get grids automatically | `engine/watch.py`, `engine/make.py`, `trailers.adopt` |
| Story pictures: full image model, real-film look, exact-shot prompts with one character description | `brands/inikki-reels/image_styles.yaml` (cinematic_real), viral-story card |
| No YouTube workarounds from the cloud; older films come from the laptop helper (`--film-bank`, one command) | `engine/clips.py`, `tools/clip_helper.py` |

Lesson: Instagram allows this app about 200 calls an hour. The first trailer test read 30 accounts x 8 films and hit
"(#4) Application request limit reached" (it also blocks posting while it lasts). Now: at most 40 calls a run, 2 pages
of 25 posts per account, a 6-hour shared copy, and the search stops when Meta's own usage header says 50%.
The earlier "API access blocked" (morning) cleared by itself: Meta's side.

Later the same afternoon (15:14 IST): Instagram answered again, but Meta's meter read 51% after only 19 calls, so the
search stopped as designed. Changes after that run:
- A film's own accounts come first and are read further back (`Film@account`, or a plan's `trailer_from`), 50 posts a call.
- The search stops at the first real trailer; wrong account names are remembered for 3 days; one refusal stops the run.
- One-word titles (Scene, Leo) match only as a hashtag, in capitals, or right before "trailer".
- Hand-added trailers get grids even when Instagram says no; every run puts its report and new grids on the `peek` branch.
- Make asks for a plan's trailer before the moments are picked; the brief lists reels whose trailer has arrived.

What the runs at 16:19 and 17:23 IST showed (Meta's own meter readings are now in each report):
- The meter that fills is **processing time** (`total_time`), not the call count: each account page takes Meta 3-8 seconds,
  so about 20 calls use half the hourly allowance. Pages are now read as captions only; the video link is asked for the
  matching post alone, at most twice per account per run.
- Sun Pictures has 24 Jailer 2 videos in its last 300 posts (trailer posts on 6 and 11 Oct), but Meta sent no video link
  for the ones asked. The next report says why (moved post, or Meta leaving the link out, which it does for posts it
  treats as holding copyrighted music).
- Wrong account names found: rkfi_official, madrastalkies_, 7screenstudio (skipped for 3 days, to be corrected).
- Fact check before writing: "Inji Vellam on 29 January" is not confirmed (only "January 2027"); "extra 30 minutes" for
  Jailer 2 is not confirmed; both left out. Leo: "Sathya doubts him" is not confirmed; that point became "the denial".

19:30 IST, the answer: Meta sent no video for the Jailer 2 trailer posts (7 of 32 posts around them had links), but it
does send each post's cover picture. Meta's documentation: the video is left out for licensed music or when the owner
turned downloads off. Vijay's account has no Leo trailer post; Lyca has no Inji Vellam post; Sivakarthikeyan's account
cannot be read by the app.

**Harish decided (19:45 IST): official stills for news, real clips for breakdowns.** Built:
- `trailers.stills()`: the covers of the film's video posts and its picture posts, from its own accounts, up to 30, saved
  to Drive `clip-library/stills/<film>/` with a numbered grid; the trailer job falls back to stills when Meta gives no
  video, and has a stills-only option. Updates pick `{type: image, still: {film, n}, ai: false}`; the plan check accepts
  clips or official stills for updates, clips only for breakdowns (series card `visuals: official`).
- The laptop helper (`tools/clip_helper.py`, also in Drive) works on its own: film list inside (film bank + 6 well-known
  films), ffmpeg bundled, only official channels and exact titles (not Jailer 2 for Jailer, not Vikram Vedha for Vikram),
  skips what it already has. Steps for Harish: Drive doc "iNiKKi — fill the trailer library".
- A trailer folder dragged into Drive whole is used too; the library index picks the exact trailer file.
- The news watch reads film titles cleanly from headlines and searches the accounts a headline names first.

Redone so far: the story (Sivakarthikeyan) in Drive `rehearsal/redo-2026-11-12/`, inspection passed, pictures checked by eye.
Waiting: the trailer runs (hourly while needed), then the 3 updates from fetched trailers; the breakdowns need
their films' trailers (history search over a few days, or the laptop helper once).

## 12 Nov 2026 — Phase 3: the daily jobs (rehearsal) and Phase 4 hand-over
Harish approved the reels and the sound. Design first: AGENT.md **4.3** (Sync job), **4.5** (rehearsal, then live), **10.2** (respect mode), **12.1** (hold), Block D (how thinking runs hand over their work), Block E (`phase`, `respect`).

| Job | Code | Workflow | When (IST) |
| --- | --- | --- | --- |
| Make | `engine/make.py` | `make.yml` | when plans arrive (Sync starts it), plus 06:42 and 17:22 as a safety net; a 1-minute check first |
| Post | `engine/post.py` | `post.yml` | 8 runs, about 12 minutes before each slot; waits for the slot; also runs the news watch and 2-hour stats |
| News watch | `engine/watch.py` | inside Post | no AI; trusted feeds in `niches/tamil-cinema/knowledge/sources.yaml` (proposed, Harish to confirm) |
| Stats | `engine/measure.py` | `daily.yml` 23:40 | rates per reach, health colours against the series median, `data/metrics/` |
| Brief | `engine/brief.py` | `daily.yml` 05:12, 16:12, Sun 22:12, 1st 22:42 | `data/brief.md`, Control Room copy in `data/control/`, `data/week_table.md` |
| Clean-up | `engine/clean.py` | `daily.yml` 23:40 | retention rules from `config/engine.yaml`; to Drive's bin; old plans packed into `plans/archive/` |
| Health | `engine/health.py` | `daily.yml` 04:01 | keys, posting permission, image budget, runner minutes (counted from GitHub), storage, voice |
| Dashboard | `engine/dashboard.py` | `daily.yml` 23:40 | rewrites the 7 tabs of the sheet |
| Sync | `engine/sync.py` | `brain-sync.yml` | when a thinking run pushes a `claude/brain-*` branch: only allowed text files reach main, the rest is refused and reported |

How a day runs: Brief (05:12) → Plan run (05:37) pushes plans → Sync → Make → Post at each slot (rehearsal: marks "rehearsed") → Refresh (16:37) → nightly stats, dashboard, clean-up.
Day status in Drive `status/days/<date>.json` and `status/today.json`; jobs save only the reels they touched, so Make and Post can run at once.
Every workflow ends with `python -m engine.status <job> <result>` (CLAUDE.md rule 6). Cost guards: runner minutes counted daily; above 85% reserves and bank reels wait.

Tested: offline (fake Drive) for slot choice, reserves, bank, respect mode, 24-hour news expiry, two-job saving; the Sync guard in a throwaway repository (took a plan and a note, refused a code change and a volume change); on GitHub: Post, Make check, Brief and the news watch (4 of 5 feeds answer).
Scheduled tasks made from a build session get no repository (tested twice), so the 5 thinking runs are created by Harish on the Routines page (Block D).

Rehearsal day 1 (12 Nov, made by hand as the Brain): 6 plans + 2 reserves. Reserves (the two approved golden reels) came out ready.
The 3 news reels and 2 breakdowns were first held by inspection: no real pictures (clip-library is empty; free-photo keys not added yet;
the public-domain search was too strict). After a wider search and the neighbour-picture fallback, a retry made 4 of the 5:
7 of 8 reels ready; the Scene box-office update stays held (no free photo at all). They also ran short (16-27 s against 30-50 s): the plan check now warns.
Health check on GitHub: Drive OK, voice OK, image budget ₹14 of ₹500, OpenAI key OK (limited to pictures), news feeds 4 of 4.
**Instagram: Meta answers "API access blocked" for the app itself** (the Facebook door and the app's own token check). Not a token problem.
Harish opens developers.facebook.com > My Apps > the app and follows the banner; the same token then works. Posting waits for this.
Waiting on Harish: Meta app block (above), merge to main (schedules only run there), the 5 routines, optional keys `PEXELS_API_KEY` and `PIXABAY_API_KEY`, `BRAIN_FIRE_URL` and `BRAIN_FIRE_TOKEN` from the Breaking routine, trailers in `clip-library/`, confirm the trusted news list, then "go live" after the rehearsal days.

## 11 Nov 2026 (later) — Phase 2, round two: Harish's feedback on the golden reels
Harish watched the first three. Voice and music: fine. Asked for: Guess the Movie in real 3D, the story to name the person at the end,
a premium and brighter look with a visual hook and transitions, and pictures from existing sources before AI.

Design first (AGENT.md): **5.8** the look (visual hook, no logo intro, transitions, brighter, 3D Guess, name reveal) and **5.9** where pictures come from.
Brand kit gained Marquee Indigo and Screen Violet (rules/changes.md #1 to #3, each with an undo).

| Built | Where | Note |
| --- | --- | --- |
| Visual hooks | `templates/common/hooks.js` | thunder, flare, impact, spotlight, clap; each with its sound; default per series card (`hook:`) |
| 3D scenes | `templates/common/relief.js` | picture + depth map as a real surface (WebGL2, software on the runner); camera push / track / orbit / crane / pull; focus, light, fog, rain, dust; lightning lights the scene. Falls back to layered scenes |
| Transitions | all templates | Card flash cut, Cinematic flash and settle, Guess whip to the next clue |
| Name reveal | Cinematic `reveal` motion | "None other than …"; the plan check refuses a Viral Story without it |
| Picture ladder | `engine/sources.py` | library index → trailer frame → Pexels / Pixabay / public domain → AI. Plan image fields `find`, `trailer`, `ai: false` |
| Scratch branches | `peek` (build-time looks into Drive), `review` (render review sheets) | delete both after the build |

Local template work with real pictures: `INIKKI_LOCAL_IMAGES=<folder> python -m engine.render <plan> --local` (pictures named `<reel_id>_NN.jpg`, optional `_depth.png` beside them).
Second render of the golden reels goes to Drive `rehearsal/phase2-golden-v2/`.

**Music index** (Harish: "if you can categorise them and use them intelligently, great"): `engine/music_index.py` listens to every track once
(tempo, energy, brightness, drums, build) and scores it for each mood; written to `index.json` in the Drive music folder.
Reels pick by mood from it, never the same track twice in a series within 7 days. Job: `.github/workflows/music.yml` (weekly, and on demand); it also tags and files anything dropped into `music/inbox`.

**Voice hiccup (12 Nov, render run 7):** Microsoft's voice service failed for the Kaithi reel, so it fell back to the silent version, as designed.
The voice test passed again an hour later. Retries now start clean (a half-written clip is never reused) and wait 10 s, then 30 s.

Still open: real word timing for subtitles; AI video for moving characters (a cost decision for Harish).

## 11 Nov 2026 — Phase 2: templates, motion graphics, golden reels
Work continues on branch `claude/gallant-dijkstra-6madni` (the earlier branch was fast-forwarded into it).

**Phase 1 is closed.** Smoke run: 8 of 9 pass, 1 on the planned fallback (YouTube is blocked from GitHub's computers; clips come from Drive `clip-library/`).
Open items A and B are done: the Drive sign-in works (files are created as Harish), and the Instagram token now reads reel stats
(views, reach, likes, comments, shares, saves, reposts, watch time). Item C (clips) has its helper: `tools/clip_helper.py`.

**Design change from Harish (in AGENT.md 5.7, then built):**
1. Every screen's motion graphic must show what the voice is saying. Decoration is not allowed.
2. Every spoken line is on screen twice: Tanglish (English letters) and Tamil script. Words light up as they are spoken.
The library and when to use each graphic: `rules/motion.md`. The plan check refuses plans that break either rule.

**Built**
| Piece | Where | Note |
| --- | --- | --- |
| Card template | `templates/card/` | 15 motion graphics (`motion.js`), two-line subtitles with word highlight, single / stacked / split pictures |
| Cinematic template | `templates/cinematic/` | story beats in type: slam, count, stamp, underline, question; pictures move with depth |
| Diorama template | `templates/diorama/` | Guess the Movie: title, 3 clues, countdown ring, reveal; depth scenes with fog, dust, light |
| Depth scenes | `templates/common/scene.js`, `engine/depth.py` | free depth model on the runner splits a picture into far / middle / near |
| Renderer | `engine/render.py` | plan → pictures, voice, timings → frames by headless Chromium → ffmpeg. Voice length sets screen length |
| Sound | `engine/audio.py` | music bed, voice on top, music drops under the voice, small sounds land with each move, levelled to -14 LUFS |
| Inspection | `engine/qc.py` | size, format, blank frames, loudness, voice in step, text fit, safe zones, stand-in pictures |
| Plan check | `engine/plancheck.py` | the rules as code; `--selftest` keeps template, plan form and rulebook in agreement |
| Same plan, same picture | `engine/golden.py` | draws each golden plan twice and compares exactly |
| Plan forms | `templates/<name>/plan_form.json` | what the Brain fills in |
| Golden plans | `plans/reference/` | Kaithi breakdown, Second Tier story, Kaithi Guess the Movie |
| Workflows | `.github/workflows/render.yml`, `peek.yml` | render: plans → Drive `rehearsal/`; peek: build-time look into Drive (delete after the build, with the `peek` branch) |

**How to re-render the golden reels:** Actions → render → Run workflow (defaults are the three golden plans, into Drive `rehearsal/phase2-golden/`).
A push that touches `templates/` or the renderer runs a free stand-in test first (no AI images, nothing spent).

**Golden reels: made on GitHub Actions, all three passed inspection (11 Nov, render run 4)**
| Reel | Template | Length | Voice | New AI images | Size | Loudness |
| --- | --- | --- | --- | --- | --- | --- |
| golden-kaithi-breakdown | Card | 45.3 s | 18 lines (Microsoft, from the cloud) | 0 | 10.6 MB | -14.0 LUFS |
| golden-second-tier | Cinematic | 42.1 s | none | 6 (first run; reused after) | 27.9 MB | -14.1 LUFS |
| golden-kaithi-guess | Diorama | 30.0 s | none | 3 (first run; reused after) | 7.6 MB | -14.4 LUFS |

They are in Drive `rehearsal/phase2-golden/`, with a plain report ("READ ME FIRST"). Image spend this month: about ₹11 of ₹500.
A full run of the three takes about 10 minutes on the runner. The depth model downloaded and ran (no fallback notes).

**Waiting on Harish:** watch and listen to the three reels ("same quality or better", or what to change); put trailers into Drive `clip-library/`.
The build session cannot hear: loudness and timing were measured, not listened to.

**Known limits, written down so nobody is surprised**
- Word highlight timing is estimated from word length, not measured from the voice. It is close; exact timing needs the voice service's word marks (later).
- Music is matched by words in the file name until the music index exists (Phase 3). The golden plans pin their tracks.
- The Kaithi golden reel cuts its film moments from Harish's own reference reel, because `clip-library/` is empty. Real reels need trailers there.
- Not built yet (Phase 3): posting, measuring, brief, watcher, clean-up, health, dashboard job, duplicate check against posted reels.

## 11 Nov 2026 — Phase 1 done (smoke tests), Phase 2 next
Smoke workflow: `.github/workflows/smoke.yml` (manual run, nothing is posted). Last run: 6 of 9 pass.

| Check | Result | Note |
| --- | --- | --- |
| Keys in GitHub | OK | all 7 present; the Engine trims stray spaces and line breaks |
| Drive read | OK | robot account `inikki-bot@…` reads the folder; music folder is named "background music (1)" (581 tracks) and is found by alias |
| Drive write | partly | can update existing status files; cannot create new files (service accounts have no storage). Fix: `tools/drive_signin.py` → secret `GDRIVE_OAUTH_REFRESH_TOKEN` (waiting on Harish) |
| Dashboard sheet | OK | created by Harish's account in the root; 7 tabs; the Engine writes to it |
| Voice from the cloud | OK | edge-tts works on the GitHub runner, so no laptop voice sessions are needed |
| One OpenAI image | OK | gpt-image-1-mini, low quality, ₹0.31; budget counter works |
| Trailer clip from YouTube | blocked | runner is bot-blocked; design fallback = Drive clip-library/, fed from Harish's laptop (helper to build in Phase 2) or by hand |
| Instagram read | OK, stats pending | token is a Facebook-side system-user token (never expires); Engine supports both routes. Stats need the permission `instagram_manage_insights` (waiting on Harish) |

Drive seeds made by hand (owned by Harish): `rehearsal/`, `iNiKKi Dashboard`, `status/{smoke,budget,alerts}.json`, `control/switch.json`.
Folders `control, status, work, finished, clip-library, image-library, inspiration, manual-post, requests` were created by the robot account on the first run.

Open items for Harish: Drive sign-in (A), token permission (B), clips decision (C). Details in Drive `rehearsal/Phase 1 report`.

## 10 Nov 2026 — Step 0 done
Files from AGENT.md 14.2 unpacked with Blocks C, E, F, G. Existing starter content reused as is.
