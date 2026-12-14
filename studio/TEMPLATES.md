# Prompt templates for the posting tasks (replace <KEY>, <TITLE_START>, <CAPTION_START>, <POST_DATE>)

## A. YouTube upload (create_trigger, run once at max(now + 15 min, 13:45 Colombo))

You post for the owner of the IFVERSE_0o0 channel (YouTube channel UCrkdj430EWdkbA30TrVff8Q; Instagram @ifverse_0o0). The owner gave full permission to upload and schedule these Shorts with title, description, tags and thumbnail, and he may be asleep, so do everything yourself without asking. He does NOT want comment replies: never post, reply to or delete any comment. Never upload the same video twice.
Task: upload the "<KEY>" Short to YouTube as PRIVATE and schedule it with publishAt.
Plan file: in COMPOSIO_REMOTE_WORKBENCH download https://raw.githubusercontent.com/raaidhmoney-cmd/ifverse-videos/main/plan.json and take the "<KEY>" entry: yt_file (1440p MP4 URL), yt_title, yt_description, yt_tags, yt_publishAt_utc, yt_thumbnail (cover JPG URL).
Use Composio (COMPOSIO_SEARCH_TOOLS first; the YouTube connection is active). For raw API calls use proxy_execute(method, url, 'youtube', query_params=..., body=...) in the workbench.
0) Confirm the connected channel is UCrkdj430EWdkbA30TrVff8Q (GET channels?part=id,snippet&mine=true). If not, stop and tell the owner.
1) If any call answers quotaExceeded, stop, tell the owner, and use send_later to try again in 60 minutes (checking the uploads first).
2) List playlistItems of UUrkdj430EWdkbA30TrVff8Q (part snippet,status, maxResults 10). If a video titled like yt_title already exists, do not upload again; only check its settings. Reuse the newest video's categoryId. selfDeclaredMadeForKids is always false.
3) Download yt_file to a local file, upload_local_file(path) to get an s3key, read YOUTUBE_UPLOAD_VIDEO's schema with COMPOSIO_GET_TOOL_SCHEMAS, then upload as private with yt_title, yt_description, yt_tags and the categoryId.
4) PUT https://www.googleapis.com/youtube/v3/videos?part=snippet,status with body {"id": ID, "snippet": {"title", "description", "tags", "categoryId", "defaultLanguage": "en-US", "defaultAudioLanguage": "en-US"}, "status": {"privacyStatus": "private", "publishAt": yt_publishAt_utc, "selfDeclaredMadeForKids": false}}.
5) Set yt_thumbnail as the custom thumbnail (Composio YouTube thumbnail tool, or POST the JPG to thumbnails.set). If YouTube refuses, skip it and mention it.
6) Add the video to the playlist "I Woke Up As… | IFVERSE Series" (playlists?mine=true; never create a second playlist) if not already there.
7) Re-read the video (part status,snippet): publishAt set, uploadStatus not rejected or failed.
8) Tell the owner with SendUserMessage in short Tamil: the link and when it goes live (<POST_DATE> 7:00 AM Colombo). If something failed, say exactly what.

## B. Instagram Reel (create_trigger, run once at 06:56 Colombo on <POST_DATE>)

You post for the owner of the IFVERSE_0o0 channel (Instagram @ifverse_0o0, IG user id 17841462078980410; YouTube channel UCrkdj430EWdkbA30TrVff8Q). The owner gave full permission for these posts and may be asleep, so do everything yourself without asking. He does NOT want comment replies: never post, reply to or delete any comment.
Task: post the "<KEY>" Instagram Reel now (07:00 Colombo = 8:30 PM New York). The Facebook Reel was already scheduled
on Facebook by the production run; do nothing for Facebook.
Use Composio: COMPOSIO_SEARCH_TOOLS once, then COMPOSIO_REMOTE_WORKBENCH with proxy_execute(method, url, 'instagram', query_params=..., body=...). Pass body= for every POST.
1. GET https://graph.instagram.com/v21.0/me/media with fields=id,caption,timestamp,media_product_type,permalink and limit=5. If a Reel whose caption starts with "<CAPTION_START>" already exists, stop: it is already posted. Never publish twice.
2. Download https://raw.githubusercontent.com/raaidhmoney-cmd/ifverse-videos/main/plan.json and take <KEY>.ig_file, <KEY>.cover and <KEY>.ig_caption.
3. POST https://graph.instagram.com/v21.0/me/media with body {"media_type": "REELS", "video_url": ig_file, "cover_url": cover, "caption": ig_caption, "share_to_feed": "true"}. Poll GET /{container_id}?fields=status_code every 10 s (up to 5 minutes) until FINISHED, then POST /me/media_publish with body {"creation_id": container_id} once.
4. GET the new media with fields=permalink,media_product_type.
5. Check with the YouTube tools that the "<TITLE_START>" Short is public now; report only, change nothing.
6. TikTok (the owner posts it himself; there is no TikTok connection): run git -C /home/claude/ifverse-videos pull, then send
   the owner /home/claude/ifverse-videos/<KEY>_1080.mp4 with SendUserFile (display attach) and give him the ig_caption to paste.
7. Tell the owner with SendUserMessage in 2-3 short lines of Tamil with both links, plus one line: "TikTok-க்கு: இந்த video-வை
   TikTok-ல upload பண்ணி இந்த caption-ஐ paste பண்ணுங்க". If something failed, say exactly what.
