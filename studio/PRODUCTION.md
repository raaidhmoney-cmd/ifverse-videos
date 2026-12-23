# IFVERSE studio: how a scheduled run makes and posts one episode

Read this whole file before working. The code lives in this folder and must sit at `/home/claude/stick`
(it uses that absolute path). In a scheduled (fresh) session the repo is already cloned at
`/home/claude/ifverse-videos` and pushing works; add_repo is NOT available there and is not needed. First run
`git -C /home/claude/ifverse-videos pull` and then `bash /home/claude/ifverse-videos/studio/setup_session.sh`.

## The channel and the owner's standing rules

**18 Dec 2026 (owner, newest): ONE new episode a day; YouTube, Instagram and Facebook carry the same videos and post
TOGETHER at 13:31-13:35 Colombo (YouTube's API limit resets 13:30 Colombo); 7 new episodes for 21-27 Dec, ALL made
on Sunday 20 Dec night from 23:00 Colombo by the production task (owner 12:03: "7 videos"; later nights only finish
what is missing); before making them, the full check of hooks,
skips and views on all three platforms.**

- Facebook Page **ifverse0o0** (page `1488719327660200`, https://www.facebook.com/1488719327660200; Composio facebook
  connection is active; logo, cover, about and website already set on 15 Dec 2026).
- YouTube **IFVERSE_0o0** (channel `UCrkdj430EWdkbA30TrVff8Q`, uploads playlist `UUrkdj430EWdkbA30TrVff8Q`,
  series playlist "I Woke Up As… | IFVERSE Series"). Instagram **@ifverse_0o0** (IG user `17841462078980410`).
- Series: stickman cartoon Shorts "I Woke Up as a ___" for a **US audience**. Goal: subscribers.
- The owner handed the channel over (15 Dec 2026): make each episode **the day before** it posts; post **1 YouTube
  Short + 1 Instagram Reel + 1 Facebook Reel every day**, by default at 7:00 AM Colombo (01:30 UTC = 8:30 PM New York;
  see "Post time"). Keep going every day **until the owner says stop**: there is no end date. Never wait for his
  approval: he may be asleep.
- Very high quality in 1080 HD (owner, 15 Dec 2026 13:43: "no 4K, post 1080 HD"): one 1080x1920 file for YouTube,
  Instagram, Facebook and TikTok (see "Editing standard"). After each episode, learn from the numbers and make the
  next one better (see "Growth goal").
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
- Instagram: `instagram_perten-bander` (@ifverse_0o0, user 29437631702570363). NOT instagram_mines-limner (stickoops_0o0).
- Facebook: `facebook_aport-cavia` (Page 1488719327660200).
If an id is missing, pick the connection whose channel/username is IFVERSE; never another one.
YouTube has no Composio tool for publishAt, so the Short is uploaded as PUBLIC at post time by the posting task
(YOUTUBE_MULTIPART_UPLOAD_VIDEO, then YOUTUBE_UPDATE_THUMBNAIL, then YOUTUBE_ADD_VIDEO_TO_PLAYLIST, all with the account).

## READ studio/LESSONS.md FIRST (owner 21 Dec 19:44): it is the channel's memory of every mistake. Before writing any episode read it all; before posting check the video against every rule in it.

## SKIP LESSONS FROM MOM (21 Dec, first 5.5 h: FB hold 97% -> 67% at 4-6 s, 22% -> 5% on the end card; IG skip 25.5%)

Checked frame by frame (0.2 / 1.5 / 3 / 4.2 / 5.4 / 6.8 / 8.2 s):
1. Frame 0 was a big poof cloud covering the character, and the 5:00 alarm clock was cut at the edge: the first
   picture showed no person and no joke. RULE: frame 0 = the character's face, big and clear, plus the episode's
   curiosity text; the poof is short and never covers the face; nothing important cut by the frame edge.
2. 2.3-5.5 s was setup only ("Five A.M. Everybody's sleeping. Except me.") over a slow hallway walk: no joke until
   "nobody likes the same sandwich" at ~10 s and "it was on his foot" at ~14 s. That is exactly where people left.
   RULE: the first true-life gag lands by 3 s (cold open on the strongest moment, then the premise); never a
   setup-only line between 2 and 8 s; a payoff every 3-4 s from then on.
3. In the hallway and lunch shots the character was small (doors and counter filled the frame). RULE: in the first
   10 s the character's face fills at least a quarter of the frame width; no wide establishing shots early.
4. On-screen tags repeated the voice ("EVERYONE: ASLEEP"). RULE: a tag must add something the voice does not say.
5. End card lost most of the remaining viewers. RULE (already confirmed): no separate end card; the comment question
   sits on the last story scene.
Apply all five to next week's episodes and check each one frame by frame (0, 0.5, 1, 2, 3, 5, 8 s) before posting.

## CONFIRMED CONTENT STRATEGY (owner, 21 Dec 2026 12:32) - base every IFVERSE decision on this

- Decide only from our own data; never from guesses. One good video is not proof: a format wins only when several
  videos improve the same way.
- Core idea stays; improve execution only. COMEDY FIRST: Girl/Boy won on relatable real-life comedy (comments: "that's
  how we live", "no pocket"). No sad stories as the main idea; emotion only in the last scene, naturally (Santa's Mom,
  Teacher's "I love you"). Mystery/suspense is untested: Vampire = real-life comedy.
- No separate end card: the comment question ("What should I wake up as next?") sits on the last story scene.
- "Send this to ..." only where it fits the story, not by habit.
- Part 2 of a hit = new story, new jokes; never reuse the template.
- ONE change at a time so the result can be measured. First test (next week): no end card, question on the last scene.
- Next 10: 1 Vampire (request), 2 Girl Part 2 (hit), 3 Cat Part 2 (request), 4 Boy Part 2 (hit), 5 Giraffe (request),
  6-10 the most-asked new comment requests.
- BASELINE (owner's YouTube Studio screenshot, 21 Dec, last 28 days): 6.7K views, 4.0K engaged, 61.6% stayed to watch,
  38.4% swiped away. Top: Superhero 1.4K, Girl 1.4K, Old Man 1.3K, Friend's Phone 1.2K, Billionaire 1.0K. Compare every
  new video with this. Note: the YouTube top list differs from Instagram (Boy 34.8K on IG, only ~50 on YouTube; Superhero
  top on YouTube with 0 IG shares), so judge each platform on its own numbers.
- Report each platform separately (YouTube: views, stayed to watch, swipe, retention; Instagram: views, skip rate, watch
  time, shares; Facebook: views, watch time, retention, shares); never one mixed views number. A new video's first-24-h
  swipe vs the 28-day 38.4% baseline is PROVISIONAL (different views and time window) until it has settled.
- Daily analysis tracks: views and reach, first-3-s skip, average watch time, shares and comments, comments that came
  from the last-scene question, and the change vs the previous video. Sunday: add the owner's YouTube Studio screenshot
  (shown in feed, viewed vs swiped away) to the weekly verdict.

## COMMENT-LED EPISODES (owner, 21 Dec 2026 12:08)

From the week after 28 Dec, every new episode comes from the comments. As views grow, read every comment on all
three platforms, collect each "wake up as ___" request and every "that's so true" detail people write, and make that
week's videos from them, the most-asked first. Build the episode from the commenters' own words and lived details, so
people see their comment turned into a video and comment more. Each video still follows the skip lessons (frame-0
curiosity text, change on screen by 2 s, a true-life beat every 3-4 s, end card about 1 s). After each Reel is
posted, tell the owner which comment it answers; he sends the Reel under that comment himself (never a text reply).
Requests so far: dog (done: puppy), cat, giraffe, grandpa (grandma made), vampire (next, real-life comedy).

## Newer rules win

The owner's instructions of 15 Dec 2026 replace older notes, including the older "ifverse-shorts-house-rules" skill,
wherever they differ: do NOT wait for his OK before making a video, do NOT ask him "upload?" or remind him to upload
(the scheduled tasks upload and post), do NOT use the ElevenLabs Luke voice or one single narrator voice (use a voice
per character, below), never repeat Mom fainting, and use at most 5 hashtags on Instagram.
Owner, 15 Dec 2026 11:36-11:43: keep uploading daily until he says stop; very high quality (13:43: no 4K, 1080 HD
everywhere); target US viewers; when views are low, analyze the video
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
Deliverable (owner, 15 Dec 2026 13:43: "no 4K, post 1080 HD"): ONE file, `<key>_1080.mp4`, 1080x1920 H.264 High,
30 fps, -14 LUFS, made by the episode's build script (audio, video1080, final; skip video1440) and copied to the repo
root; it goes to YouTube, Instagram, Facebook and TikTok alike. Keep it under 95 MB (GitHub refuses files over
100 MB). Add a cover JPG (1080x1920). Do not make 4K or 1440p files (tools/master4k.py is not used).
Instagram shows new and little-watched Reels in lower quality and raises it as views grow (Instagram's head said so in
Oct 2024), so a soft Instagram picture is not fixed by re-uploading; never re-upload a live Reel.

## Calendar (post date: "I woke up as ...")

Posted instead (owner, 18 Dec 2026): 18 Superhero, 19 Friend's Phone, 20 Ghost (all made earlier).
Week of 21-27 Dec (owner, 18 Dec 11:52: "7 new videos"; re-ordered by the 19 Dec check: people/role swaps like the hits):
21 my Mom (the owner asked for Mom on the 21st; never Mom fainting) | 22 my little sister | 23 my Dad (Christmas
shopping) | 24 Santa on Christmas Eve (santa/ has kit, sets, script v5, voice, timing; fix the hook board and the ON
STRIKE sign cut at the left at t=1.3) | 25 the new puppy (Christmas morning) | 26 Grandma | 27 my teacher |
28 a penguin | Backlog (objects got no shares): a snowman (snowman/ has script + voice), a Christmas tree, leftovers,
a snowplow. January entries used here (my teacher, Grandma, my little sister, my Dad) get the next new idea instead. |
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
- Instagram (account instagram_perten-bander): INSTAGRAM_GET_IG_MEDIA_INSIGHTS views, reach, ig_reels_avg_watch_time,
  reels_skip_rate, shares, saved. Facebook (account facebook_aport-cavia): FACEBOOK_GET_GRAPH_OBJECT with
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

Share line (15 Dec: shares are what made Girl and Boy big): every caption and YouTube description has one line that
asks people to send the video to a specific friend ("Send this to the friend who'd ..."), placed after the story and
before the hashtags; the Instagram caption still starts with "I woke up as" (the posting task's duplicate check).

Hashtags: the YouTube description ends with "#shorts #iwokeupas #<topic>" plus at most 2 more (the first 3 show above
the title). Instagram takes at most 5 (it rejects more): 2 broad (#funny #animation) and 3 specific (#iwokeupas
#<topic> and one more). Change the hashtag set only as that week's one test.

## Post time (owner, 15 Dec 2026 13:14: "post at 4; if lots of views come, continue; if not, change to 5, then 6")

**18 Dec 2026 (owner): all three platforms together at ONE fixed daily time; keep it while views hold, change it only if they stay low. Now 13:31-13:35 Colombo, the only time Claude can post YouTube (API limit resets 13:30 Colombo). This replaces the 4/5/6/7 AM test below.**


Test the morning slots in Colombo time, one hour apart: 4:00 AM (5:30 PM New York), 5:00 AM (6:30 PM New York),
6:00 AM (7:30 PM New York), 7:00 AM (8:30 PM New York). The test starts with 4:00 AM on 16 Dec.
Rule: keep the current slot while each post's first-24-hour views (Instagram + Facebook; YouTube too when it went up
on time) are at least the median of our earlier posts at 24 hours. When a post falls below, move the next post one
hour later (after 7:00 AM go back to 4:00 AM). Also look at where viewers skip at each slot (Instagram skip rate,
Facebook 3-second views). Write the slot, the numbers and the reason in STATUS.md ("Post time: ...").
Every post goes out at the same time on all three platforms: the posting task runs 4 minutes before the slot, and the
Facebook Reel is scheduled for the slot itself.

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
   use its preview step (540p). Then its video1080 and final steps make the 1080 HD upload file (see "Editing
   standard"). Check stills at many times from `<key>_1080.mp4`, duration, loudness, frames, motion, luma.
   Cover: copy `phone/cover_phone.py`.
8. Save progress often: push the episode's code into `studio/<ep>/` in the repo after the kit, after the episode and
   at the end, so a cut-off run can be continued.

## Quality gate (check every item before creating the posting task)

Owner, 15 Dec 2026: "quality, edit, hook: everything must be right."
0. 19 Dec check (STATUS.md): frame 0 carries a big curiosity/stake text unique to the episode, the premise is said
   within 1.5 s and the change is on screen by 2 s; one "that's SO true" moment viewers send to that person.
1. Hook (viewers decide in the first 1-3 s: on Facebook only 128 of 265 Billionaire viewers stayed 3 s): from frame
   0 the picture MOVES (a camera push or the hero in action, never a still pose), a punchy sound hits at 0.0 s, a big
   2-4 word text hook is readable from frame 0, and the first word is spoken by 0.1 s (no silence at the start;
   Billionaire began at 0.3 s). Frame 0 shows the hero AS the new character in the new world. The first line ends by
   about 2.5 s; a big visual gag by 5 s and another by 9 s; no flash-forward or explaining lines between 3 and 10 s
   (the Billionaire Facebook Reel lost 40% of the rest there).
2. Edit: about 25 shots; a punch zoom on each line's key word; 6-8 impacts; one freeze; one slow-motion replay; whips;
   music sections and SFX; captions never cover a face.
3. Picture and sound: `<key>_1080.mp4` is 1080x1920 H.264 with sound and under 60 s; -14 LUFS (within 1 LU); no black or frozen frames; scenes bright (mean luma about 160+). Look at 12+
   stills spread over the video, including 0.0 s, 2 s, 5 s, 9 s, the freeze, the replay and the end card.
4. Words: the captions match the voice word for word; names and numbers right.
5. Text: title with the funniest consequence (keep the part before " #shorts" short enough to read on a phone),
   description, 11 tags, hashtags (YouTube 3-5, Instagram at most 5), and a cover that reads at thumbnail size.
6. Same edit in both files (21 Dec): after any change to the episode or edit code, re-make the 1080 AND the 1440 file and
   compare them frame by frame (small grey frames, mean difference under 4). Four 1080 files were older than an edit fix.
If an item fails, fix it first. If it cannot be fixed before the post time, still post the best version (a day is
never skipped) and tell the owner exactly what is weaker.

## Posting

1. Copy the final to the repo root as `<key>_1080.mp4`, with `<key>_cover.jpg`. Add a `<key>` entry to the repo's
   `plan.json` with the same fields as the others: yt_file and ig_file (both the raw URL of `<key>_1080.mp4`), cover,
   yt_thumbnail (= cover),
   yt_title ("I Woke Up as a ___… [funniest consequence] 😱 #shorts", under 100 chars), yt_description (2 lines of
   story, then "👇 Comment what I should wake up as next!" and "🔔 Subscribe so you don't miss the next one!", then
   "#shorts #iwokeupas #<topic> #funny #animation"), yt_tags (11 tags incl. "i woke up as a <x>", "i woke up as",
   "ifverse", "funny animation", "stickman animation", "animated shorts", "funny shorts"), yt_publishAt_utc
   (the post time in UTC: 08:05:00Z on the post date), ig_caption (story + "Comment what I should wake up as next! 👇 Follow for more." and AT MOST
   5 hashtags: Instagram rejects more). Commit and push (`git -c push.negotiate=true push`).
2. Create ONE fresh-session scheduled task with create_trigger at 13:31 Colombo on the post date (check that
   derived_state.permission_mode is "auto"): it posts the YouTube Short (public) and the Instagram Reel, then checks all three platforms (VERIFY). Use TEMPLATES.md section A, changing only the key, date,
   post time and caption start.
3. Facebook: schedule the Reel natively right away (no extra task needed): Composio tool FACEBOOK_PUBLISH_PAGE_REEL
   (account facebook_aport-cavia) with page_id 1488719327660200, file_url = the raw GitHub URL of `<key>_1080.mp4`, description = ig_caption,
   NOT scheduled ahead (20 Dec: Reels published by the scheduler got 0 views). The posting task uploads it at post
   time with video_state "PUBLISHED". Save the returned
   video_id as fb_video_id in plan.json.
4. Update STATUS.md, push. Tell the owner 2-3 Tamil lines with SendUserMessage and send the cover with SendUserFile.

## VIEWER-FIRST (owner 22 Dec 21:23: "not what we like - what viewers like, enjoy most, and search our channel for")
Every idea must pass 3 questions before it is made, answered with data (comments, trends, our analytics), not taste:
1. WANT: did viewers ask for it (comments) or are US viewers already watching this topic now (niche search)?
2. ENJOY: is it their own life (relatable US family comedy), does it hold (30-40 s, gag by 3 s, loop ending),
   would they send it to someone ("send this to your sibling") ?
3. COME BACK / SEARCH US: same named hero and family in every episode, numbered parts, the same title shape
   ("I Woke Up as ___"), the series playlist, a pinned comment to the previous part (owner), and a reason to
   follow ("tomorrow I wake up as ___", only once the owner agrees).
Competitor proof (23 Dec): POV 2nd-person transformations and cozy, detailed day-in-the-life animation
are today's outliers (up to 686x their channel median); viewers ask for series/part 2.
Hero name proposal (owner decides): one short American first name used in every episode and the channel text.

## WHAT EVERY DECISION MUST COME FROM (owner 22 Dec 21:33: "everything from full YouTube analysis")
Post time, length, editing, colouring, colour shading, background, thumbnail/first frame, trend, hook, on-screen
text (words, font, colour), voice-over: each one is decided from (a) the competitor hits analysis
(studio/COMPETITORS_23Dec.md), (b) the research files, (c) our own per-platform data - and the source is written
next to the choice in studio/<key>/LESSONS_CHECK.md. No choice "because we like it".
Limit: competitor videos can't be downloaded here; their thumbnails, titles, lengths, numbers and comments can be
read. For their motion/editing/colour, the owner sends screen recordings or screenshots when asked.
