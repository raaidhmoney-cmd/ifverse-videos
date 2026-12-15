# IFVERSE studio: how a scheduled run makes and posts one episode

Read this whole file before working. The code lives in this folder and must sit at `/home/claude/stick`
(it uses that absolute path). In a scheduled (fresh) session the repo is already cloned at
`/home/claude/ifverse-videos` and pushing works; add_repo is NOT available there and is not needed. First run
`git -C /home/claude/ifverse-videos pull` and then `bash /home/claude/ifverse-videos/studio/setup_session.sh`.

## The channel and the owner's standing rules

- Facebook Page **ifverse0o0** (page `1488719327660200`, https://www.facebook.com/1488719327660200; Composio facebook
  connection is active; logo, cover, about and website already set on 15 Dec 2026).
- YouTube **IFVERSE_0o0** (channel `UCrkdj430EWdkbA30TrVff8Q`, uploads playlist `UUrkdj430EWdkbA30TrVff8Q`,
  series playlist "I Woke Up As… | IFVERSE Series"). Instagram **@ifverse_0o0** (IG user `17841462078980410`).
- Series: stickman cartoon Shorts "I Woke Up as a ___" for a **US audience**. Goal: subscribers.
- The owner handed the channel over (15 Dec 2026): make each episode **the day before** it posts; post **1 YouTube
  Short + 1 Instagram Reel + 1 Facebook Reel every day**, by default at 7:00 AM Colombo (01:30 UTC = 8:30 PM New York;
  see "Post time"). Keep going every day **until the owner says stop**: there is no end date. Never wait for his
  approval: he may be asleep.
- Very high quality: YouTube gets a native 4K file, Instagram and Facebook the best file they accept (see "Editing
  standard"). After each episode, learn from the numbers and make the next one better (see "Growth goal").
- Never post, reply to or delete comments. Never buy or trade views/subscribers. Never delete, re-upload or retitle a
  live video.
- Talk to the owner in short, simple Tamil (Tamil script), 2-3 lines. The videos are fully English (American).
- USA first: write for an American family (Mom, Dad, school, the school bus, the neighbor's yard, Wi-Fi, dollars,
  US holidays); no cricket, rupees or other local references. Titles, descriptions, tags and captions in plain
  American English; YouTube defaultLanguage and defaultAudioLanguage "en-US". Never change the channel's country.
- Every post day needs BOTH: the YouTube Short (with its cover as the custom thumbnail) and the Instagram Reel (with
  cover_url). Never skip one; if one fails, retry it and tell the owner.

## Accounts (critical, since 15 Dec 2026)

Composio also holds another project's accounts (StickOops) and those are now the DEFAULT connections. Never use
proxy_execute for YouTube, Instagram or Facebook. Always pass the account id: run_composio_tool(..., account=...) in the
workbench, or "account" in COMPOSIO_MULTI_EXECUTE_TOOL.
- YouTube: `youtube_lemon-puya` (alias "YT account 1", channel UCrkdj430EWdkbA30TrVff8Q). NOT youtube_frow-patmos.
- Instagram: `instagram_hamlet-nou` (@ifverse_0o0, user 29437631702570363). NOT instagram_mines-limner (stickoops_0o0).
- Facebook: `facebook_relock-hasty` (Page 1488719327660200).
If an id is missing, pick the connection whose channel/username is IFVERSE; never another one.
YouTube has no Composio tool for publishAt, so the Short is uploaded as PUBLIC at post time by the posting task
(YOUTUBE_UPLOAD_VIDEO, then YOUTUBE_UPDATE_THUMBNAIL, then YOUTUBE_ADD_VIDEO_TO_PLAYLIST, all with the account).

## Newer rules win

The owner's instructions of 15 Dec 2026 replace older notes, including the older "ifverse-shorts-house-rules" skill,
wherever they differ: do NOT wait for his OK before making a video, do NOT ask him "upload?" or remind him to upload
(the scheduled tasks upload and post), do NOT use the ElevenLabs Luke voice or one single narrator voice (use a voice
per character, below), never repeat Mom fainting, and use at most 5 hashtags on Instagram.
Owner, 15 Dec 2026 11:36-11:43: keep uploading daily until he says stop; upload in 4K, very high quality (the four
episodes already made for 15-18 Dec go out as they are); target US viewers; when views are low, analyze the video
and fix the next one (hook, quality, hashtags); if the post time does not work, change it.

## Story rules (every episode)

- First line: "I woke up as a ___ for one day," plus a funny stake in the same or next sentence (strong hook; the
  first 2 seconds decide the swipe).
- Frame 0 already shows the hero AS the new character in its NEW world, with a 2-4 word on-screen hook. Never open
  on the sleeping boy, never a recap.
- One chain of cause and effect told like a kid ("so", "then"); logic first, then comedy; every change of state is
  said plainly ("I was human again"). Biggest gag before 15 s; best gag saved for the end.
- A whole new world every episode (never the same house twice). Bright, rich colour like the Billionaire episode.
- Same hero kid every episode (`E1.BOY_PJ`, his own face). Family normal. Never Mom fainting again.
- Last line: "Comment what I should wake up as next!"
- Under 60 seconds including the end card: about 125-146 words at speed 0.95. Cut words, never speed up.
- Original only: no brands, logos, apps, real people or known characters (no Grinch, red-nosed reindeer, Frosty,
  Elf on the Shelf, Shrek, Minecraft, Roblox, Fortnite, real apps or channels).

## Voices (free, offline: the free-voiceover skill, Kokoro)

A voice per character, fitting the body. Tag every line `[speaker]` or `[speaker:feeling]` and pass `--voices`;
`--speed 0.95 --pause 0.35 --format both`.
- hero as Santa / an old or big man: `am_santa` (Santa) or `am_liam-2` (Voice B, "the snow voice")
- hero as a kid (when he is human again at the end): `am_liam+3`
- gruff animal or monster: `am_fenrir-3`; women/mom: `af_heart` or `af_bella`; girls: `af_nicole+3`;
  grandma: `bf_emma`; dad/teacher (man): `am_michael`
- Never clone or imitate a real person's voice.

## Editing standard (the Billionaire episode)

About 25 shots of 2-3 s; a punch zoom on each line's key word (HITS); 6-8 IMPACTS; one freeze frame with a label;
one slow-motion instant replay of the key moment; whips between worlds; yellow word captions at y about 405 (faces
below it); labels low (y 1450-1560); stickers; end card; music sections (comedy, suspense, bright); SFX; -14 LUFS.
Motion check: mean frame difference about 12+, no dark scenes (mean luma about 160+), no black frames.
Deliverables (from Santa, 19 Dec, on): render natively in 4K and make the upload files with
`python3 /home/claude/stick/tools/master4k.py /home/claude/stick/<ep> build_<ep> <key>`. It takes about 16 minutes
for a 58 s episode on 2 cores (render 5, HEVC 9, 1080 2), so run it in the background and wait for the line
"MASTER4K DONE" (or run its steps render, youtube, ig one by one). It writes into the repo root:
- `<key>_2160.mp4` for YouTube: 2160x3840 HEVC, kept under 95 MB because GitHub refuses files over 100 MB.
- `<key>_1080.mp4` for Instagram, Facebook and TikTok: 1080x1920 H.264, downscaled from the 4K render. Instagram
  accepts at most 1920 px wide, so never send it the 4K file.
Both are 30 fps and -14 LUFS. Add a cover JPG (1080x1920). The four episodes made before (15-18 Dec) keep their
1440p YouTube files (owner: "just upload the ones already made").
Instagram shows new and little-watched Reels in lower quality and raises it as views grow (Instagram's head said so in
Oct 2024), so a soft Instagram picture is not fixed by re-uploading; never re-upload a live Reel.

## Calendar (post date: "I woke up as ...")

Dec 19 Santa (made from santa/) | 20 a snowman (snowman/) | 21 my Mom | 22 a Christmas tree | 23 a Christmas present |
24 Santa's cookie | 25 the new puppy (Christmas morning) | 26 leftovers in the fridge | 27 a snowplow | 28 a penguin |
29 a video game character (original) | 30 a firework | 31 the New Year's Eve ball |
Jan 1 a New Year's resolution | 2 a treadmill (January gym rush) | 3 an alarm clock (back-to-school Monday) |
4 my teacher | 5 a T-Rex (tiny arms) | 6 the class hamster | 7 the Wi-Fi router | 8 a pizza | 9 a robot vacuum |
10 Grandma | 11 my little sister | 12 a shark | 13 an astronaut | 14 a pigeon | 15 a vending machine | 16 a caveman |
17 a sloth | 18 an alien at school | 19 a ninja | 20 a pirate | 21 a fly | 22 a king | 23 a mermaid | 24 a dragon |
25 my Dad | 26 the family car | 27 a giant | 28 a one-inch-tall kid | 29 a unicorn | 30 a toaster |
31 a YouTuber with 0 subscribers.
After 31 Jan keep going (the owner said: until I say stop). When the calendar has no entry for tomorrow, first add
the next 7 ideas here: original, American, family-friendly, a new world each time, taken in this order from comment
requests, the format of the best episode so far, and transformations the series has not done; never a brand or a
known character.
If an episode clearly beats the channel's median after 2 days, its Part 2 may take the next slot (note it in
STATUS.md). Already made (do not repeat): girl, cat, boy, old man, baby, fish, billionaire, superhero, friend's phone,
ghost.

## Growth goal and learning loop

The owner's targets for the first month: 1,000 YouTube subscribers, 1,000 Instagram/Facebook followers, 1 million
views, mostly from the USA. Nobody can promise numbers, so earn them. Owner, 15 Dec 2026: "if views don't come, look
at the video, analyze it, and make the next one with a proper hook, quality and hashtags."

Before writing each script, read the numbers of the last 3 episodes (read only, IFVERSE accounts):
- YouTube Analytics (YOUTUBE_QUERY_ANALYTICS, ids channel==MINE, account youtube_lemon-puya): per video views,
  engagedViews (engagedViews / views = the share that did not swipe away), averageViewPercentage,
  averageViewDuration, subscribersGained, and views by country (US share). For the weakest recent Short also the
  retention curve (dimension elapsedVideoTimeRatio, metric audienceWatchRatio, filter video==ID) to find the second
  where viewers leave, and what was on screen and said there. Analytics lags 2-3 days; before that, use the public
  view counts (YOUTUBE_GET_VIDEO_DETAILS_BATCH) and say it is early.
- Instagram (account instagram_hamlet-nou): INSTAGRAM_GET_IG_MEDIA_INSIGHTS views, reach, ig_reels_avg_watch_time,
  reels_skip_rate, shares, saved. Facebook (account facebook_relock-hasty): FACEBOOK_GET_GRAPH_OBJECT with
  object_id = fb_video_id and fields 'views,length,video_insights{name,values}' gives plays, average watch time and
  post_video_retention_graph (41 points spread over the video's length: point i = i/40 of the way through).
Write in STATUS.md under "Lessons": the numbers in one line per episode, where viewers left, and the ONE change for the
next episode (for example: a stronger first 2 seconds when many swipe away, cut the part where viewers leave, the
biggest gag earlier, a clearer title). Apply it in the new script and edit. Change one thing at a time so the next
numbers say whether it worked. Never edit a live video. Never buy views, followers or subscribers.

Skip check (owner, 15 Dec 2026: "viewers who skip don't like it; check how many skip"): for every post read how many
swipe away at the start: Instagram reels_skip_rate (share who skip in the first 3 s), YouTube engagedViews / views
(the share that did not swipe away), and Facebook "3-second views" / views (shown only in the app's Post details, not
in the API; use the owner's screenshots; the API retention graph starts after the scroll-past and looks better than
it is). First numbers: Billionaire 23% skip on Instagram; on Facebook only 48% stayed 3 s (128 of 265). If Instagram
skip is over 30%, YouTube engaged share under 65%, or Facebook 3-second views under 60% of views, or any of them is
worse than our own median, the hook failed: the next episode's hook is the one change.
Hook test before voicing every new script: write 8 opening lines from different formulas, score them with
`python3 $YS/hookscore.py --mode short hooks.txt` (YS = the yt-script skill folder under /root/.claude/skills/synced/),
keep the best one that is also true to the story, and check that frame 0 shows it.

Hashtags: the YouTube description ends with "#shorts #iwokeupas #<topic>" plus at most 2 more (the first 3 show above
the title). Instagram takes at most 5 (it rejects more): 2 broad (#funny #animation) and 3 specific (#iwokeupas
#<topic> and one more). Change the hashtag set only as that week's one test.

## Post time

Default: 7:00 AM Colombo = 01:30 UTC = 8:30 PM New York (US evening). Shorts and Reels keep being shown for many hours,
so the hook matters more than the minute; change the time only on evidence. If the last 3 posts each got fewer views in
their first 24 hours than the channel's median, and the hook or topic is not the clear reason, move the next 3 posts to
ONE other slot and compare: 4:30 AM Colombo (23:00 UTC = 6 PM New York, 3 PM Los Angeles) or 10:30 PM Colombo
(17:00 UTC = 12 PM New York). Keep the slot that wins and write "Post time: ..." with the reason in STATUS.md. The
posting task runs 4 minutes before the chosen time, and the Facebook Reel is scheduled for the same time.

## Pipeline (copy the newest finished episode as the template: `phone/` = Friend's Phone, then `santa/`)

1. Script: `<ep>/script/script_v1.txt` (plain) and a tagged copy for the voices. Check it like a retention reviewer.
2. Voice: `python3 $FV/vo.py make <tagged script> --voices "hero=...,mom=..." --speed 0.95 --pause 0.35 --format both
   --out "<Name> - cast"` where FV is the free-voiceover skill folder under /root/.claude/skills/synced/.
3. Timing: copy `phone/timing_phone.py` -> `<ep>/timing_<ep>.py` (VO paths, FREEZE_AFTER word index,
   REPLAY_AFTER word index, END_AFTER = the word before "Comment", INSERT beats). Writes words_final.json, meta.json,
   voice_final.wav. Total must stay under 60 s.
4. Kit and sets: `<ep>/<ep>_kit.py` (+ sets). Reuse stick.py, ep.py (E1.P, E1.joints_of, E1.shadow, E1.poof),
   kit.py, quad.py (animals), phone/phone_kit.py helpers (glow, grad, tears, bokeh_bg, flash_bg). Render a test
   sheet and look at it.
5. Episode: `<ep>/<ep>_ep.py` with `@shot(t0, t1)` functions and `Cam` keys tied to word times `ws(i)`. It must export
   what the edit uses: WD, ws, we, TOTAL, FREEZE0/1, REPLAY0/1, END0, LAND_T, REP_T0/REP_T1/REP_RATE, FREEZE_FOCUS,
   IMPACTS, STICKERS, EVENTS, SHOTS, label, end_card and the T_* times used for WHIPS / FLASH_CUTS / music.
6. Edit: copy `phone/phone_edit.py` -> `<ep>_edit.py` (imports, WHIPS, FLASH_CUTS, HITS, VOICE, replay label, freeze
   sticker/label, music sections). SFX: `<ep>_sfx.py` like phone/phone_sfx.py (custom sounds, else fall back).
7. Build: copy `phone/build_phone.py` -> `<ep>/build_<ep>.py` (NAME, paths) and run its audio step; for a quick look
   use its preview step (540p). Then make the upload files with `tools/master4k.py` (see "Editing standard"; it renders
   the 4K video itself). Check stills at many times from `<key>_1080.mp4`, duration, loudness, frames, motion, luma.
   Cover: copy `phone/cover_phone.py`.
8. Save progress often: push the episode's code into `studio/<ep>/` in the repo after the kit, after the episode and
   at the end, so a cut-off run can be continued.

## Quality gate (check every item before creating the posting task)

Owner, 15 Dec 2026: "quality, edit, hook: everything must be right."
1. Hook (viewers decide in the first 1-3 s: on Facebook only 128 of 265 Billionaire viewers stayed 3 s): from frame
   0 the picture MOVES (a camera push or the hero in action, never a still pose), a punchy sound hits at 0.0 s, a big
   2-4 word text hook is readable from frame 0, and the first word is spoken by 0.1 s (no silence at the start;
   Billionaire began at 0.3 s). Frame 0 shows the hero AS the new character in the new world. The first line ends by
   about 2.5 s; a big visual gag by 5 s and another by 9 s; no flash-forward or explaining lines between 3 and 10 s
   (the Billionaire Facebook Reel lost 40% of the rest there).
2. Edit: about 25 shots; a punch zoom on each line's key word; 6-8 impacts; one freeze; one slow-motion replay; whips;
   music sections and SFX; captions never cover a face.
3. Picture and sound: `<key>_2160.mp4` is 2160x3840 HEVC and `<key>_1080.mp4` 1080x1920 H.264, both with sound and
   under 60 s; -14 LUFS (within 1 LU); no black or frozen frames; scenes bright (mean luma about 160+). Look at 12+
   stills spread over the video, including 0.0 s, 2 s, 5 s, 9 s, the freeze, the replay and the end card.
4. Words: the captions match the voice word for word; names and numbers right.
5. Text: title with the funniest consequence (keep the part before " #shorts" short enough to read on a phone),
   description, 11 tags, hashtags (YouTube 3-5, Instagram at most 5), and a cover that reads at thumbnail size.
If an item fails, fix it first. If it cannot be fixed before the post time, still post the best version (a day is
never skipped) and tell the owner exactly what is weaker.

## Posting

1. The repo root must hold `<key>_2160.mp4` and `<key>_1080.mp4` (master4k.py writes them there) and
   `<key>_cover.jpg`. Add a `<key>` entry to the repo's `plan.json` with the same fields as the others: yt_file (the raw
   URL of `<key>_2160.mp4`), ig_file (the raw URL of `<key>_1080.mp4`), cover, yt_thumbnail (= cover),
   yt_title ("I Woke Up as a ___… [funniest consequence] 😱 #shorts", under 100 chars), yt_description (2 lines of
   story, then "👇 Comment what I should wake up as next!" and "🔔 Subscribe so you don't miss the next one!", then
   "#shorts #iwokeupas #<topic> #funny #animation"), yt_tags (11 tags incl. "i woke up as a <x>", "i woke up as",
   "ifverse", "funny animation", "stickman animation", "animated shorts", "funny shorts"), yt_publishAt_utc
   (the post time in UTC, by default 01:30:00Z on the post date), ig_caption (story + "Comment what I should wake up as next! 👇 Follow for more." and AT MOST
   5 hashtags: Instagram rejects more). Commit and push (`git -c push.negotiate=true push`).
2. YouTube's daily upload limit resets at 13:30 Colombo and is often used up by the next morning, so the Short goes
   up PRIVATE the day before: create a one-shot task from TEMPLATES.md section P at 13:41 Colombo today (or, if this
   run is still going after 13:30, do section P yourself). Then create ONE fresh-session scheduled task with
   create_trigger 4 minutes before the post time (by default 06:56 Colombo on the post date; check that
   derived_state.permission_mode is "auto"): it makes the YouTube Short public and posts the Instagram Reel and sends
   the TikTok file. Use TEMPLATES.md section A, changing only the key, date and caption start.
3. Facebook: schedule the Reel natively right away (no extra task needed): Composio tool FACEBOOK_PUBLISH_PAGE_REEL
   (account facebook_relock-hasty) with page_id 1488719327660200, file_url = the raw GitHub URL of `<key>_1080.mp4`, description = ig_caption,
   video_state "SCHEDULED", scheduled_publish_time = unix time of the post time (by default 01:30:00Z on the post
   date). Save the returned
   video_id as fb_video_id in plan.json.
4. Update STATUS.md, push. Tell the owner 2-3 Tamil lines with SendUserMessage and send the cover with SendUserFile.
