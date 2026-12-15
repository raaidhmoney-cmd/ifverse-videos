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
  Short + 1 Instagram Reel + 1 Facebook Reel every day at 7:00 AM Colombo** (01:30 UTC = 8:30 PM New York). Never wait for his
  approval: he may be asleep.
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
Deliverables: 1440x2560 (YouTube, CRF 16) and 1080x1920 (Instagram, CRF 17), 30 fps, a cover JPG.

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
If an episode clearly beats the channel's median after 2 days, its Part 2 may take the next slot (note it in
STATUS.md). Already made (do not repeat): girl, cat, boy, old man, baby, fish, billionaire, superhero, friend's phone,
ghost.

## Growth goal and learning loop

The owner's targets for the first month: 1,000 YouTube subscribers, 1,000 Instagram/Facebook followers, 1 million
views, mostly from the USA. Nobody can promise numbers, so earn them: before writing each script, read the numbers of
the last 3 episodes (YouTube Analytics through Composio: views, engagedViews, averageViewPercentage, subscribersGained,
country; Instagram: reach, views, ig_reels_avg_watch_time, shares; Facebook Reels plays) and write down in STATUS.md
the one lesson you apply (for example: a stronger first 2 seconds, a shorter middle, a better title). Read only; never
edit a live video. Never buy views, followers or subscribers.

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
7. Build: copy `phone/build_phone.py` (NAME, paths): audio, video1080, video1440 (two workers each), final.
   Check stills at many times, duration, loudness, frames, motion, luma. Cover: copy `phone/cover_phone.py`.
8. Save progress often: push the episode's code into `studio/<ep>/` in the repo after the kit, after the episode and
   at the end, so a cut-off run can be continued.

## Posting

1. Copy the finals to the repo root as `<key>_1440.mp4`, `<key>_1080.mp4`, `<key>_cover.jpg`. Add a `<key>` entry
   to the repo's `plan.json` with the same fields as the others: yt_file, ig_file, cover, yt_thumbnail (= cover),
   yt_title ("I Woke Up as a ___… [funniest consequence] 😱 #shorts", under 100 chars), yt_description (2 lines of
   story, then "👇 Comment what I should wake up as next!" and "🔔 Subscribe so you don't miss the next one!", then
   "#shorts #iwokeupas #<topic> #funny #animation"), yt_tags (11 tags incl. "i woke up as a <x>", "i woke up as",
   "ifverse", "funny animation", "stickman animation", "animated shorts", "funny shorts"), yt_publishAt_utc
   (post date 01:30:00Z), ig_caption (story + "Comment what I should wake up as next! 👇 Follow for more." and AT MOST
   5 hashtags: Instagram rejects more). Commit and push (`git -c push.negotiate=true push`).
2. Create ONE fresh-session scheduled task with create_trigger at 06:56 Colombo on the post date (check that
   derived_state.permission_mode is "auto"): it posts the YouTube Short (public) and the Instagram Reel and sends the
   TikTok file. Use TEMPLATES.md section A, changing only the key, date and caption start.
3. Facebook: schedule the Reel natively right away (no extra task needed): Composio tool FACEBOOK_PUBLISH_PAGE_REEL
   (account facebook_relock-hasty) with page_id 1488719327660200, file_url = the raw GitHub URL of `<key>_1080.mp4`, description = ig_caption,
   video_state "SCHEDULED", scheduled_publish_time = unix time of the post date 01:30:00Z. Save the returned
   video_id as fb_video_id in plan.json.
4. Update STATUS.md, push. Tell the owner 2-3 Tamil lines with SendUserMessage and send the cover with SendUserFile.
