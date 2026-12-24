# Next week (28 Dec - 3 Jan), 19:01 Colombo, from comments + confirmed strategy (owner 22 Dec 11:04)
Every episode: read LESSONS.md first; pass the RULES + SKIP-CAUSE CHECKLIST in studio/<key>/LESSONS_CHECK.md.
| date | episode | from | real-life core |
|---|---|---|---|
| 28 Dec | Vampire | IG comment (Ghost) | real-life comedy: no sun at school, garlic dinner, no mirror selfie |
| 29 Dec | Girl Part 2 | our best hit + comments (no pockets, lipstick on bottle) | new jokes only |
| 30 Dec | Giraffe | IG comment, 2 likes ("coming soon" promised 13 Dec) | doors, ceilings, shirts, the school bus |
| 31 Dec | Cat Part 2 | 2 comments | new story, New Year's Eve |
| 1 Jan | a TV | YT comment (TV / console), no real brands | the family stares at you, remote fights |
| 2 Jan | Boy Part 2 | IG hit 34.8K + "that's how we live" | new jokes only |
| 3 Jan | top new request of this week | daily analysis picks | - |
Re-check before each make: new comments (COMMENT_REQUESTS.md) can move an episode up.

## EXTRA (owner 22 Dec 11:38, replaces the 11:35 idea): under 2 min, 3D backgrounds + 2D stickman, top-grade edit
Inspired by the trend of "video games in real life" (a 63M-view video, 17 Dec). OURS: "I Woke Up Inside a Video Game".
ORIGINAL only: no real game characters, hats, logos, tracks, sounds or names (no plumber, no kart look-alike of a real
game), no real YouTuber. Generic game logic, real-life comedy:
- wakes up with a health bar and "PRESS START" over the bed; Mom is an NPC who repeats one line
- breakfast = collect 3 coins; brushing teeth = a quick-time button prompt
- school bus = an original kart race on a 3D track (perspective road, depth, camera swoop)
- falls in a hole -> respawns at the start ("checkpoint: the bathroom")
- the teacher is the final boss; the homework is a loading screen at 99%
- last scene: "GAME OVER?" -> Mom hugs him, extra life; comment question on that scene
Format: 9:16, <= 1:59, YouTube 1440x2560 / IG+FB 1080x1920. 3D-look sets built in code (perspective, depth, parallax,
camera moves), 2D stickman on top. Test one scene first and send the owner a still + 5 s clip before the full make.

Owner 22 Dec 11:44-11:45: must feel like REALLY going inside each game world - high-quality 3D backgrounds
(MrBeast-level look), 2D stickman on top. Make it NEXT WEEK, not now. Script approved direction: 5 levels
(kart school run, lunch team shooter, block-built volcano, impostor at dinner, bedtime shrinking zone).
Tool found: Blender python module works here (pip install --break-system-packages bpy -> 5.3.1, CPU Cycles).
Plan: build each world in Blender (lighting, depth of field, real materials), render camera moves as plates,
composite the stickman layers in our engine. 2 CPU cores: render plates in chunks; test one world first.
Owner 22 Dec 11:48: add a hill-climb driving world (the genre only: physics jeep on steep hills, fuel gauge, coins,
flip = crash). Plan: Level 1 school run becomes the hill climb (school is at the top of a crazy hill; fuel gauge
= Dad's gas money; flips at the top). No real game's name, driver, vehicle or art. Owner will send reference
screenshots if asked - use them for mood/colour only, never copy their art.
Owner 22 Dec 11:49: 6 game worlds, each must FEEL like really being inside that kind of game. Owner sends 2-3
reference screenshots per world when asked (mood, colour, camera only; never copy art, characters, logos, HUD).
6 levels, ~16 s each, total <= 1:59: 1 hill climb (school run), 2 kart race (rest of the way), 3 team shooter
(lunch), 4 block building (science fair), 5 impostor (dinner, last cookie), 6 shrinking zone (bedtime) + ending.

## From the competitor analysis (23 Dec, studio/COMPETITORS_23Dec.md)
- Test A on 2 of the 7 Shorts: title + first line "POV: You woke up as ___" (2nd person), the rest keep "I Woke Up as".
- Every home set gets warmer, detailed backgrounds (food, lights, objects) like the cozy day-in-life hits.

## FINAL 7 + 1 (proposed to owner 23 Dec 19:35; built from research + comments)
| date | title (YT) | frame 0 / gag by 3 s | share line |
| 28 Dec | I Woke Up as a Giraffe… Every Door Hates Me 😭 | head bursts through the bedroom ceiling, Mom screams | send to your tallest friend |
| 29 Dec | I Woke Up as a Goldfish… 3-Second Memory 🐟 | forgets mid-sentence; ending loops to frame 0 | send to your forgetful friend |
| 30 Dec | I Woke Up as a Vampire… School Starts at 7 AM ☀️ | sun hits him at the bus stop - he sizzles | send to your friend who hates mornings |
| 31 Dec | POV: You Woke Up as Your Cat… Mom's Allergic 🐱 | you push Mom's coffee off the table at 2 s | send to a cat owner |
| 1 Jan | POV: You Woke Up as the Family TV 📺 | the whole family stares into you, remote war | send to whoever hogs the remote |
| 2 Jan | I Woke Up as a Girl Again… The Bathroom Line 😩 | 6 people banging on the bathroom door | send to your sister |
| 3 Jan | I Woke Up as a Boy Again… Ready in 5 Minutes ⏱️ | alarm 7:55, bus 8:00, cut to him already dressed | send to your brother |
| extra | I Woke Up Inside a Video Game (6 worlds, <2 min, 3D backgrounds) | "PRESS START" over the bed, health bar | send to your gamer friend |

## STYLE CHOSEN (owner 23 Dec 20:15): the Kaz Studio "stick-figure" engine look - big white head, bold outline,
bright detailed cartoon world, depth blur, sun rays, warm grade (test images: Giant at sea v2, Pirate Captain v2).
Engine: /tmp/kaz_plugin/skills/stick-figure/engine (from Kaz-Studio-Free.zip), kit at /home/claude/kazkit,
test shots in studio/style/kaz_shots_test.js. Improve a little more per owner. Old IFVERSE engine retired.
## 7 + 1 (proposed 23 Dec 20:16, research-based)
1 Giant | 2 Principal | 3 British Accent | 4 Giraffe | 5 President (fictional) | 6 My Dog Woke Up as a Human | 7 Vampire
+ 2-min: I Woke Up Inside a Video Game (6 worlds)

## RESEARCH FRAME FOR 24 DEC (owner 23 Dec 21:57) - no idea is final before the data
1. HOOK: which first frame / first line makes people stop (not swipe)? (competitor outliers' first 2 s + titles; our viewed-vs-swiped)
2. STORY: which story shape keeps them watching longest? (length vs views, our retention curves, comment themes)
3. ENDING: which endings bring shares, comments, subscribers? (comment/like ratios, part-2 requests, our shares/subs per post)
Verify every number (API reset is no guarantee: check errors, counts, missing videos). Goal: a REPEATABLE formula, not one hit.
PRINCIPLE (owner 23 Dec 21:58): Guess -> Research -> Verify -> Test -> Improve -> Repeat.
Separate evidence per part: Hook = swipe-stop; Story = retention / avg % viewed; Ending = shares, comments, subs.
NEVER fill a missing metric by guessing: competitors' retention, avg % viewed, swipe rate and shares are private -
for them use only public signals (views/day vs channel median, likes, comments, comment themes, title, length,
first frame) and label them as proxies. Our own private metrics come from our analytics only.
Scale production (7 Shorts + 2-min) only after the system exists.
STYLE ADD (owner 23 Dec 23:14, 4 reference frames of a soft stick-figure reel): every PLACE/TIME gets its own colour
mood - dusk = purple sky + peach glow; night = navy, moon, stars, rain; day = warm golden; interior = warm lamp.
Plus: blush cheeks, wood/sand texture, weather FX, soft glow on faces. Helpers: moodTint/rain/moon/blush in
studio/style/kaz_shots_test.js. Quality must be ABOVE the reference.
STYLE DIRECTION (owner 23 Dec 23:19: "improve more, make it next week"): REAL 3D BACKGROUNDS (Kaz 3D studio, three.js r160,
free, /home/claude/k3d, render --stills --size 1080x1920 with CHROME=/usr/bin/google-chrome) + 2D stick characters
drawn on top (Kaz stick-figure engine, background loaded as web/bg3d.jpg). First test: night street + vampire
(studio/style/3d/night_street_shots.js). To improve before production: brighter sets, nicer houses/props, colour mood
per place, rim light on characters from the 3D lights, character-scale vs set, weather. Build sets once, reuse.

## MAIN VISUAL DIRECTION (owner 24 Dec 01:05, reference video 65 s, strip in studio/style/ref/)
Reference = 2D stick characters (hats, outfits, expressive faces) placed in photoreal/3D landscapes (railway, canyon,
cliffs) with dynamic camera: extreme low angles, wide lens, fast push-ins and flying moves, bright saturated grade,
word captions. OUR TARGET: same format but clearly ABOVE it - our own clean 2D character design, sharper and more
cinematic 3D backgrounds, smooth camera moves, richer colour grading. Never settle at the reference level.
Used for Saturday's research/production planning (26 Dec).
CAPTIONS (owner 24 Dec 01:05: "put captions where the reference has them"): 1-2 words at a time, centred, at ~70% of the
frame height (lower-middle, under the face, above the feet), white bold lowercase with a dark outline, no box.
Never cover a face; move up a little only if a face is there.

## COMPETITOR BENCHMARK (24 Dec 01:25, owner sent "The Scientist's Insane Time Test", 40 s)
Measured (ffmpeg), not guessed:
- 1080x1920, 30 fps, 4 Mbps, 40.05 s. Audio mean -16.8 dB, peak -2.8 dB (loud, punchy).
- Hard location cuts: only 3 (7.4 s, 23.7 s, 35.9 s). Everything else = ONE continuous 3D camera that never stops: fly-through, extreme low angle up a tower, top-down fall POV, dutch tilt, fast push-in, orbit.
- Places per 40 s: 4-5 (tower/park, interior with round windows, support-group room, blueprint insert, golden-hour street). Each place has its own colour: blue sky + orange steel, warm rainbow interior, golden sunset at the end.
- Characters: round white heads, simple faces, outfits/hats/glasses/props; 3D world, flat characters with soft shadow.
- Explanation shown as an in-world BLUEPRINT insert (no text card).
- Captions: one word, white bold with dark outline, ~70% height, case as spoken.
OUR TARGET (beat it, measured per episode in LESSONS_CHECK.md):
1. Camera never static > 1.0 s; at least 8 distinct camera moves; first move inside 0.3 s.
2. 4+ places, each with its own colour mood; ending in a warmer/golden grade.
3. One in-world explainer insert (blueprint / screen / sign).
4. Audio mean -16 to -14 dB, no clipping; SFX on every impact.
5. 1440p master (they are 1080p) at higher bitrate.

## 7 SHORTS v2 (24 Dec 15:25, all "I Woke Up as", standalone, 30-45 s; final data check 25 Dec)
1. I woke up as... YOU pick (giant / giraffe / vampire, comment 1-2-3)  [pick-one: top likes+comments]
2. I woke up as a Giant  [style test]
3. I woke up as the Wi-Fi Router (family fights over me, Dad "fixes" me; twist: unplugged)  [dad/family skit]
4. I woke up as the Last Pizza Slice (sibling war; twist: dog)  [family skit + twist]
5. I woke up as Mom's Cookie Jar (hero guards it; twist: she saved them for him)  [emotional twist, share]
6. I woke up as the New Year's Countdown (Dec 31; Dad sleeps at 11:59)  [seasonal POV]
7. I woke up as Dad's Game Controller (bridge to the 2-min video)  [family + game]
Big: I Woke Up Inside a Video Game (2 min, 6 original worlds). APPROVED.
