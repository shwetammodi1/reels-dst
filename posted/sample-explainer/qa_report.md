# QA report — sample-explainer

Automated result: **PASS**

| Check | Result | Detail |
|---|---|---|
| captioned: video codec | PASS | h264 High yuv420p |
| captioned: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| captioned: frame rate | PASS | 30/1 |
| captioned: audio codec | PASS | aac 48000 Hz 2ch |
| captioned: duration 15–60 s (Reels/Shorts) | PASS | 47.59 s |
| captioned: file size | PASS | 3.6 MB |
| clean: video codec | PASS | h264 High yuv420p |
| clean: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| clean: frame rate | PASS | 30/1 |
| clean: audio codec | PASS | aac 48000 Hz 2ch |
| clean: duration 15–60 s (Reels/Shorts) | PASS | 47.59 s |
| clean: file size | PASS | 4.0 MB |
| Integrated loudness ≈ −14 LUFS (±1.5) | PASS | -14.1 LUFS |
| True peak ≤ −1.0 dBTP | PASS | -1.5 dBFS |
| SRT valid & monotonic | PASS | 26 cues, 0 problems |
| Narration intelligibility (Whisper WER ≤ 12%) | PASS | WER 3.4% |
| Subtitle sync (sentence onsets within 0.4 s) | PASS | max offset 0.24 s over 20 sentences |
| Deliverable: thumbnails/sample-explainer_cover_1080x1920.png | PASS | present |
| Deliverable: thumbnails/sample-explainer_youtube_1280x720.png | PASS | present |
| Deliverable: scripts/sample-explainer_script.md | PASS | present |
| Deliverable: storyboards/sample-explainer_storyboard.png | PASS | present |
| Deliverable: social-media-captions/sample-explainer_social.md | PASS | present |
| Deliverable: rendered-videos/youtube-shorts/sample-explainer_shorts.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/sample-explainer_reels.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/sample-explainer_reels_captioned.mp4 | PASS | present |
| Deliverable: rendered-videos/linkedin/sample-explainer_linkedin.mp4 | PASS | present |

## Human sign-off (required before publishing)

- [ ] Scientific accuracy and terminology reviewed against `scripts/*_script.md` reference table
- [ ] Every number on screen matches a cited source (or is labelled illustrative)
- [ ] Narration listened to end-to-end; pronunciation OK
- [ ] Captions read correctly on a phone; nothing hidden by platform UI
- [ ] Branding approved (replace text wordmark with official logo in `assets/icons/logo.png`)
- [ ] Rights: all assets are original/programmatic or licensed (see `reports/asset-licenses.md`)

## Whisper transcript (for pronunciation review)

> Carbon  credits  offsets  net  zero.  Everyone  talks  about  them.  Let's  decode  them.  One  carbon  credit  equals  one  ton  of  CO2,  cut  or  removed  from  the  air.  It  comes  from  real  projects,  solar,  forests,  methane  capture,  and  cook  stoves.  Projects  earn  credits.  But  credits  aren't  automatic.  An  independent  auditor  checks  the  numbers.  A  registry  records  each  one.  Only  then  is  a  credit  issued.  Programs  like  Vera,  gold  standard,  and  the  UN's  new  Paris  Agreement  mechanism  issue  them.  Once  used,  a  credit  is  retired.  Never  resold.  But  here's  the  catch.  Do  credits  replace  cutting  emissions?  No.  Reduce  first.  Use  credits  only  for  what's  left.  Need  help  with  carbon  credits  or  corsia?  Call  DS  Technoverse.
