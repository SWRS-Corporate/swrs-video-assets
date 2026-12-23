# SWRS client explainer videos (Dec 23, 2026)

Three client-facing videos about the liquidation engine. One topic each. Built from the Client Portal help page (swrsportal.com/HelpDebtorEntry.aspx), the practice placement grid, the enhanced Medical template, live Impala templates and the get.swrecovery.com/unigas options page. All on-screen data is sample data.

| Video | Length | Topic |
|---|---|---|
| `videos/SWRS_New_Debtor_Entry_Enhancements.mp4` | 3:53 | Six enhanced placement templates, why more columns, practice forms, Upload New Debtors, Update Current Debtors, details become trusted notices, liquidation engine |
| `videos/SWRS_How_We_Build_Custom_Notifications.mp4` | 2:39 | Placement column, named custom field, Impala template with merge fields, preview test, before and after notice |
| `videos/SWRS_Payment_Links_and_One_Tap_Requests.mp4` | 3:19 | Account payment link, branded options page, "I already paid" and "Send me my bill" loops, proprietary tools at no charge |

Hosted page: https://get.swrecovery.com/client-videos-7f3c2a/ (see swrs-portal-landing-d8c125c8).

## Layout
- `videos/` final MP4s (1920x1080, H.264, AAC)
- `scripts/` scene scripts (`*.json`, narration and slide text) and the speech-to-text transcript of each final video (`*.transcript.txt`)
- `thumbs/` poster frames
- `img/` sanitized screenshots used on slides (payment line number masked)
- `src/` build code: `render_slides.py` + `mocks.py` (Playwright slides), `tts.py` (ElevenLabs), `assemble.py` (ffmpeg), `verify.py` (transcribe final audio and diff against script), `render_templates.py` (sample renders of Impala templates)

## Build settings
Voice: ElevenLabs Bella (hpp4J3VqNfWAUOO0d1Us), eleven_multilingual_v2, stability 0.7, similarity 0.75, style 0, speed 0.96. Brand: navy #0D2B4E, orange #E8740C. Assembly: loudnorm I=-16, 0.6 s pad, 0.25 s fades, libx264 CRF 20.

Verification: each final video transcribed with ElevenLabs scribe_v1 and compared with its script (96 to 97 percent word match; differences are number formatting). Closing line confirmed as 866-837-3065 and info@swrecovery.com.

## Rules
- Support contact on screen and in narration is only 866-837-3065, info@swrecovery.com, Mon-Fri 8 AM-5 PM CT. The debtor payment line is masked in screenshots.
- No result-code numbers in client videos (Dec 23 direction from Steven).
- No API keys stored here. The ElevenLabs key is read from a local file at build time.
