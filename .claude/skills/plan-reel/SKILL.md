---
name: plan-reel
description: Fill the plan form for a reel's look once, validate it, save it.
---
# plan-reel
Approved looks (Stage, Bulletin, Poster Wall, Verdict, Flash): the plan form is templates/README.md. Copy the
series' reference plan (plans/reference/, named under "reference" in its series.yaml) and change only the content.
Work in this order (value first, AGENT.md 5.7): lead (topic, insight, sources) → worth_it answers → script (Tamil
voice lines in short sentences; each also written word for word in Tanglish as voice_tg) → screens and motion
graphics from niches/tamil-cinema/motion_library.md → pictures last → music → package.
- Breakdowns (from 23 Nov, Harish): write "lead.point" FIRST: one sentence of 25 words or fewer, what the viewer knows
  after watching. No fixed structure: the hook (title screen), the point told in the order that lands best for this
  film (2-6 screens), the end. Every screen except the end has "src" (the number of its link in lead.sources, or
  "analysis"); at least 2 sources, checked by web search. No formula phrases ("3 secrets", "secret 1"): the series
  card's avoid_phrases. A named technique only when it makes the point clearer (then name, definition of 6 words or
  fewer, recap on the end card).
- Read the brief first: "Today" (day, hour, season: use it in hooks and titles), "Series settings changed in the
  Control Room" (they win over the series file) and "Breakdown designs used lately".
- Breakdowns: name a design kit in "design" that the last 3 breakdowns did not use (the brief lists them). Draw the
  film's idea: one hero visual made for THIS film, best a "scene" (the scene builder: drawn props that move and act on
  the voice's words; copy plans/reference/breakdown-scene-viduthalai.json and templates/README.md), else board, climb,
  track, layers or detail when it shows the thing itself. Stock graphics the brief lists as cooling are refused.
- Watch This Next, from 15 Nov: the title screen has a "kicker" (2-4 words tying the list to today, from the brief's
  Today lines) and 2 lines that fit the day; each film has "plot" (one sentence, 16 words or fewer, no spoilers) and
  "plot_beats" (2-3 beats, 6 words or fewer each); title 3.2 s, film 7.4 s (card, then plot), recap 5 s at most.
- Watch This Next: every film screen has rating (Letterboxd), proof (one award, festival or famous fact), watch
  (where to watch in India, checked on JustWatch today) and a reason of 6 words or fewer. Add each film to
  niches/tamil-cinema/knowledge/recommended_log.csv.
- Movie updates, reserves too (Harish, 2 Dec; the plan check refuses less): a viral scene each, like the tennis match.
  Copy plans/reference/update-viral-scene.json. title → ONE playful scene → at most one `number` → end, about 20-24 s.
  Hook: 2 short lines in capitals with a hype word (TAMIL SONG WAR 🔥, TRAILER ROCKET 🚀, LEVEL 40 UNLOCKED 🎮), one
  emoji, and "burst" (emojis popping around the title, e.g. "🔥🔥💥"); a versus angle adds title.vs (both stars' stills).
  Scene (templates/README.md, bulletin) by the story: head to head → match, fight or tug (1-3 rounds, names ≤10,
  labels ≤16); 3-4 rivals → race; a climb over time → rocket; one big number vs a record → speedo; a milestone →
  levelup. Never the scene of another update today or of the last 3 (the brief lists them). Views and likes: money: false.
  Cover (Harish, 2 Dec: actors too small, poster words cut): the title still card shows only the middle of the picture,
  so download the title picture (i.ytimg.com) and look at it. Give its asset "crop": [x, y, w, h] (0-1, at least 0.3
  a side) around the stars' faces with no poster word inside, about the card's shape (w/h = 0.83 for a YouTube picture).
  If the faces sit on the poster's words, use a trailer frame (maxres1-3) with a clear face and "still_face": 0.45 on
  the title instead (it zooms onto the faces). The plan check refuses a title picture with neither.
- Updates and breaking: music-only, no spoilers, 2 trusted sources in lead.sources.
- Reviews (from 23 Nov): Quick Review (movie-review, release day) or Trusted Review (trusted-review, only reviewers from
  niches/tamil-cinema/knowledge/critics.yaml, at least 3). Copy plans/reference/review-quick.json or review-trusted.json.
  List every review in "rating" (stars as the critic gave them, else a verbal word), run the plan check: it prints the
  score and the answer (GO / WAIT / SKIP) to put in "rating" and on the stars screen. Never guess a score.
- Pictures: the film's own official stills, posters or trailer frames (AGENT.md 5.11). An official YouTube frame is
  {"src": "engine/.cache/stills/<film>/<youtube id>_maxres2.jpg"} (maxresdefault, maxres1, maxres2, maxres3);
  anything else gives "fetch": {"url": "..."}. Add "crop": [x, y, w, h] (0-1) to cut baked-in text.
  A trailer's YouTube id: the brief's library list, or curl -s -A Mozilla/5.0
  "https://www.youtube.com/results?search_query=<film>+official+trailer" | grep -o '"videoId":"[^"]*"' | head -3;
  open https://i.ytimg.com/vi/<id>/maxresdefault.jpg to check it is the film's official trailer.
- Graphics land on a word the voice says: {"cue": {"word": "<a word from that screen's Tamil line>"}}.
- Song, every series (Harish, 2 Dec: never a spoof, only hits that fit): only an approved song from the brief, by id,
  with the reel's mood: "ig_audio": {"id", "song", "mood"}, the mood one the song fits; not twice a day; none fits:
  {"none": "why"} (our own music plays). Never a song by its title alone. Never a film song in the file. Among approved
  songs that fit, take one that did not play today or yesterday (Harish, 2 Dec: keep the songs diverse).
- Music in the file (what the cuts follow): 1-3 parts that follow the story; the first starts on screen 0.
  Bold, never subtle. Pick a library track (brief: "Fresh music for breakdowns",
  data/music/library.json: "track" = its key, "from" = its hook_at) or engine/music_index.json. A breakdown never reuses a
  track the brief lists as played in the last 7 days, a hero kind 3 times in a row, a look-alike scene or a closing line
  from the last breakdowns (series card breakdown_variety).
- Package: caption lines, 3-5 hashtags, cover title (it names the reel in Drive), slot, first comment.
- The id is "<date>-<short name>" (e.g. 2026-11-14-breakdown-kaithi); save it as plans/<date>/<id>.json.
Breakdowns: start from the study cards (data/study/), bend the source (series card `bend`), check every fact by web
search (Wikipedia production section, IMDb trivia, interviews) and give each screen its "src". 8-18 words a screen;
"tail": 0.12 on every screen but the title. Before saving, read the script aloud in your head: if a screen does not
serve lead.point, cut it.
Pictures: the YouTube frames grid for the film (brief: Official stills, source youtube) or {"fetch": {"youtube": id, "frame": f}}.
Validate with: python -m engine.plancheck <plan file>. Fix what it reports, then save.
Older looks (Diorama for Guess the Movie, Cinematic for Artwork + Quote): fill templates/<template>/plan_form.json
and validate the same way.
If the check cannot start because a module is missing: pip install -q pyyaml, then run it again.
