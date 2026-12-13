# reels-dst: approved reels for posting

DS Technoverse, *Carbon Credits, Explained*. Every video in `approved/` is approved and ready to post.
The video studio adds new reels here automatically after they are made.

## Rules for the posting job
1. Post from `approved/` only.
   Post every reel to these three Buffer channels, and no others (owner's decision, 14 Dec 2026; no Facebook):
   - Instagram `dstechnoverse`: `6b1ee85cce80d47a49a1197a`, with `caption_instagram.txt`
   - Instagram `corsiacarboncredit`: `6b1ee6fbce80d47a49a0f6a4`, with `caption_instagram.txt`
   - LinkedIn page DSTECHNOVERSE: `6b1153368541f09ecb2e6ffc`, with `caption_linkedin.txt`
2. Each reel is one folder, `approved/<id>/`:
   - `video.mp4`: the file to post. 1080×1920, H.264/AAC, under 60 s.
   - `cover.png`: 1080×1920 cover image. `thumbnail_youtube.png`: 1280×720.
   - `caption_instagram.txt`, `caption_facebook.txt`, `caption_youtube.txt`, `caption_linkedin.txt`: post text with hashtags.
   - `captions.srt`: subtitles (optional upload).
   - `post.json`: metadata (`id`, `title`, `youtube_title`, `status`, `platforms`, `hashtags`).
   - `script.md`, `qa_report.md`: script with sources, and the automated quality check.
3. Once all three channels have the reel, move the folder to `posted/<id>/`. In `post.json`, set `"status": "posted"`, `"posted_at"` and the post URLs. Update `queue.json` to match, then commit and push.
4. If a post fails, leave the folder in `approved/` and add an `"error"` field to `post.json`.

`queue.json` lists every reel and its status: `approved`, then `posted`.

Contact: +91 80857 78977 · dstechnoverse@gmail.com · dstechnoverse.com · corsiacarboncredit.in
