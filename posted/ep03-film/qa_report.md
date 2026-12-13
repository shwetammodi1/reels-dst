# QA report — ep03-film

Automated result: **PASS**

| Check | Result | Detail |
|---|---|---|
| captioned: video codec | PASS | h264 High yuv420p |
| captioned: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| captioned: frame rate | PASS | 30/1 |
| captioned: audio codec | PASS | aac 48000 Hz 2ch |
| captioned: duration 15–60 s (Reels/Shorts) | PASS | 59.20 s |
| captioned: file size | PASS | 58.3 MB |
| clean: video codec | PASS | h264 High yuv420p |
| clean: resolution 1080x1920 (9:16) | PASS | 1080x1920 |
| clean: frame rate | PASS | 30/1 |
| clean: audio codec | PASS | aac 48000 Hz 2ch |
| clean: duration 15–60 s (Reels/Shorts) | PASS | 59.20 s |
| clean: file size | PASS | 105.6 MB |
| Integrated loudness ≈ −14 LUFS (±1.5) | PASS | -14.0 LUFS |
| True peak ≤ −1.0 dBTP | PASS | -1.0 dBFS |
| SRT valid & monotonic | PASS | 32 cues, 0 problems |
| Narration intelligibility (Whisper WER ≤ 12%) | PASS | WER 5.9% |
| Subtitle sync (sentence onsets within 0.4 s) | PASS | max offset 0.29 s over 25 sentences |
| Deliverable: thumbnails/ep03-film_cover_1080x1920.png | PASS | present |
| Deliverable: thumbnails/ep03-film_youtube_1280x720.png | PASS | present |
| Deliverable: scripts/ep03-film_script.md | PASS | present |
| Deliverable: storyboards/ep03-film_storyboard.png | PASS | present |
| Deliverable: social-media-captions/ep03-film_social.md | PASS | present |
| Deliverable: rendered-videos/youtube-shorts/ep03-film_shorts.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/ep03-film_reels.mp4 | PASS | present |
| Deliverable: rendered-videos/instagram-reels/ep03-film_reels_clean.mp4 | PASS | present |
| Deliverable: rendered-videos/linkedin/ep03-film_linkedin.mp4 | PASS | present |

## Human sign-off (required before publishing)

- [ ] Scientific accuracy and terminology reviewed against `scripts/*_script.md` reference table
- [ ] Every number on screen matches a cited source (or is labelled illustrative)
- [ ] Narration listened to end-to-end; pronunciation OK
- [ ] Captions read correctly on a phone; nothing hidden by platform UI
- [ ] Branding approved (replace text wordmark with official logo in `assets/icons/logo.png`)
- [ ] Rights: all assets are original/programmatic or licensed (see `reports/asset-licenses.md`)

## Whisper transcript (for pronunciation review)

> High  in  the  hills  of  Megalaya,  there  is  a  forest  with  one  rule.  Take  nothing,  not  even  a  leaf.  For  centuries,  the  Causi  people  have  protected  it.  But  outside  the  grove,  forests  were  vanishing.  Fire,  firewood,  charcoal,  mining.  So  in  2011,  the  villages  came  together.  They  cut  fire  lines,  burned  less  wood,  and  let  the  trees  return.  Then  the  carbon  was  counted.  Every  verified  tonne  kept  out  of  the  air  became  one  carbon  credit.  More  than  half  a  million  so  far.  Companies  far  away  can  buy  them.  The  right  way,  cut  your  own  emissions  first.  The  money  goes  to  families  and  to  guarding  the  forest.  Critics  say  families  deserve  more.  But  these  trees  now  have  one  more  reason  to  stand.  That  is  the  story  inside  a  carbon  credit.  Want  to  know  more?  Call  DS  Technoverse.
