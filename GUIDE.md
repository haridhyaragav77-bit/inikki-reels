# iNiKKi Reels · Your guidebook

How to run the agent without reading code. Every control, every loop, and the exact words to use.
Last updated 14 Nov 2026. The full design is `AGENT.md`; this guide is the short version you actually use.

## 1. The whole thing in one minute

| Part | What it is | What it does |
| --- | --- | --- |
| **Brain** | Claude, on a clock | Thinks. Picks topics, writes each reel's plan, learns from the numbers. Writes only small text files. |
| **Engine** | GitHub, on a clock | Does. Makes the reels, posts them, pulls the numbers, cleans up. Holds the keys. |
| **Drive** | Your folder "iNiKKi Reels" | The meeting point. Finished reels, your settings, the status file. |
| **You** | The Control Room | Look, preview, steer. Nothing needs you for a normal day. |

## 2. Your three places

| Place | Use it for | Token cost |
| --- | --- | --- |
| **Control Room page** (in your Claude account's artifacts; the link is in your Control Room Project) | Looking, previewing, pressing buttons: status, countdown, hold, skip, change words, rate, pause a series, settings | **None** |
| **Control Room chat** (your Claude Project) | Anything that needs words: writing a new hook together, a question, a decision | Small |
| **Workshop** (a Claude Code session on `inikki-reels`) | Changing the machine itself: a new series, a new look, the schedule, a new feature | Larger, and rare |

**Rule of thumb:** buttons first. Chat when you need words. Workshop when you want the machine changed.

**How your changes travel:** the page or the chat drops one small note into Drive (`control/inbox`). The Engine picks up the notes at the start of its next job, applies them, and writes back what happened. You see the result under "Your last actions". The page shows when the next job is. By day the wait is at most about 2.5 hours; Hold and Sleep always count before the next post. To apply at once, see "Apply now" in section 14.

## 3. A normal day (India time)

| Time | Who | What happens |
| --- | --- | --- |
| 04:01 | Engine | Health check: keys, credit, storage, voice |
| 04:52 | Engine | Fetches new trailers |
| 05:12 | Engine | Writes the 1-page brief for the Brain (yesterday's numbers, your rules, your ideas) |
| **05:37** | **Brain** | **Plan run:** plans the day's 6 reels and 2 reserves |
| about 05:50 | Engine | Checks the plans and makes the reels (06:42 is the safety net) |
| 08:30, 12:30, 15:30, 18:00, 20:00, 21:30 | Engine | Posts the reel for that slot (the job starts 12 minutes early). 11:00 and 17:00 are flex slots for trailers, reviews and breaking news. |
| 2 hours after each post | Engine | First numbers |
| 16:12 → **16:37** | Engine → **Brain** | Brief, then the **Refresh run:** news check, evening refresh, one breakdown for the bank, your feedback applied, the daily digest |
| 17:22 | Engine | Makes anything new from the Refresh run |
| 23:05 | Engine | Cloud fetch: trailers, shorts and songs from YouTube, signed in with your cookies |
| 23:40 | Engine | Nightly: all numbers, the dashboard sheet, clean-up |

**What keeps time:** GitHub's own timer runs this project's jobs hours late, so a free GitHub "metronome" job waits for each post, brief and nightly time and starts that job at its minute. It uses no Claude at all (until 23 Nov a Claude chat did this, and it was the biggest daily cost).

**If a run is missed** (your Claude usage ran out, or a session did not start): every hour from 07:37 to 22:37 the dispatcher runs a quick check that uses no AI. A missed run starts then, and so does a Breaking run when the news watch found strong news (since 30 Nov). A late Plan run does not cancel reels: it moves them to the post times still open, flex slots included. What still does not fit is kept in the bank for a later day, except news that would be stale by then. If the run already happened, the check costs almost nothing. Weekly catches up until Tuesday, Monthly until the 3rd.

**Your moments, if you want them:**
- **Morning, after about 07:00:** today's reels are made. Preview them on the page. Change words, hold or skip before the first slot.
- **Evening, after 17:00:** read the digest (6 lines) on the page.
- **Any time:** the master switch.

## 4. The week and the month (the outer loop)

| When | Run | What it does | What you do |
| --- | --- | --- | --- |
| **Sunday 22:37** | Weekly | Compares each series with its own 14-day middle value. Undoes any change that cost 20% or more. Makes at most 3 rule changes per series, one test each. Every second week it pitches up to 3 new series. Writes the weekly report (one screen). | Read the report on Monday. Undo anything you disagree with. Answer its one question, if it has one. |
| **1st, 23:07** | Monthly | Pace toward 1,000 followers, the mix of series, competitors, costs, storage. Trims the playbook. Offers at most 3 decisions. | Tap your answers. |

**What the agent changes alone:** hook styles, story shapes, lengths, music moods, caption wording, hashtags, post times by up to an hour.
**What it only proposes:** brand, niche, safety rules, budgets, daily volume, pausing or adding a series.
**Guard rails:** no rule changes until 10 reels have been measured over 14 days. One thing changed per test. A change that hurts is undone by itself.

**The loop in one line:** post → measure (every night) → **Insights** (worked out by code, no tokens) → decide → change → post.
Open the page's **Insights** tab any day: it says which series earn their slot, which hour works, which first frames lose people, and gives a short "do next" list with the number behind each line. Tap **Send to the agent** on a line you agree with. The Sunday run starts from the same findings, so it thinks less and decides better. With fewer than 10 measured reels, every line is marked as an early signal.

**Where you fit in the loop:**
- Your **feedback** on a reel becomes a soft rule, tried on the next 5 reels. If the numbers disagree, you see both and choose.
- Your **standing rule** applies from the next Plan run and is never undone by numbers.
- The same note three times becomes a hard rule at once.

## 5. Everyday controls

### News speed and picture checks (since 29 Nov)
- **News within minutes.** The Engine now reads the studios' and music labels' own YouTube channels (34 of them) and their Instagram accounts every 20 minutes from 5 AM to midnight. A new trailer, teaser, first look or release date of a Tamil film with a big name, or one on the release calendar, starts the Breaking run within the hour, by itself (since 30 Nov: no key or set-up needed from you): the official upload is its own proof. Up to 3 a day. Before, the watch ran only with the posts, so the Train trailer (out at 5:03 PM on 27 Nov) was seen at 9:31 PM and missed.
- **Off-screen industry news** (deals, OTT rights, salaries, a star's next film, milestones, council and ticket rules) is now its own list in the brief and on the page. Never gossip, never politics.
- **Fast page: Update Machi only** (@update.machi; Chennaiist and Karanta are paused). Only its film posts count, not its personal posts.
- **Post what people already like.** Every news story gets a "heat": how fast people are liking it on Update Machi or the official channel, against that page's usual (2× = twice as fast). The news list the runs read is ordered by importance and heat, and updates and off-screen news are picked from the top. A very hot, important post (2× or more, 500+ likes) wakes the Breaking run by itself. Insights → Fast pages study shows what people like most (box office, trailers, OTT...).
- **Every reel is a Trial Reel (since 30 Nov).** All reels go to non-followers first, with their hashtags; Instagram shares each one with your followers when non-followers like it. Instagram allows only about 5 Trial Reels a day (more blocks them for a day), so at most 5 go out as Trial Reels in any 24 hours and the rest post normally. If Instagram refuses a Trial Reel, it tries again three times over about 4 minutes and once more from a fresh upload; only then does that reel post as a normal reel in the same slot (with an alert), so a slot is never lost. **Music (30 Nov): movie updates get the real trending Tamil song from Instagram**, attached when posted, like tapping "Use audio" (no copyright flag). The agent picks the film's own song, not a cover or remix. If none is found, the reel keeps our own background music. Breakdowns keep our own music. Film songs are never baked into the video any more. Setup shows "Every reel". (Trial Reels had in fact never been switched on because of a settings typo; fixed 29 Nov.)
- **No repeated breakdowns.** A film that already has a breakdown (posted, in the bank, or a reference reel) is never broken down again; the bank never posts a film that already posted. Next tab → Bank shows "film already posted: not used" when it skips one.
- **No length rejections for breakdowns** (29 Nov): whatever gets made posts; every other check stays.
- **Picture checks on every reel:** the cover is checked (not blank, dark or blurred, the face in view); every crop keeps faces inside the frame; ₹ appears only on money, never on a date or a count. What the Engine fixed by itself is listed in the reel's notes under "Fixed by itself"; anything worth a look under "Worth a look". The full study: `lab/results/2026-11-29-news-speed.md`.

### Manual work: the laptop run, now only a rare fallback (since 25 Nov)
**Cloud first (since 25 Nov).** Every night at 11:05 PM the cloud tries the whole list itself with yt-dlp (the same
downloader the laptop uses): trailers, older film trailers, the shorts to study and the trending songs. Whatever it gets
leaves the list by itself, so the laptop run gets shorter or disappears. YouTube usually blocks cloud computers that
are not signed in, so it needs one thing from you, once:
- **Set up once (10 minutes):** make a spare Google account (never your main one: YouTube may block an account used this
  way). In Chrome, sign in to youtube.com with it, install the extension "Get cookies.txt LOCALLY", open youtube.com and
  export the cookies. On GitHub: the repository → Settings → Secrets and variables → Actions → New secret, name
  `YOUTUBE_COOKIES`, paste the whole file, Save. Delete the file from your computer.
- **If it stops working** (the sign-in lasts weeks to months): an alert says so; export the cookies again and replace the
  secret. Until then nothing breaks: the list simply waits for the laptop run below.
- **Export it so it lasts (29 Nov: the sign-in stopped after a day because YouTube rotates cookies of an open browser):**
  open a **private (incognito) window**, sign in to youtube.com with the spare account, open `youtube.com/robots.txt`,
  export the cookies with the extension (allow it in private windows), then **close the private window** without signing
  out. If YouTube says "This content isn't available" for every video, that account is flagged: make a new spare account.
- Instagram song links still need the laptop.
- **The laptop run is now only a fallback:** the Manual work tab shows it only when the cloud has failed 3 nights in a
  row and something is still waiting (an alert tells you). Everything below applies only then.
YouTube and Instagram do not let the cloud computers download some things, so your laptop does them, all in one go:
the trailers the coming reels need, older film trailers for the library, the competitor shorts to study, and this
month's trending songs.
- **Set up once:** (1) install Python from python.org/downloads, ticking "Add python.exe to PATH"; (2) install Google
  Drive for desktop and sign in with the account that owns the iNiKKi Reels folder; (3) make a folder **iNiKKi** on your
  Desktop; (4) save the file `iNiKKi Laptop Run.bat` into it (link and steps on the Manual work tab → "How to do the laptop run").
- **Every 15 to 20 days:** plug in the laptop, double-click **iNiKKi Laptop Run**, keep the black window open (30 to 60
  minutes). It gets the newest helper, its own to-do list and everything on it. At the end it may ask for a trending song:
  type one or press Enter. With Drive for desktop the files go into Drive by themselves; otherwise drag the files in
  `for_drive` into Drive › iNiKKi Reels › from-laptop.
- Press **Done** on the Manual work tab. The Engine picks everything up at once.
- **When:** the tab shows one card with the counts and the due day. A notice comes 3 days before it is due, and again on
  the last day. Nothing stops while you wait: reels use YouTube frames and the library music meanwhile.
- In the chat: `manual` shows the card; `done <job id>` marks it finished.

| I want to… | On the page | Or say in the chat |
| --- | --- | --- |
| See how today stands | **Today** tab | `status` |
| Watch a reel before it posts | Today → **Watch** | `preview 2` |
| See what runs next and when | The countdown at the top, and the **Next** tab | `next` |
| See tomorrow's slots | **Next** tab | `tomorrow` |
| See numbers and what they mean | **Insights** tab | `numbers` · `insights` |
| See costs, limits and voice credits | **Usage** tab | `money` |
| Stop everything now | **Sleep** | `stop everything` |
| Keep making reels but post nothing | **Hold posts** | `hold posts` |
| Start again | **Run** | `resume` |
| Hold one reel | the reel → **Hold** | `hold 2` |
| Drop one reel | the reel → **Skip** | `skip 2` |
| Post one reel now | the reel → **Post now** | `post 2 now` |
| Change a hook or caption before it posts | the reel → **Change words** | `change the hook on 2 to …` |
| Make a better version of a posted reel | the reel → **New version** | `new version of 1 with the hook …` |
| Rate a reel | the reel → **Love it / Not good** and the reason chips | `feedback on 1: hook slow` |
| Set a habit for a series | **Series** → **Add a rule** | `rule for watch this next: …` |
| Pause or resume a series | **Series** → **Pause / Resume** | `pause guess the movie` |
| Suggest a topic | **Today** → idea box | `cover this: …` |
| Change reels per day, slot times, budgets, switches | **Setup** tab | `post 5 a day` |
| How many reels each series posts, and at what time; extras on or off; how many reserves | **Setup** → Reels per day: tap a number per series, pick each time, tap Save day plan | `2 movie updates a day, no extras` |
| Take something back | **Setup** → Your last actions → **Undo** | `undo` |
| Clear the alerts | **Today** → alerts → **Mark all read** | `clear alerts` |

### Reviews and the release calendar (since 22 Nov)
- **Two reviews for every release.** A **Quick Review** on release day at 17:00, from the first reviews, with an early star
  rating. A **Trusted Review** 1 to 4 days later, as soon as 3 of your trusted reviewers are in, with one combined rating.
- **A straight answer.** Each review shows stars out of 5 and **GO** (watch it in theatres, 3.5 and above), **WAIT** (for
  OTT, 2.5 to 3.4) or **SKIP**. The number is worked out by code from the reviews, never guessed: a critic's own stars count
  as given, a review without stars counts by a fixed word scale (positive 4, mixed 3, negative 2...).
- **Your trusted reviewers (since 25 Nov, all three needed):** Baradwaj Rangan (Galatta Plus), Prashanth Rangaswamy (his
  YouTube channel) and Sudhir Srinivasan (his long review on YouTube). The Quick Review uses the earliest credible reviews
  (The Hindu, Cinema Express, The Times of India and other named critics) and posts on release day. A review that is too
  late is skipped, not chased. O.M and Sathyavan Savithiri are skipped. To change any of this, ask the Workshop
  (`niches/tamil-cinema/knowledge/critics.yaml`).
- **The calendar:** every Sunday the agent lists every Tamil release for the next 8 weeks; every day it checks the next
  14 days. A moved date is recorded by code and marked on the **Next** tab. News that sounds like a date change is
  flagged for checking.
- **Nothing missed:** reviews stay on even when extras are off. If a review is not planned in time, you get an alert.
- **Where to see it:** Next tab → Reviews (each recent film: Quick and Trusted) and Release calendar.

### Breakdowns since 22 Nov: one clear point, a visual made for each film
- **No two breakdowns that feel the same (since 1 Dec).** The plan check now refuses a music track the breakdowns played in the
  last 7 days, the same kind of main picture three reels in a row, a picture that looks like a recent one, a closing line
  used in the last four reels, and two breakdowns on one day with the same angle. The music now comes from your whole Drive
  music folder (its strongest tracks per mood), not 16 tracks. The brief lists what was used lately, so it costs no extra tries.
- **Years and dates are said in Tamil (since 1 Dec).** "1993-ல" is said ஆயிரத்து தொள்ளாயிரத்து தொண்ணூத்தி மூணுல and "ஜனவரி 29"
  ஜனவரி இருபத்தி ஒம்பது; the subtitles still show the digits.
- **About 50 seconds or more (since 25 Nov).** The plan check works out each breakdown's length from its voice and
  refuses one under 48 seconds; a made breakdown under 45 seconds is held and never posted.
- **Fresh first (since 25 Nov).** The reels made for today post first. A reserve or a bank reel posts only when today's
  reel for that slot could not be made, and a breakdown slot gets a breakdown, not an update.
- **No fixed structure any more.** A breakdown has a strong hook, then tells one point in the order that works best for
  that film, then loops back to the start. The agent writes the point first in one sentence; if it does not fit in one
  sentence, the film is not ready. No "3 secrets" formulas.
- **Every fact has its source.** Each screen names the link its fact comes from. A line without a source is cut.
- **A visual made for each film.** The new scene builder draws the film's own idea from the plan: a camera gliding
  through train coaches for Viduthalai, a race track for F1, an evidence board for Thani Oruvan. Stock graphics such as
  the speedometer now rest between reels (the speedometer at most once in 10 breakdowns).
- **Examples the agent copies:** the F1 reel, and a Viduthalai reel made with the scene builder (`plans/reference/`).
- **Trending songs** go on music-only reels (updates, Watch This Next, reviews, breaking), from the song's catchiest part.
  Voiced breakdowns keep the library music: if Instagram muted a song there, the voice would go silent too. Reels with a
  trending song are posted normally and never boosted as ads.

### Breakdowns, the channel study and YouTube (19 Nov)
- **Breakdowns lead with a detail now.** The hook is one specific thing in the film you probably missed, or a true story from someone who was there. The technique name comes in the middle as the reason it works. Breakdowns run about 50 to 90 seconds; a strong film can get up to 3 parts in a week (PART 1/3 on screen). Hollywood films are welcome.
- **We study two YouTube channels, for free:** Expert FX and World Filmology (the list is `competitors` in the niche file). Every night the Engine reads their newest shorts and views, and turns the speech of the best ones into text with a free program. The Weekly run writes what works, in our own words, to `lab/study/patterns.md`. We never copy their videos or words.
- **Your only job there:** nothing extra. The shorts to study are part of the laptop run (Manual work, every 15 to 20 days). You can still drop any short's audio into Drive `study-audio/` yourself.
- **YouTube Shorts:** once you add the YouTube sign-in (AGENT.md 19.2, 5 minutes), every reel that posts on Instagram also goes to your YouTube channel. They upload as **private** until Google approves the free audit form; then change `youtube.privacy` to `public` (or ask the Workshop to).

### Switches and usage (page → Setup, page → Usage)
- **Setup → Switches:** main voice (ElevenLabs, with Microsoft always as the backup), which ElevenLabs voice, voice quality and speed, breaking news on/off, calendar awareness, the fast-page watch (Chennaiist), a different design for every breakdown, saver mode, approval, away mode. One tap each; Undo is under "Your last actions".
- **Usage:** GitHub runner minutes with where the month is heading, ElevenLabs credits and how many reels they still cover, pictures, storage (of 15 GB: finished reels are kept 30 days), and the two times of day to keep Claude free for the runs.
- **Runner minutes, since 15 Nov:** a normal day (5 reels plus news and reviews) should use about 60 of the 2,000 monthly minutes, with no saver. Both timers still post (the Claude clock on time, GitHub's own timer as the late backstop), so a day when Claude has no usage left still posts. Building and testing in the Workshop is the part to keep small: about 200 minutes a month.
- **If the runner minutes run out:** GitHub stops every job until the 1st. Nothing moves to Claude. The Engine slows down by itself before that (fewer extras, then 3 new reels a day) so posting does not stop. Saver mode and "one fewer reel a day" are your two levers.

## 6. Refinement loops: making it better

There are four loops. Pick by asking two questions: **one reel or every reel?** and **has it posted?**

| Situation | Use | Counts from |
| --- | --- | --- |
| One reel, **not posted yet** | **Change words**: the Engine swaps the words, re-checks, makes it again, and you preview it. It cannot post half-changed. | About 10 minutes after the next Engine job |
| One reel, **already posted** | **Not good** + reason. Instagram does not let anyone swap a posted video, so this teaches the next reels. Add **New version** only if you want it re-posted. | The next Plan run |
| **Every reel of a series** | A **standing rule**: one sentence, stays until you remove it | The next Plan run (05:37) |
| **The look itself** (layout, animation, a stronger picture on the title screen) | The **Workshop**, with a ready prompt from section 14 | When the build is merged |

### Worked example: the "Loved Jailer 2? Watch these 4" hook felt weak

It has already posted, so:
1. **Tell the agent.** On the page: the reel → **Not good** → **Hook slow**. One tap.
2. **Set the habit.** Series → Watch This Next → **Add a rule**:
   *"Open with a promise and a number, then who it is for: 4 FILMS TO WATCH TONIGHT / IF YOU LOVED JAILER 2. Never open with a question about the last film."*
   Tomorrow's 05:37 plan follows it. Sunday's Weekly run writes it into the playbook.
3. **Optional: re-post a stronger version.** The reel → **New version** → type the new hook. It is made as a new reel and waits. Preview it, press **Post now**, and delete the old one in the Instagram app if you want only one.
4. **Check it worked.** Insights tab: the skip rate of the next 5 Watch This Next reels against the series' middle value.

If the words are fine but the title screen needs a stronger *picture*, that is the look: use the Workshop prompt "Change a look" in section 14.

**Writing a good hook rule:** say what to do, give one example in capitals, say what to avoid. One sentence beats three.

## 7. Previews: today, tomorrow, later

| What | Where | Notes |
| --- | --- | --- |
| **Today's reels** | Page → Today → **Watch** opens the finished video in Drive | Ready from about 07:00. Each reel shows its slot, hook, caption and score. |
| **Hold until I have looked** | **Hold** on a reel, watch it, then **Post now** | For a whole day of looking first: **Hold posts**, then **Post now** on each reel you approve |
| **Tomorrow** | Page → Next → Tomorrow | The slots and series are known today. The topics are decided at 05:37. To steer them: add an idea or a rule before 05:30. |
| **Later this week** | The weekly report | What is being tested next, and any new series pitch |
| **The breakdown bank** | Page → Today | Breakdowns made ahead. They fill a slot if a reel fails. |

## 8. Series: pause, change, add, replace, retire

A series is one settings card (name, look, slot, length, rules). A lineup says which series fill the day. Nothing about a series lives in code.

Every series is the same **7 blocks**: Basics → Structure → Visuals → Voice → Music → Caption and hashtags → Rules. Open a series on the page to see them.

| I want to… | How | Where |
| --- | --- | --- |
| Pause or resume | **Series** → Pause / Resume | Page |
| Change anything about it | **Series** → open it → open a block → **Edit** → **Save this block** | Page |
| Add a section after another one | **Structure** → Edit → press **＋** on the line above, type it, Save | Page |
| Reorder or remove sections | **Structure** → Edit → **↑ ↓ ✕** | Page |
| Change its voice | **Voice** → Edit → provider (ElevenLabs or Microsoft), voice, speed | Page |
| Change hashtags or caption style | **Caption and hashtags** → Edit | Page |
| Add a habit | **Rules** → Add a rule | Page |
| Test it | **Make a test reel**: its reference reel, made with today's settings, lands in Drive `rehearsal/tests`. Never posted. | Page |
| Improve it with sample reels | **Train with samples**: paste a link and one line on what to learn. The Sunday run studies them. Or copy the training prompt and train it now in a chat. | Page (or Workshop) |
| **Add** a new series | **Add a series**: 7 short steps of questions, or start from a copy. It starts as a **draft**: one reel every other day lands in Drive for you to watch, and nothing posts until you press **Move to trial**. | Page |
| Move it forward | **Move to trial** → **Make it live** | Page |
| **Retire** one | **Retire** (its history is kept; Undo brings it back) | Page |
| A brand-new look | Workshop prompt "Add a series" (section 14) | Workshop |
| Let the agent suggest one | Every second Sunday it pitches up to 3, with evidence and cost. | Weekly report |

A change you make shows a small gold dot until it is undone. Everything here costs no tokens; it counts from the next Plan run.

**Life of a series:** pitch → trial (2 weeks, Trial Reels) → live → reworked or retired. A new series needs its own title screen, look, music and rules before its first reel.

## 9. Changing the agent itself

| Change | Where | How |
| --- | --- | --- |
| Reels per day, slot times, budgets, switches | Page → Setup | Counts from the next plan |
| Go live / back to rehearsal | Page → Setup (asks you to confirm) | Rehearsal makes everything but posts nothing |
| A habit for the whole page | Page → Series → **Rule for every series** | Next plan |
| What a thinking run does | Workshop: "Change a run" | Each run has a one-page card in `runs/` |
| A look, animation, music handling | Workshop: "Change a look" | Tested against the reference reels first |
| Brand colours, name, fonts | Workshop: "Rebrand" | One file holds the brand |
| A different topic (niche) | Workshop: "Switch niche" | A pilot week first; a new account is usually safer |
| A brand-new feature | Workshop: describe it in one paragraph | It comes back with a preview |

Every change gets a number, a reason and an Undo in the change log.

## 10. Keeping tokens low

**Where tokens go, measured on 13 Nov:**
| Activity | Before | Now |
| --- | --- | --- |
| A Plan run | About 5.5 million tokens for 3 reels: the run woke one long chat and re-read all of it at every step | Each run starts in a clean chat, so it re-reads only its own work |
| A Refresh run | About 3 million tokens | Same fix |
| Looking at status | The chat searched Drive, opened several files and drew a card: 2 to 3% of a 5-hour limit each time | The page: nothing. The chat: one small file. |
| Making a change | The chat read files, then tried to rewrite them | One small note, nothing read first |

**Habits that keep it low:**
1. **Page first.** Looking and pressing cost nothing there.
2. **Short words in the chat:** `status`, `next`, `hold 2`. The chat is set up to answer from one small file.
3. **One topic per chat.** Start a new chat when the topic changes. Long chats cost more with every message.
4. **Do not upload `AGENT.md` to the Control Room project.** This guide is its only file.
5. **Workshop:** one task per session, and start with "Use the workshop skill." Open a new session for the next task.
6. **Do not ask for drawings** unless you want one. The page already has the cards.
7. **Keep your Claude account lean.** Every new session first loads every plugin and connector you have switched on: about 60,000 tokens before it does anything (measured 13 Nov). Switch off the ones this agent does not use at claude.ai → Customize (plugins and connectors). The agent needs only GitHub, Google Drive and the Claude Code session tools.
9. **A chat manager tidies your chats every night at 03:17.** It is one standing chat that its task wakes each night (since 30 Nov; before, each chat made the next and the chain ran out, and on the new account a chat started fresh by a task gets no tools to make chats). It makes a fresh dispatcher, then archives finished thinking runs, old helper chats and your own chats that finished 2+ days ago (7 days if they wait on you). It never deletes, and never touches THE CONTROL ROOM or "Movie review reels improvements". To keep another chat, add its title to `runs/renew/chats.json` (or ask a Workshop session). Archived chats are still readable: Unarchive brings one back.
10. **Quality vs cost of the thinking runs:** Plan and Refresh use Opus at medium effort; Weekly and Monthly Opus at high (since 26 Nov: on Sonnet the reels lost their motion graphics). Say `plan on opus high` in the Control Room chat for more care, `plan on opus medium` to go back. It counts from the next run.
8. **AGENT.md is never read whole** (about 30,000 tokens). Sessions read its map and one section; a project hook enforces it.

## 11. Files and clean-up

**Where things live:**
| Place | Holds | Size |
| --- | --- | --- |
| GitHub `inikki-reels` | Settings, plans, rules, numbers, this guide. Text only. | Tiny |
| Drive "iNiKKi Reels" | Reels, pictures, music, status, your settings | Capped at 8 GB |
| Instagram | The posted reels | — |

**What is deleted by itself, every night at 23:40:**
| Kind of file | Kept for | Then |
| --- | --- | --- |
| Working files of a reel | 3 days | Binned |
| Rehearsal reels | 14 days | Binned |
| Finished reels | 30 days (14 when storage is tight) | Binned, except the top 10% by views. They live on Instagram. |
| Clip library | Capped at 3 GB | Oldest first |
| Picture library | Capped at 1.5 GB | Oldest first |
| Daily status files | 30 days | Binned |
| Plans (text) | Forever | Packed into one file per month after 30 days |
| Your notes in the inbox | Until applied | Binned, and logged |

- "Binned" means Drive's bin: you can restore for 30 days.
- **Never touched:** `reference-reels`, `meme-bank`, your music folder, `control`.
- Warning on the page at 6 GB. At 7.5 GB the clean-up tightens by itself.
- **GitHub tidies itself:** each thinking run's branch is deleted once its work is taken in. Each run's session is archived by the next run.
- **You never need to delete anything by hand.** If Drive ever feels full, empty Drive's bin.

## 12. When something goes wrong

Every alert says: what happened → what the system already did → what you need to do (usually nothing).

| You see | It means | You do |
| --- | --- | --- |
| "A reel was held" | It failed the plan check or the inspection. A reserve or a bank reel takes its slot. | Nothing. **Make again** if you want that exact reel. |
| "A reel could not be posted" | Instagram refused once. The slot was skipped. | Nothing, unless it repeats: then the Instagram key needs a look (Workshop). |
| "The … job did not finish" | One job stopped. The next run starts fresh. | Nothing, unless it repeats. |
| "A change you asked for was not made" | Your new words failed the check (too long, or the wrong number of lines) | Try again with shorter words |
| "Health check: … need a look" | A key, credit or limit needs attention. It names which. | Follow the one line it gives |
| "Respect mode is on" | Sad news was reported by two trusted sources. Only fitting reels post today. | Nothing. Say `respect mode off` if it is wrong. |
| The page says "updated" hours ago | No Engine job has run since | Check GitHub → Actions; ask the Workshop to "check the clock" |

**Emergency:** press **Sleep**. Nothing posts until you press **Run**.

### Security (the repository is public)
Anyone can read the files and the job logs. Nobody else can change anything, start a job, or see a key. The Engine masks keys and your email before it prints or saves anything, takes commands only from your own Drive account, and looks around once a day (04:01, with the health check).

| You see | It means | You do |
| --- | --- | --- |
| "Security: a command came from an account that is not yours" | Someone else put a file in the Control Room inbox. It was refused. Posting is on hold. | Drive → iNiKKi Reels → Share: remove anyone you do not know. Then **Resume**. |
| "Security: a Drive folder was open to anyone with the link" | The Engine has closed it again. | If you did not open it: change your Google password. |
| "Security: a job was started by someone who is not you" | Someone else used your GitHub account. Posting is on hold. | "If someone gets in", below. |
| "Security: a key may be visible in the repository" | A file holds something shaped like a key. | "If a key leaks", below. |
| "Security: a post appeared that the Engine did not make" | A reel or post is on the page that the Engine did not publish. | If it was you: nothing. If not: "If a key leaks" for Instagram. |
| "Security: voice credits were used outside the Engine" | ElevenLabs credits went down more than the Engine used. | If it was you or a test: nothing. If not: make a new ElevenLabs key. |

**Two GitHub settings to keep on (30 Nov).** Settings → Emails: "Keep my email addresses private" and "Block command line pushes
that expose my email". And the repository's Settings → Rules → Rulesets: a rule for `main` that blocks force pushes and deletion.

**If a key leaks (5 minutes).** 1. Make a new key on that service's own site and delete the old one there (the list of sites is in AGENT.md 21.4; for Instagram, change your password first). 2. GitHub → Settings → Secrets and variables → Actions → click the secret → **Update**. 3. Press **Resume** if posting was on hold. The old key is dead the moment you delete it, so nothing more is needed.

**If someone gets in to GitHub.** 1. Press **Sleep**. 2. GitHub → Settings → Password: change it; Settings → Sessions: sign out everything else; Settings → Applications: remove anything you do not know. 3. Replace every key (the list above), because a job could have read them. 4. Press **Run**.

### A free clock, if you want one (10 minutes, once)
The Claude clock works, but it spends a few tokens every day. A free outside pinger does the same job with none:
1. On GitHub: Settings → Developer settings → Fine-grained tokens → new token for `inikki-reels` only, permission **Actions: Read and write**.
2. On cron-job.org (free): one job per line of the clock table in `runs/README.md`. Each job sends a POST to `https://api.github.com/repos/inikkiplan-web/inikki-reels/actions/workflows/<workflow>.yml/dispatches` with the header `Authorization: Bearer <your token>` and the body `{"ref":"main"}` (for a daily job: `{"ref":"main","inputs":{"job":"brief-plan"}}`).
3. Tell a Workshop session "the outside clock is set up": it switches the Claude clock tasks off.
Or ask the Workshop: "walk me through the free clock, one step at a time."

## 13. The skills (what makes repeat work cheap)

A skill is a short card that tells Claude exactly how to do one repeated job, so it does not work it out again each time.

| Skill | Used by | Does |
| --- | --- | --- |
| `quiet-exit` | Every thinking run | Stops in one step when the switch is off or there is nothing to do |
| `daily-brief` | Every thinking run | Starts from the one-page brief, not from raw files |
| `plan-reel` | Plan run | A fill-in form per look, so plans are right first time |
| `score-reel` | Plan run | The fixed 8-line score, value first |
| `pick-clips` | Plan run | Picks trailer moments from one picture grid |
| `apply-feedback` | Refresh and Weekly | Turns each piece of your feedback or rule into one numbered change |
| `weekly-learn` | Weekly | Reads one computed table, undoes what hurt, at most 5 changes |
| `series-pitch` | Weekly, alternate weeks | The fixed pitch form with evidence and cost |
| `advisor-voice` | Anything you read | Short, plain, card first |
| `series-change` | Workshop | The fixed steps to add, replace, pause or retire a series |
| `workshop` | Workshop | How a build session starts cheaply, tests and ships |
| Control Room instructions | Control Room chat | One read, short answers, one-note actions |

## 14. Ready prompts

### In the Control Room chat
Short is best: `status` · `next` · `tomorrow` · `numbers` · `money` · `alerts` · `series` · `preview 2` · `hold 2` · `skip 2` · `post 2 now` · `stop everything` · `resume`

- `change the hook on 2 to 4 FILMS TO WATCH TONIGHT / IF YOU LOVED JAILER 2`
- `new version of 1 with a stronger hook` (it offers three, you pick)
- `feedback on 1: hook slow, great style`
- `rule for watch this next: open with a promise and a number`
- `rule for every series: never start with a question`
- `pause guess the movie` · `resume guess the movie`
- `cover this: 5 one-night thrillers on Netflix`
- `post 5 a day` · `move the 21:30 slot to 22:00`
- `undo` · `clear alerts`

### In the Workshop (open a Claude Code session on `inikki-reels`, paste one)

**Apply now**
> Use the workshop skill. Apply my Control Room changes now: run the post workflow on main, then tell me what was applied.

**Add a series**
> Use the workshop skill and the series-change skill. Add a new series: [name]. Idea: [one or two sentences]. It should post [how often, which slot]. Closest existing series: [name]. Start it as a trial. Show me its settings card and one sample plan before merging.

**Replace a series**
> Use the workshop skill and the series-change skill. Replace [old series] with [new series idea] in the same slot. Keep the old one's history. Show me the new settings card before merging.

**Retire a series**
> Use the workshop skill and the series-change skill. Retire [series]. Tell me what fills its slot.

**Change a look** (the Jailer 2 title screen is this kind of change)
> Use the workshop skill. In the [Poster Wall] look, make the title screen stronger: [one striking full-screen still behind the hook instead of the four-poster grid; hook in two lines, the number largest]. Re-render the reference reel and show me before and after frames. Do not change the other looks.

**Change a run**
> Use the workshop skill. Change the [Plan] run card so that [what you want]. Show me the before and after lines.

**Check the clock**
> Use the workshop skill. Check that the Engine's jobs ran on time in the last 24 hours (posts at their slots, both briefs, the nightly job) and that the thinking runs started. Say whether GitHub's own timer is still late. List anything that did not run and fix what you can.

**Renew the clock** (every few weeks)
> Use the workshop skill. Make a new clock chat from the rules in runs/README.md, move the clock tasks to it, and switch the old ones off.

**Measure thinking cost**
> Use the workshop skill. Read the usage of the last Plan, Refresh and Weekly sessions (tag inikki-brain), work out tokens and cost per reel, write one line to data/notes/usage.json for the panel, and tell me the numbers in a small table.

**Self-test the thinking runs**
> Use the workshop skill. Fire "RUN selftest" at the dispatcher and tell me whether the note reached main.

**Monthly tidy**
> Use the workshop skill. Tidy up: list branches older than a week, open pull requests, old test files in Drive rehearsal/, and sessions tagged inikki-brain that are not archived. Tell me what you would remove, then remove what is safe.

**Full audit**
> Use the workshop skill. Audit the last 7 days: jobs that failed, reels held and why, alerts that repeated, costs against limits. Give me 5 lines and at most 3 fixes.
