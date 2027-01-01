# Aao Arabi Seekhen — Ep06 Part 2: cloud build brief

> **GitHub upload note:** To avoid uploading the exact same Ep07 MP4 a second
> time, this folder has two Part 2 ZIPs plus
> [`03_Reuse_Existing_Ep07_Reference.md`](03_Reuse_Existing_Ep07_Reference.md)
> instead of a duplicate third Part 2 ZIP. Follow those reuse instructions;
> the references to "all three ZIPs" below describe the original local
> packaging, not three newly uploaded ZIPs.

**This is a new Remotion build, not a render-ready Ep06 Part 2 composition.**
All three ZIPs unpack into one folder `Aao_Arabi_Seekhen_Ep06_Part2_Cloud/`.
Only work on a new cloud copy. Do not modify the owner's original Ep06 P1/P2,
Ep07 projects, delivered files, or master templates.

## Contents of the ZIPs

1. `Aao_Arabi_Seekhen_Cloud_Ep06P2_01_Project.zip`:
   - `ep06_part2_lesson/`: **authoritative** original 23-line script, scene timing
     map, logo/fonts, and old HTML/CSS/JS project for content/timing reference.
     The old 720×1280 styling is **not** the target look.
   - `ep06_part1_remotion_template/`: the editable Ep06 P1 Remotion/GSAP/SVG
     code, local webfonts, QA tools and configuration as a **technical starting
     point**, **not** Ep06 P2 content. Local template predates the cloud's final
     S6/S10 adjustments; `cloud_final_p1_fixes/` holds the exact two patches and
     final outline-aware panel auditor. Prefer the cloud agent's existing
     post-Stage-B working copy if it is still available.
   - This document and a README describing the three-part unpack.
2. `Aao_Arabi_Seekhen_Cloud_Ep06P2_02_Voiceover.zip`:
   - `ep06_part2_lesson/assets/voiceover.wav`: owner's untouched supplied VO.
   - `ep06_part2_lesson/build/voiceover_norm.wav`: normalized 48 kHz stereo VO.
     ZIP compression is lossless; the WAV bytes must match their hashes.
3. `Aao_Arabi_Seekhen_Cloud_Ep06P2_03_Ep07_Reference.zip`:
   - `reference/Ep07_demo_visual_reference.mp4`: complete Ep07 Part 1 demo,
     **visual reference only**. Do not use its audio or lesson content.

The finished **Ep06 P1 new-design** video is also available in the same GitHub
repository branch (it is **not duplicated in these ZIPs**):
`cloud_outputs/final/Aao_Arabi_Seekhen_Ep06_Part1_Aqil_Ghair_Aqil_Demo_1080x1920.mp4`.
Use it as the most direct visual standard for the new Ep06 P2. Neither that
video nor the Ep07 reference is an audio source for Part 2.

## Exact Ep06 P2 requirements

- Locked title, codepoint-exact: `سبق نمبر ۶، حصہ دوم — هَلْ، نَعَمْ اور لَا کا استعمال`.
- House header: `آسان عربی — سبق نمبر 6 — حصہ 2`.
- `ep06_part2_lesson/qa/script_supplied.txt` supplies **23 exact lines**.
  Do not rewrite, shorten, reorder, reverse Arabic, or invent example answers.
  Preserve curly quotes, Urdu digits in the locked title, and Arabic diacritics.
  See `ep06_part2_lesson/qa/timing_map.md` and its README for content mapping:
  26 original scene beats S0–S25 over the supplied **87.110 s** voiceover.
  The new Remotion layout/animation may adapt those beats to 1080×1920, but
  spoken text and alignment must remain faithful to the owner-supplied VO.
- Teach the hook's yes/no question within this episode (`هَلْ` rule and the
  supplied pen/book examples). The distinction between `مَا` and `هَلْ` is
  **deferred to the next lesson**, not explained here. The final camel quiz
  answer is **never shown on screen**. The old `src/verify_script.py` contains
  useful guards for both omissions; adapt checks to the new Remotion code.
- Use **only the supplied Part 2 VO** (`voiceover_norm.wav`). No background
  music, ambience, sound effects, TTS, or audio from either reference video.
- Visual design: match the finished Ep06 P1 Remotion/GSAP/SVG treatment and
  Ep07 demo: ink-centred Urdu/Arabic words, green/gold palette, soft karaoke
  highlight, readable cards/plates/pills, original brand logo, crescents only
  (**no stars**), plain-ring question medallions. Keep box margins balanced
  and Nastaliq/Amiri tails with ≥8 px real gaps. Text centring should be
  measured on actual rendered glyph pixels, not CSS advance widths. Remove an
  Arabic-attached Urdu full stop **only for display if required**; never mutate
  exact source script tokens.
- Deliver a **new** 1080×1920, 30 fps composition. An easy full-frame target
  for 87.110 s of speech is **2614 frames = 87.1333 s**, padding the last
  ~0.023 s of audio only if needed. **Do not use `-shortest`** and silently
  drop the last frame. Make a fresh, uniquely named Ep06 Part 2 output.
- Delivery target: H.264 High@4.0, yuv420p BT.709, AAC-LC 48 kHz stereo
  around 160 kb/s, +faststart, ~13.5 MiB or less without losing text
  readability; verify frame count, duration, full decode, audio loudness,
  file size, `moov` before `mdat`, and SHA-256.

## Workflow and scope

Use cloud rendering/encoding only; the laptop should not run Remotion/Chrome/
FFmpeg for this. Debian cloud uses Linux paths: both the old Windows project
and local P1 template contain Windows-specific Chrome or FFmpeg `NUL` paths.
Run `npm ci` from the template in a new cloud working copy, adapt only that
copy, then implement **new Ep06 P2** scenes/timeline/audio and QA. The
approximately 3.9 GiB RAM cloud machine had no GPU; start at concurrency 1,
watch memory/disk, and do not claim GPU speed-up.

Batch the QA: verify source/VO hashes and exact text; check every scene's
real-pixel hold frame and every text box, with a detector that does **not**
mistake gold borders for ink. Fix any genuine clip/centering issue in the
cloud working copy before full render; do not skip scene-by-scene review or
call a flagged audit a pass. A 10-second proof clip may be used to confirm
the new design and lip/text timing, but do not mistake the old Part 2 output
or P1 template for the finished Part 2. Ask the owner before a **major**
design/lesson change. Preserve a technical verification report and a
mobile-downloadable final MP4.

## SHA-256 input checks

| Input | SHA-256 |
|---|---|
| `ep06_part2_lesson/qa/script_supplied.txt` | `91031DDCEDAECD6937382233B4A165E34F78CF6FBCBF1B4A949D0911CFFC5A6B` |
| `ep06_part2_lesson/assets/voiceover.wav` | `13D99E9DA0C23416D2C4ED4FDB30F8B1ABA83E7136F77AF00CE911D7DC7F66F6` |
| `ep06_part2_lesson/build/voiceover_norm.wav` | `4EA69E51B00DAA8CDADA9C930B05248A01C9A743A229ECD2E688ED1974A09D75` |
| `reference/Ep07_demo_visual_reference.mp4` | `1DEAE07634E2BA08DB9BF17F7BFE7DEA0095CD4240B415FC875506EB04C8B745` |

**Note:** The local Ep06 P1 template is a *starting point*, not the cloud's
final Part 1 source. Apply the provided S6/S10 patches when using the local
template, or reuse the already-corrected cloud working copy. All episode
content must come from **Ep06 Part 2**, not Part 1 or Ep07.
