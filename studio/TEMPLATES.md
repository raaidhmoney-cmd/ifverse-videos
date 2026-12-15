# Posting task template (replace <KEY>, <POST_DATE>, <POST_TIME>, <CAPTION_START>)

Create it with create_trigger, run once 4 minutes before the post time (by default 06:56 Colombo on the post date; <POST_TIME> is then "7:00 AM Colombo = 8:30 PM New York"). The Facebook Reel is scheduled by the production run itself (PRODUCTION.md, Posting step 3).

## A. YouTube Short + Instagram Reel + TikTok file (one task)

You post for the owner of the IFVERSE_0o0 channel. On 15 Dec 2026 he gave full permission for these posts and may be asleep, so do everything yourself without asking. Never post, reply to or delete comments. Never post anything twice.

ACCOUNTS (important): the owner connected another project's accounts in Composio and they are now the DEFAULT ones. Never use proxy_execute. Always pass the account id with run_composio_tool(..., account=...) in COMPOSIO_REMOTE_WORKBENCH (or "account" in COMPOSIO_MULTI_EXECUTE_TOOL): YouTube = 'youtube_lemon-puya' (channel UCrkdj430EWdkbA30TrVff8Q, IFVERSE_0o0); Instagram = 'instagram_hamlet-nou' (@ifverse_0o0). If an id is missing, use the connection whose channel/username is IFVERSE (ifverse_0o0); never stickoops_0o0 or "New comedy channel".

Task (<POST_DATE> <POST_TIME>): post the "<KEY>" episode as a YouTube Short and an Instagram Reel. (The Facebook Reel is already scheduled on Facebook itself; do nothing for Facebook.)
Plan file: download https://raw.githubusercontent.com/raaidhmoney-cmd/ifverse-videos/main/plan.json in the workbench and take the "<KEY>" entry.

A. Instagram: run_composio_tool('INSTAGRAM_GET_IG_USER_MEDIA', {'ig_user_id': 'me', 'limit': 5, 'fields': 'id,caption,timestamp,permalink'}, account='instagram_hamlet-nou'). If a post whose caption starts with "<CAPTION_START>" exists, skip to B. Otherwise run_composio_tool('INSTAGRAM_POST_IG_USER_MEDIA', {'ig_user_id': 'me', 'video_url': ig_file, 'cover_url': cover, 'caption': ig_caption, 'media_type': 'REELS', 'share_to_feed': True}, account='instagram_hamlet-nou'), then run_composio_tool('INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH', {'ig_user_id': 'me', 'creation_id': <id>, 'max_wait_seconds': 180}, account='instagram_hamlet-nou'), then INSTAGRAM_GET_IG_MEDIA (fields permalink) for the link.
B. YouTube: run_composio_tool('YOUTUBE_LIST_PLAYLIST_ITEMS', {'playlistId': 'UUrkdj430EWdkbA30TrVff8Q', 'part': 'snippet,status', 'maxResults': 10}, account='youtube_lemon-puya') and find the video titled like yt_title. If it is there and PRIVATE (the pre-upload task put it there the day before, right after YouTube's daily limit reset), make it public: run_composio_tool('YOUTUBE_UPDATE_VIDEO', {'video_id': <id>, 'privacy_status': 'public'}, account='youtube_lemon-puya'), then list again and check it says public. If it is there and already public, just get its link. Only if it is not there at all: read the newest upload's categoryId with YOUTUBE_GET_VIDEO_DETAILS_BATCH (same account; use '23' if unknown), download yt_file (the YouTube master MP4: 4K HEVC from 19 Dec on) to a local file, upload_local_file(path) for an s3key, then run_composio_tool('YOUTUBE_UPLOAD_VIDEO', {'title': yt_title, 'description': yt_description, 'tags': yt_tags, 'categoryId': <id>, 'privacyStatus': 'public', 'videoFilePath': {'name': '<KEY>.mp4', 'mimetype': 'video/mp4', 's3key': <s3key>}}, account='youtube_lemon-puya'), then YOUTUBE_UPDATE_THUMBNAIL {'videoId': <id>, 'thumbnailUrl': yt_thumbnail} (skip if YouTube refuses) and add it to the playlist "I Woke Up As… | IFVERSE Series" (YOUTUBE_LIST_USER_PLAYLISTS then YOUTUBE_ADD_VIDEO_TO_PLAYLIST; never create a playlist). Same account for every call.
C. TikTok (the owner posts it himself): send him /home/claude/ifverse-videos/<KEY>_1080.mp4 with SendUserFile (display attach; the session's clone already has the file; if it is missing, run git -C /home/claude/ifverse-videos fetch origin main and git -C /home/claude/ifverse-videos checkout origin/main -- <KEY>_1080.mp4) and give him ig_caption to paste.
QUOTA: if any YouTube call answers quotaExceeded (403), never retry in a loop: finish A, C and D, then call send_later for 13:36 Colombo today (YouTube's daily limit resets at 13:30 Colombo) with the message "Retry step B (YouTube) of this posting task now: list the uploads first; make the private video public, or upload only if it is not there at all; then tell the owner the YouTube link.", and tell the owner in one Tamil line that the YouTube Short goes up at 1:36 PM because of YouTube's daily limit.
D. Tell the owner with SendUserMessage in 2-3 short Tamil lines with the Instagram and YouTube links and one line "TikTok-க்கு: இந்த video-வை TikTok-ல upload பண்ணி இந்த caption-ஐ paste பண்ணுங்க". If something failed, say exactly what.


## P. YouTube pre-upload (one task per episode, the day before the post date at 13:41 Colombo)

YouTube's daily upload limit resets at 13:30 Colombo and is often used up by the next morning, so the Short is uploaded
PRIVATE right after the reset and the posting task (A, step B) only makes it public at the post time.

You prepare tomorrow's YouTube Short for the owner of the IFVERSE_0o0 channel (full permission given on 15 Dec 2026;
he may be asleep, so do not ask). Never post, reply to or delete comments. Never upload anything twice. Upload as
PRIVATE only: never make it public, never change any other video.

ACCOUNTS (important): Composio also holds another person's accounts and they are the DEFAULT ones. Never use
proxy_execute. Pass account='youtube_lemon-puya' (channel UCrkdj430EWdkbA30TrVff8Q, IFVERSE_0o0) to every
run_composio_tool call in COMPOSIO_REMOTE_WORKBENCH; never "New comedy channel".

Plan file: download https://raw.githubusercontent.com/raaidhmoney-cmd/ifverse-videos/main/plan.json in the workbench
and take the "<KEY>" entry.
1. run_composio_tool('YOUTUBE_LIST_PLAYLIST_ITEMS', {'playlistId': 'UUrkdj430EWdkbA30TrVff8Q', 'part': 'snippet,status', 'maxResults': 10}, account='youtube_lemon-puya'). If a video titled like yt_title is already there (private or public), stop: nothing to do.
2. Otherwise: categoryId of the newest upload (YOUTUBE_GET_VIDEO_DETAILS_BATCH, same account; '23' if unknown), download yt_file to a local file, upload_local_file(path) for an s3key, run_composio_tool('YOUTUBE_UPLOAD_VIDEO', {'title': yt_title, 'description': yt_description, 'tags': yt_tags, 'categoryId': <id>, 'privacyStatus': 'private', 'videoFilePath': {'name': '<KEY>.mp4', 'mimetype': 'video/mp4', 's3key': <s3key>}}, account='youtube_lemon-puya'). Never re-run the upload after a timeout or error: list the uploads instead. Then YOUTUBE_UPDATE_THUMBNAIL {'videoId': <id>, 'thumbnailUrl': yt_thumbnail} (skip if refused) and add it to the playlist "I Woke Up As… | IFVERSE Series" (YOUTUBE_LIST_USER_PLAYLISTS then YOUTUBE_ADD_VIDEO_TO_PLAYLIST; never create a playlist).
3. If YouTube answers quotaExceeded, call send_later for 30 minutes later with "Retry the YouTube pre-upload (step 1 and 2) now", at most 3 times in all; after the third failure tell the owner in one Tamil line that tomorrow's YouTube upload happens at the post time instead.
4. Send no message when it worked (the posting task tells the owner tomorrow).
