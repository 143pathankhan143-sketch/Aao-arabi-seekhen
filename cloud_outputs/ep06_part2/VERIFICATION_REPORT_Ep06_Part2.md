# Ep06 Part 2 — verification report

**Output:** `Aao_Arabi_Seekhen_Ep06_Part2_Hal_Naam_La_Demo_1080x1920.mp4`
**SHA-256:** 53e39dde896f125b1f6be51a974aeb1d655b4213b1b3fcbf1b60549f6b81bea1
**Size:** 14,066,959 B (13.42 MiB) — within the ~13.5 MiB target

## Technical (ffprobe / decode)
- Video: H.264 High (profile 100), level 4.0, yuv420p, BT.709 (space/primaries/transfer), 1080×1920, 30/1 fps, **2614 frames** (nb_frames and counted), duration 87.133 s, B-frames 2, GOP 60, ~1123 kb/s
- Audio: AAC-LC (profile 1), 48 kHz, stereo, 160 kb/s, 87.133 s container (apad to video length; no `-shortest`)
- Container: moov at byte 36, mdat at 92085 → +faststart OK
- Full video decode (rawvideo null sink): OK, no errors
- Full audio decode: OK
- Audio is the supplied Part 2 voiceover only (`build/voiceover_norm.wav`; first 400 kB of decoded PCM match). No music, ambience, SFX or TTS.

## Loudness
- Integrated −14.29 LUFS, LRA 3.70 LU, true peak −3.11 dBFS (loudnorm measurement)

## Inputs (SHA-256 prefix checks, all matched)
- `qa/script_supplied.txt` 91031DDC… ✔
- `assets/voiceover.wav` 13D99E9D… ✔
- `build/voiceover_norm.wav` 4EA69E51… ✔
- `reference/Ep07_demo_visual_reference.mp4` 1DEAE076… ✔ (visual reference only; no audio/text/footage used)

## Script and content guards
- All 23 supplied lines: every token found in the Remotion source (0 missing).
- Title and header text exact (see storyboard).
- Camel answer forms (ذَٰلِكَ / تِلْكَ / ذَلِكَ / ذَانِكَ / جَمَلٌ) not present in the source. (The only `جمل` matches are "جملے"/"جملہ", sentence words.)
- The مَا vs هَلْ difference is not explained (S18 shows the question only).
- No stars in the artwork; crescent-only decoration; plain-ring medallions; original logo.

## Visual QA
- 26 hold-frame stills (10 f before each scene end) → `qa/stills/`, numbered contact sheet `qa/contact_sheet_v1.png` (pre-spacing-fix). Spacing fixes then applied to S11, S13, S15, S16, S17 and re-checked at full size.
- Mid-animation frames sampled from the final MP4 at 3.5, 12, 33.5, 58, 70.5, 84 s: reveals and cues render correctly.
- Full-size check of overlapping Arabic lines fixed (S15 `لَا، هٰذَا` vs `كِتَابٌ`, S13 `قَلَمٌ` vs gloss, S16/S17 gloss vs medallion).

## Known limits (honest)
- Glyph ink centring was verified visually on stills and by the canvas ink-measurement method built into InkText; a pixel-level ink/margin audit script for this composition was not written in this session, so "zero flags" from the P1 audit suite is NOT claimed.
- Bitrate is ~1.12 Mb/s video for 1080×1920 with dense Nastaliq; small gradients may show slight banding on phones. Text remained sharp on the sampled frames.
- Master intermediate (CRF 18, 27 MB) is kept in the cloud working copy only.
