# Cloud agent prompt — Aao Arabi Seekhen Ep06 Part 1

Copy the prompt below to the cloud agent **after uploading all three ZIP files to GitHub**. The cloud agent must stop after the test and await explicit owner approval before the full render.

---

I want you to finish my existing **Aao Arabi Seekhen — Ep06 Part 1** Remotion project **entirely on your Debian cloud machine**, not on my laptop. Treat the supplied files as the authoritative source. Do not restart rendering on my laptop or make this visual treatment the default for other episodes.

## 1. Inputs and what each ZIP means

My GitHub repository contains three **independent, complementary ZIP files**:

1. `Aao_Arabi_Seekhen_Cloud_01_Project.zip` — editable Remotion project, exact source script, original supplied voiceover, fonts, logo, QA scripts and documentation.
2. `Aao_Arabi_Seekhen_Cloud_02_Voiceover.zip` — normalized working voiceover at `public/audio/voiceover_norm.wav`.
3. `Aao_Arabi_Seekhen_Cloud_03_Ep07_Reference.zip` — the **complete finished Ep07 Part 1 demo MP4**, extracted to `reference/Ep07_demo_visual_reference.mp4`. **This MP4 is visual inspiration/reference only. Do not put its audio, lesson text, or footage into the Ep06 output.**

Extract **all three ZIPs into the same destination**. Each ZIP has the same top-level folder `Aao_Arabi_Seekhen_Ep06_Part1_Cloud/`, and their contents combine without replacing one another. Check that `src/`, `public/fonts/`, `public/audio/voiceover_norm.wav`, `assets/source/`, and `reference/Ep07_demo_visual_reference.mp4` are present. The 300 JPEGs from a previous local test and Windows `node_modules` are intentionally not included; regenerate what you need on the remote machine.

## 2. Creative and script requirements

- Make the **existing Ep06 Part 1 composition** `Ep06Part1Demo`, **not an Ep07 episode**. Exact owner title: `سبق نمبر ۶، حصہ اول — عاقل اور غیر عاقل کا فرق`. House header: `آسان عربی — سبق نمبر 6 — حصہ 1`.
- Use `src/timeline.ts`, `assets/source/script_final.txt` (**18 exact lines**), and the project's 19 scene components. Preserve the existing wording, diacritics, lesson sequence, scene timing, animated typography, logo, GSAP/SVG treatment, crescent-only decorations and plain-ring question medallions. Do not rewrite the lesson from the reference video.
- Keep the distant-bird quiz **unanswered on screen**. Do not display a guessed answer, including forms containing `ذَٰلِكَ` or `تِلْكَ`. `scripts/qa_script.py` has guards for forbidden forms.
- Preserve the already implemented `displayText` rule: suppress an Arabic-attached Urdu full stop on screen while **not changing the exact source-script tokens**.
- **Audio: the supplied Ep06 voiceover only**, using `public/audio/voiceover_norm.wav`. No Ep07-reference audio, no music, ambience, SFX, new voice or audio bed.
- The Ep07 demo is the visual standard that I prefer to my older Ep01–Ep06 videos. Compare visual pacing, typography, centring, palette and polish against it, but keep the Ep06-specific content and previously finished Remotion design. This remains an **owner-review copy**, not a new house template without my approval.
- Do not overwrite the GitHub inputs, the reference MP4, any original episode project, or any earlier deliverable. Work in a separate output/build directory.

## 3. Remote-machine setup and resource safety

The cloud sandbox was described as **Debian 13, 2 CPU cores, approximately 1.9 GB RAM, no GPU, 20 GB free storage**. Verify its actual specs and free disk space. All `npm`, Chrome/Headless Shell, Remotion, Python audits, FFmpeg rendering and encoding must run **on the cloud machine**. My laptop should only upload/download files and view results.

Run `npm ci` in the extracted project (Node 20/npm was reported available). Make a **Linux-only copy** of anything requiring platform changes:

- `remotion.config.ts`, `package.json` render script, and `scripts/stills.mjs` contain **Windows Chrome paths**. Resolve Chrome/Remotion's Headless Shell on Linux, verify it launches, and adapt paths in the cloud working copy. Do not blindly run the Windows `npm run render` command.
- `qa/encode_deliverable.py` uses the Windows FFmpeg null sink `NUL`; use `/dev/null` on Linux if adapting it. `scripts/check_protected.py` references local Windows originals that are not in the ZIP; verify the uploaded copies' hashes instead of failing on absent Windows paths.
- The exact fonts are already bundled in `public/fonts/` and registered in `src/fonts.css`; keep these fonts, wait for `document.fonts.ready`, and avoid font substitution or changed glyph metrics.

Because RAM is tight, **start with Remotion concurrency 1**, watch memory and disk use, and avoid simultaneously launching many browser workers. If Chrome cannot complete a 1080×1920 test within this memory, stop, report the observed error/peak memory, and propose a supported remedy (for example, swap or a larger remote machine) **before** starting the full render. Do not move processing back onto my laptop. Do not claim a GPU speed-up on this CPU-only machine.

## 4. Stage A — test first; then stop for my approval

First run static checks (`npx tsc --noEmit`, `python3 scripts/check_gsap_targets.py`, `python3 scripts/qa_script.py`). Render **only frames 938–1237 inclusive** (300 frames, 10.000 seconds at 30 fps) as a **separate** VO-only 1080×1920 MP4 with the matching audio segment from the supplied Ep06 voiceover. Use low concurrency. This is a representative test excerpt, **not** a partial final episode or permission to start the full render.

Give me:

- The 10-second downloadable MP4, its SHA-256, frame count, dimensions, video/audio codec and full-decode result.
- Its render log, wall time, peak RAM and any OOM/Chromium/FFmpeg warnings.
- A few still frames for visual review, checked against the Ep07 demo aesthetic and the original Ep06 script.

**Stop and wait for my explicit approval.** Do not queue, start or auto-continue to the 1898-frame final render before I approve the test.

## 5. Stage B — only after I explicitly approve

Render the **complete 1898 frames** of composition `Ep06Part1Demo`, exactly 1080×1920 at 30 fps. The intended output filename is:

`out/Aao_Arabi_Seekhen_Ep06_Part1_Aqil_Ghair_Aqil_Demo_1080x1920.mp4`

Follow the project `README.md` for scene map and source locations, but use Linux-compatible commands. If a high-quality CRF18 master followed by the provided 2-pass approximately 1440 kbps x264 deliverable fits your resources, use it; otherwise explain any equivalent encode before changing it. The delivery target is H.264 **High@4.0**, `yuv420p`, `bt709`, 30 fps, AAC-LC **48 kHz stereo around 160 kbps**, `+faststart`, roughly **13.5 MiB or less** without damaging legibility. The **video must remain 1898 frames**, duration **1898/30 = 63.2667 s**. Source voiceover is 63.250 s: pad/trim audio by only the tiny difference; **do not use `-shortest`**, which can drop the final video frame. Do not pad with added music or SFX.

Before final delivery, run script-integrity/type/GSAP checks and inspect real 1080×1920 hold frames from **every scene**. Adapt `scripts/stills.mjs`, `scripts/qa_pixels.py` and `scripts/qa_panels.py` for the Linux working copy as needed; obtain **zero flagged** text/containment issues. Specifically inspect painted ink rather than CSS box widths: large Arabic/Urdu heroes should be centred, Nastaliq tails/descenders must have a visible gap from nearby content, and every pill/strip/plate must contain its ink with balanced margins. Never hide clipped glyphs by changing the lesson wording. The distant-bird quiz answer guard must still pass. Check audio contains only the Ep06 VO and aligns with text.

Verify the final MP4 using `ffprobe` plus a **full decode**: exact **1898** video frames, 1080×1920, 30/1 fps, H.264 High level 4.0, `yuv420p`, BT.709 metadata, AAC-LC 48 kHz stereo, duration, size, and MP4 `moov` before `mdat` (faststart). Check voiceover loudness/peak and report any deviations. Provide the final downloadable MP4, SHA-256, a concise `VERIFICATION_REPORT.md`, and 19 scene-hold stills or a review contact sheet. Do not call a truncated or partial render complete.

## 6. Source integrity checks

The ZIP process verified these originals before packing:

| Input | SHA-256 |
|---|---|
| `assets/source/script_final.txt` | `B82F590F6DE4E89A074EDA5295C47E56B3A0C3DAFB51FFA9F0B83F7EF475486D` |
| `assets/source/voiceover_source.wav` | `A428652537C7FCB95033DE2F2D79BF34E62EE44191516318B7E54AA108BA4244` |
| `public/audio/voiceover_norm.wav` | `006032F82D981DF61EC7C48E88BACFD0EDF4B7019C47790939DB3A0E0CFF7251` |
| `reference/Ep07_demo_visual_reference.mp4` | `1DEAE07634E2BA08DB9BF17F7BFE7DEA0095CD4240B415FC875506EB04C8B745` |

Confirm these hashes after extracting. If any differ, stop and tell me rather than silently replacing a source. Tell me the exact cloud folder path and how to download test/final files. First acknowledge this plan and execute **Stage A only**.
