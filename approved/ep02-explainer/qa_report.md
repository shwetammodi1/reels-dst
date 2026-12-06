# QA report — ep02-explainer

Automated result: **PASS**

| Check | Result | Detail |
|---|---|---|
| captioned: video codec | PASS | h264 High yuv420p |
| captioned: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| captioned: frame rate | PASS | 30/1 |
| captioned: audio codec | PASS | aac 48000 Hz 2ch |
| captioned: duration 15–60 s (Reels/Shorts) | PASS | 46.05 s |
| captioned: file size | PASS | 3.1 MB |
| clean: video codec | PASS | h264 High yuv420p |
| clean: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| clean: frame rate | PASS | 30/1 |
| clean: audio codec | PASS | aac 48000 Hz 2ch |
| clean: duration 15–60 s (Reels/Shorts) | PASS | 46.05 s |
| clean: file size | PASS | 3.5 MB |
| Integrated loudness ≈ −14 LUFS (±1.5) | PASS | -14.3 LUFS |
| True peak ≤ −1.0 dBTP | PASS | -1.4 dBFS |
| SRT valid & monotonic | PASS | 24 cues, 0 problems |
| Narration intelligibility (Whisper WER ≤ 12%) | PASS | WER 6.7% |
| Subtitle sync (sentence onsets within 0.4 s) | PASS | max offset 0.15 s over 18 sentences |
| Deliverable: thumbnails/ep02-explainer_cover_1080x1920.png | PASS | present |
| Deliverable: thumbnails/ep02-explainer_youtube_1280x720.png | PASS | present |
| Deliverable: scripts/ep02-explainer_script.md | PASS | present |
| Deliverable: storyboards/ep02-explainer_storyboard.png | PASS | present |
| Deliverable: social-media-captions/ep02-explainer_social.md | PASS | present |
| Deliverable: rendered-videos/youtube-shorts/ep02-explainer_shorts.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/ep02-explainer_reels.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/ep02-explainer_reels_captioned.mp4 | PASS | present |
| Deliverable: rendered-videos/linkedin/ep02-explainer_linkedin.mp4 | PASS | present |

## Human sign-off (required before publishing)

- [ ] Scientific accuracy and terminology reviewed against `scripts/*_script.md` reference table
- [ ] Every number on screen matches a cited source (or is labelled illustrative)
- [ ] Narration listened to end-to-end; pronunciation OK
- [ ] Captions read correctly on a phone; nothing hidden by platform UI
- [ ] Branding approved (replace text wordmark with official logo in `assets/icons/logo.png`)
- [ ] Rights: all assets are original/programmatic or licensed (see `reports/asset-licenses.md`)

## Whisper transcript (for pronunciation review)

> One  credit,  one  ton,  but  one  ton  of  what?  Let's  decode  it.  The  unit  is  one  ton  of  CO2  equivalent.  It  puts  every  greenhouse  gas  on  one  scale,  and  a  ton  of  CO2  is  a  lot  of  gas.  At  room  temperature,  it  fills  about  550  cubic  meters,  a  cube  more  than  eight  meters  wide.  But  other  gases  trap  more  heat.  One  ton  of  methane  counts  as  28  tons  of  CO2,  nitrous  oxide,  265.  So  capture  one  ton  of  methane  at  a  landfill,  multiply  by  28.  That's  about  28  credits.  And  every  ton  is  measured  against  a  baseline.  What  would  have  happened  without  the  project?  The  verified  difference  becomes  credits.  Questions  about  carbon  credits  or  corsia.  Call  DS  Technoverse.
