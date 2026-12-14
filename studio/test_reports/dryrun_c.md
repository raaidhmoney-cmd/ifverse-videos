# Dry-run C (studio setup test)

Date: 2026-12-14, run started 21:46 UTC (Monday) = 15 Dec 03:16 Colombo. Fresh cloud session started by a scheduled
task (container up since 21:46:26 UTC).

Test only: no message or file was sent to anyone, and nothing was posted, uploaded, published, commented on or changed on
YouTube or Instagram (two read-only GET calls, nothing else).

## Summary

| Step | Result |
|---|---|
| 1. `git pull` + `setup_session.sh` | Pull **failed** (detached HEAD); worked after `git switch main`. Setup OK in **2.9 s** |
| 2. `santa/kit_test.py` | Printed "ok" but **`qa/kit_sheet.png` was not written** (no `qa/` folder). After `mkdir -p qa`: 599,241 bytes, 1620 x 1152 px |
| 3. Voice (`vo.py say`, `am_santa`) | **Worked** in **7.9 s**, including the first-time model download |
| 4. Composio, read only | Instagram **OK**; YouTube **403 quotaExceeded** (expected before 13:30 Colombo) |
| 5. Tools | create_trigger, list_triggers, send_later, SendUserMessage, SendUserFile: **all present** (none used) |

## 1. git pull, then setup_session.sh

The session's clone was on a detached HEAD at `0a8bfdf` (the same commit as origin/main; local `main` was 2 commits
behind at `f0182da`). The pull fetched but did not merge:

```
$ git -C /home/claude/ifverse-videos pull
From https://github.com/raaidhmoney-cmd/ifverse-videos
   f0182da..0a8bfdf  main       -> origin/main
You are not currently on a branch.
Please specify which branch you want to merge with.
See git-pull(1) for details.

    git pull <remote> <branch>
(exit code 1)
```

The files were already at the newest commit, so nothing was missing. So that the pull (and the push in step 6) would
work, I ran `git switch main` and pulled again: fast-forward `f0182da..0a8bfdf`, exit code 0.

`bash studio/setup_session.sh`: **2.9 s** (21:48:34 to 21:48:37 UTC), exit code 0. Its whole output (these are the
last lines):

```
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
studio setup ok: skia 144.1
```

Going by file dates, pip installed skia-python 144.1, kokoro-onnx 0.6.1, onnx 1.23.2 and espeakng-loader 0.2.4 during
this run; imageio-ffmpeg 0.6.0, numpy 2.5.3, scipy 1.18.1 and onnxruntime 1.29.0 were already in the image.
`/home/claude/stick` was created with the studio files.

## 2. Santa kit test

```
$ cd /home/claude/stick/santa && python3 kit_test.py
Fontconfig warning: "/usr/share/fontconfig/conf.avail/05-reset-dirs-sample.conf", line 6: unknown element "reset-dirs"
ok
(exit code 0, 1.6 s)
```

**`/home/claude/stick/santa/qa/kit_sheet.png` did NOT exist after this run.** The `santa/qa/` folder is not in git
(git does not keep empty folders), so a fresh session does not have it. skia's `save()` does not raise an error when the
folder is missing (a probe returned `None` and wrote nothing), so the script still prints "ok".

Extra check (not in the instructions): after `mkdir -p /home/claude/stick/santa/qa`, the same command wrote the sheet
in 0.9 s: **599,241 bytes (585 KiB), 1620 x 1152 px, RGBA**. All 10 panels drew (no "FAILED" lines) and look right at a
glance. At t=1.3 two signs run off the left edge: the "2,000,000,000" board in panel 1 and the "ON STRIKE" sign in
panel 4. The PNG was not committed.

## 3. Voice-over

Skill folder: `/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-de35ac236e06/free-voiceover`
(the long ID part may differ in another session, so find it by the folder name `free-voiceover`).

```
$ python3 <that folder>/vo.py say "Ho ho ho, this is a test." --voice am_santa --out /tmp/vo_test
downloading kokoro-v1.0.onnx (one time) ...
downloading voices-v1.0.bin (one time) ...
word timings switched on (kokoro-v1.0-timed.onnx made once)
vo_test.mp3: 2.19 s, 7 words (3.20 words/s), voice am_santa, speed 1.00
vo_test.srt: 2 subtitle cues
(exit code 0)
```

**Worked. 7.9 s in total (21:50:14 to 21:50:22 UTC), including the first-time download** of kokoro-v1.0.onnx
(325.5 MB) and voices-v1.0.bin (28.2 MB) into `/root/.cache/free-voiceover/`, plus building kokoro-v1.0-timed.onnx.
Output: `/tmp/vo_test.mp3` (54,189 bytes, 48 kHz mono, mean -22.4 dB, peak -1.8 dB, so real audio, not silence),
`/tmp/vo_test.srt` (2 cues: "Ho ho ho," / "this is a test.") and `/tmp/vo_test_words.json`.

## 4. Composio (read only)

COMPOSIO_SEARCH_TOOLS (Instagram media list, own YouTube channel) found active connections for both, each marked
`account_selection: required` because several accounts are connected:

- instagram (suggested tool INSTAGRAM_GET_IG_USER_MEDIA): 3 active accounts, all @ifverse_0o0:
  `instagram_nam-bardie` "StickOops Instagram" (default, added 2026-12-14 21:44 UTC), `instagram_unsown-toga`
  "New comedy Instagram" (added 21:33 UTC), `instagram_hamlet-nou` (added 2026-12-12).
- youtube (suggested tool YOUTUBE_LIST_CHANNELS): 2 active accounts: `youtube_frow-patmos` "New comedy channel"
  (default, added 2026-12-14 21:33 UTC; the search did not show which channel it is) and `youtube_lemon-puya`
  "YT account 1" = IFVERSE_0o0 (`UCrkdj430EWdkbA30TrVff8Q`, added 2026-12-12).

COMPOSIO_REMOTE_WORKBENCH, one call per toolkit (the workbench allows one toolkit per call; `proxy_execute` has no
account argument):

Instagram: **OK**

```
proxy_execute('GET', 'https://graph.instagram.com/v21.0/me/media', 'instagram', query_params={'fields': 'id,timestamp', 'limit': '1'})
error: ''
data: [{"id": "18086109176539467", "timestamp": "2026-12-14T08:43:47+0000"}]
```

(The paging link uses IG user `17841462078980410`, the same ID as in PRODUCTION.md.)

YouTube: **403 quotaExceeded**, as expected before 13:30 Colombo (Google's reply was dated 21:49:50 UTC = 03:19 Colombo)

```
proxy_execute('GET', 'https://www.googleapis.com/youtube/v3/channels', 'youtube', query_params={'part': 'id', 'mine': 'true'})
error: API returned status 403: {'code': 403, 'message': 'The request cannot be completed because you have exceeded your <a href="/youtube/data/getting-started#quota">quota</a>.', 'errors': [{'message': 'The request cannot be completed because you have exceeded your <a href="/youtube/data/getting-started#quota">quota</a>.', 'domain': 'youtube.quota', 'reason': 'quotaExceeded'}]}
```

Because of the quota error, this run could not see which channel the default YouTube account belongs to.

## 5. Tools in this session (checked, not used)

| Tool | Present? |
|---|---|
| create_trigger | yes (`mcp__claude-code-remote__create_trigger`) |
| list_triggers | yes (`mcp__claude-code-remote__list_triggers`) |
| send_later | yes (`mcp__claude-code-remote__send_later`) |
| SendUserMessage | yes |
| SendUserFile | yes |

update_trigger, delete_trigger, fire_trigger and PushNotification were also present. add_repo was not (not needed).

## To fix before a real run

1. **Detached HEAD.** In a fresh scheduled session `git pull` fails, and a plain `git push` would fail the same way
   ("not currently on a branch"). Start with
   `git -C /home/claude/ifverse-videos switch main && git -C /home/claude/ifverse-videos pull`
   (in PRODUCTION.md and in the task prompts).
2. **Missing `qa/` folders.** kit_test.py says "ok" but writes nothing in a fresh session. Create the folder in the
   script (`os.makedirs(..., exist_ok=True)`) or in setup_session.sh, and check that the file exists after saving.
3. **Which YouTube account?** The default YouTube connection is "New comedy channel" (`youtube_frow-patmos`), not
   the account shown as IFVERSE_0o0 (`youtube_lemon-puya`). Since `proxy_execute` cannot choose an account, check
   which channel the default one is (channels `mine=true` after the quota resets at 13:30 Colombo) before the upload
   run, or make the IFVERSE account the default.

This file was committed from the session's clone, on `main`. Nothing else was changed in the repo.
