# Aao Arabi Seekhen — Ep07 Part 2: cloud build brief

**This is a new Remotion build, not a render-ready Ep07 Part 2 composition.**
All three ZIPs unpack into one folder `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/`.
Only work on a new cloud working copy. Do not modify the owner's original Ep07 P1/P2 projects, delivered files, Ep06 files, or master templates.

**Lesson:** سبق نمبر ۷، حصہ دوم — آپ نے کتنی عربی سیکھی؟  
**House header pill:** آسان عربی — سبق نمبر 7 — حصہ 2  
**Target video:** 1080×1920, 30 fps, **5064 frames = 168.800 s**, H.264 High@4.0 yuv420p BT.709 + AAC-LC 48 kHz stereo ~160 kb/s, `+faststart`, aim **≤13.5 MiB**.

---

## 1. What is in the three ZIPs

Unpack all three into the **same directory**:

1. `Aao_Arabi_Seekhen_Cloud_Ep07P2_01_Project.zip`
   - `ep07_part2_lesson/`: authoritative docs/timing — `README.md`, `qa/script_supplied.txt` (47 exact lines), `qa/timing_map.json`, `qa/TIMING_MAP.md`, `qa/scene_plan.json`, `qa/SCENE_PLAN.md`, `qa/audio_qa.txt`, `qa/audio_qa.json`, `qa/audio_source.txt`. **No WAVs in this ZIP** (they are in ZIP 2; after unpacking all three they sit at the paths listed below).
   - `ep07_part1_remotion_template/`: the Ep07 Part 1 Remotion 4.0.553 + React 18.3.1 + GSAP 3.13.0 + TypeScript 5.7.3 codebase (components, scenes, lib, local webfonts, logo, QA helper scripts, `package.json`, `package-lock.json`, `remotion.config.ts`, `qa/encode_deliverable.py`, P1 README/report). **Technical and visual-style starting point only — it contains Ep07 Part 1 content, not Ep07 Part 2 content.** It has no `node_modules`, render outputs, P1 audio, P1 stills, or P1 target MP4 inside; the reference MP4 is in ZIP 3.
   - `CLOUD_RENDER_BRIEF_Ep07_Part2.md` (this brief), `CLOUD_PROMPT_Ep07_Part2.md` (paste-ready prompt), `README.md`, `UNPACK_NOTE.txt`, `manifest/INPUT_SHA256.txt`.
2. `Aao_Arabi_Seekhen_Cloud_Ep07P2_02_Voiceover.zip`
   - `ep07_part2_lesson/assets/voiceover.wav`: owner's untouched supplied VO (24 kHz mono 16-bit, 128.780 s).
   - `ep07_part2_lesson/audio/voiceover_timed_master.wav`: **the ready-to-use timed audio master** — voice + 13 inserted 3.000 s countdown blocks + 39 ticks + 12 chimes, 168.800 s, 48 kHz stereo 24-bit PCM. **This is the single audio source for the whole video.**
   - Note: the intermediate normalised voice working copy (`voiceover_norm.wav`) is **not shipped** in the ZIPs (keeps each ZIP under 24 MB); its provenance/hash are recorded in `qa/audio_source.txt` and `TIMING_MAP.md`. Do not use anything except the timed master for the video.
3. `Aao_Arabi_Seekhen_Cloud_Ep07P2_03_Ep07_Reference.zip`
   - `reference/Ep07_Part1_visual_reference_1080x1920.mp4`: owner-reviewed Ep07 Part 1 demo (VO-only, 69.0 s) — **visual reference only**. Do not use its audio, timing, or Part 1 lesson content.
   - `reference/REFERENCE_NOTES.md`: what to copy visually and what not to use.

ZIP compression is lossless. WAV/MP4 bytes must match the SHA-256 values in section 9 after unpacking.

---

## 2. Audio master — use as-is, never re-time

`ep07_part2_lesson/audio/voiceover_timed_master.wav`

- 48 kHz stereo 24-bit PCM, **8,102,400 samples = 5064 frames @ 30 fps = 168.800 s**, 48,614,444 bytes.
- SHA-256 `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1`.
- Layout: **0.300 s opening silence** + supplied normalised voice with **13 × 3.000 s digital-silence blocks inserted inside the natural question→answer/comment gaps** + **0.720 s tail** after the last original sample.
- **Already baked into the master:**
  - **39 countdown ticks**: soft 880 Hz (+quiet 1760 Hz) tone, 0.115 s, peak 0.18, at every countdown digit `3`, `2`, `1` for all 13 countdowns (3 per countdown), starting exactly at each tick frame listed in the timing map. Ticks sit fully inside the inserted 3.000 s blocks; the rest of each inserted block is silence.
  - **12 success chimes**: soft two-note 783.99 Hz → 1174.66 Hz chime, 0.40 s, peak 0.24, starting exactly at each Q1–Q12 reveal frame (`success_chime_frame` = `countdown_end_frame`), mixed over the first 0.40 s of the preserved source gap before answer speech. Every chime ends before answer speech begins (tightest clearance is Q4 and Q12: 1 frame).
  - **No chime, no tick after Q13 countdown** (Q13 ticks are at f4664, f4694, f4724; at f4754 the chime/answer is absent).
  - **No music, ambience, pad, TTS, buzzer or wrong sound anywhere.**
- Measured master loudness: **−14.41 LUFS**, LRA 13.2 LU, true peak **−3.76 dBFS**, peak sample 0.6448 FS. Do not re-normalise or compress in Remotion/FFmpeg; keep the audio at unity gain and copy/encode it unchanged.
- **In Remotion:** put the master at `public/audio/voiceover_timed_master.wav` (or equivalent static path) and mount **one** `<Audio src={staticFile('audio/voiceover_timed_master.wav')} />` at frame 0. Remove the template's P1 `<Audio>` block. Do **not** add separate tick/chime `<Audio>` elements, ambience, or any other sound. Audio must start at frame 0 sample 0 (no `startFrom`, no offset, no trim) so the baked tones stay on their exact frames.
- For the final MP4, take the audio directly from this same master WAV (bit-identical input) and encode AAC-LC 48 kHz stereo ~160 kb/s. Do not apply `-shortest`, `-af atrim` cuts, loudness filters, fades, or speed changes.
- All tick/chime/reveal frames are in `qa/timing_map.json` under `questions`, `audio_cues.ticks`, and `audio_cues.success_chimes`. The master is frame-exact: sample 1600 = frame 1. **Do not recompute or shift timing.**

---

## 3. Exact content and script

- Locked title, codepoint-exact: `سبق نمبر ۷، حصہ دوم — آپ نے کتنی عربی سیکھی؟` (Urdu digit `۷`; em dash `—`). Use it as the lesson/episode metadata title in the report and any metadata field. Do **not** invent an extra title scene or voice; the master already speaks line 1 at frame 9.
- House header pill, codepoint-exact: `آسان عربی — سبق نمبر 7 — حصہ 2` (ASCII `7`, `2`), always visible at top like the template.
- `ep07_part2_lesson/qa/script_supplied.txt` contains **47 exact lines** (2,543 B, UTF-8 without BOM, LF, SHA-256 `1D5AFE7482E42D0279EF41E61E8717C2516A7C6E9879C4910B88D2C3D5821597`). It is the **only** source of spoken/written lesson text:
  - Do not rewrite, shorten, reorder, reverse Arabic, or invent wording/examples/answers.
  - Preserve curly quotes `”…“`, Arabic diacritics (e.g. U+0670 superscript alef), `۔`, `،`, `؟`, and the supplied Urdu/Arabic spellings exactly.
  - 13 questions (lines 5–44, with marker lines 5, 8, 11, 14, 17, 20, 23, 26, 30, 33, 36, 39, 42 and question lines 6, 9, 12, 15, 18, 21, 24, 27, 31, 34, 37, 40, 43–44); Q1–Q12 answers (lines 7, 10, 13, 16, 19, 22, 25, 28, 32, 35, 38, 41); Q13 has **no answer line**; line 45 is the Q13 comment CTA; line 46 is the count-review question; line 47 is the outro. Line 29 is the interlude after Q8 (`ماشاءاللہ! اب ذرا سوچ کر جواب دیجیے۔`).
  - All 47 lines are already spoken in the master in this exact order. Match on-screen text to the supplied lines codepoint-exact; visual-only display masking (e.g. `displayText` dropping an Arabic-attached Urdu `۔`) is allowed only if source/timeline tokens stay exact and the audit still reconstructs all 47 lines.

### 13-question rules (crucial)

- Each question: marker speech → question speech → **3.000 s countdown** → reveal:
  - **Q1–Q12 reveal:** show the exact supplied Arabic answer (`answer_text` in `timing_map.json`, e.g. Q1 `هٰذَا قَلَمٌ۔`, Q5 `جَمَلٌ، فَرَسٌ، كَلْبٌ۔`, Q9 `غیر عاقل میں۔`, Q10 `مَا۔`, Q12 `نَعَمْ، هٰذَا فَرَسٌ۔`) as the hero, and show **only a green ✓ / right mark** (green tick/check, soft gold/green glow). The success chime sounds at this frame; answer speech follows at `answer_voice_start_frame` (3 frames after reveal at Q1; 1 frame clearance at Q4/Q12). Do **not** delay the reveal to wait for answer speech.
  - **Q13 is comment-only:** after Q13's question speech (lines 43–44) and 3.000 s countdown, at reveal frame **f4754** show **only** the supplied comment CTA line 45 `اس کا جواب آپ کو کمنٹ میں لکھنا ہے۔` with a comment/phone/ink-bubble illustration. **Never show a Q13 Arabic answer, Arabic lesson words, a green check, or any answer tone/chime.** Do not invent, spell, or hint the Arabic translation of the dog/camel conversation anywhere in code, comments, data, alt text, or debug overlays.
- **No wrong marks:** no red ✗/cross, no red wrong-option highlight, no buzzer, no “غلط” stamp anywhere in the project or output. On Q9 (عاقل / غیر عاقل) and Q10 (مَنْ / مَا), both choices start neutral; on reveal only the correct one is highlighted with the green ✓ and the other is dimmed/neutral — **never red or crossed**.
- **Countdown:** exactly 3.000 s = 90 frames each, 13 times. Digits `3`, `2`, `1` appear at `countdown_start_frame`, +30, +60 and each has a tick already in the master. Draw a depleting countdown ring/medallion over the still-readable question scene (not a blank title card). No extra numbers/ticks/countdowns.
- **Q13 guard:** keep Q13 question/ask/countdown/comment CTA/review/outro scene-specific content free of Arabic lesson text, except the supplied outro line 47 (`ملتے ہیں اگلے سبق میں، اِنْ شَاءَ اللّٰهْ۔`) which contains `اِنْ شَاءَ اللّٰهْ` as supplied. Shared brand/header chrome (`آسان عربی`, `آؤ عربی سیکھیں`) is excluded from that scene-content check. Add a static QA guard that asserts this and asserts Q13 has no answer text / no ✓ / no wrong mark / no chime mapping (and no Q13 answer constants exist in the project sources).
- **Sub-part pauses:** L19 has 3 voiced words at f1892–1916, f1932–1952, f1970–1984 (`جَمَلٌ`, `فَرَسٌ`, `كَلْبٌ`) — reveal each animal/word with its voice. L29 has 2 beats at f2879–2899, f2918–2954. L43 has 3 voiced clauses at f4430–4482, f4506–4518, f4534–4554 (dog question / “نہیں” / camel sentence) — animate dog and camel panels with the beats, strictly as a question, no answer.

---

## 4. Timing map and 46-scene plan

Authoritative files: `ep07_part2_lesson/qa/timing_map.json`, `qa/TIMING_MAP.md`, `qa/scene_plan.json`, `qa/SCENE_PLAN.md`.

- **Total: 5064 frames @ 30 fps = 168.800 s.** Frame 0 is the first frame.
- **Scene ranges in `scene_plan.json` are half-open `[start_frame, end_frame_exclusive)`** — map directly to Remotion `<Sequence from={start} durationInFrames={end - start}>`. Speech/tick frame numbers in `timing_map.json` are inclusive read positions (envelope frames where speech/tone is present).
- 46 scenes cover `[0, 5064)` contiguously with no gaps/overlaps:
  - `S00_intro_question` [0,136), `S01_intro_rule_3s` [136,254), `S02_intro_13_questions` [254,367), `S03_salam` [367,457);
  - Q1–Q12 each `ask → countdown (90f) → answer_reveal`;
  - `S_interlude_mashallah` [2867,2967) after Q8's reveal, before `S_Q09_ask` [2967,3214);
  - Q13 `S_Q13_ask` [4313,4664) → `S_Q13_countdown` [4664,4754) → `S_Q13_comment_cta` [4754,4840);
  - `S_review_score` [4840,4975), `S_outro` [4975,5064) with closing fade.
- **Key reveal frames (same as chime frames for Q1–Q12):** Q1 f688, Q2 f984, Q3 f1296, Q4 f1577, Q5 f1878, Q6 f2228, Q7 f2530, Q8 f2806, Q9 f3304, Q10 f3676, Q11 f3951, Q12 f4243; Q13 countdown ends **f4754** with comment CTA only.
- **Open/close:** template opening fade 0.35 s (first voice at f9; fade is very low at f9, keep it gentle or shorten only if voice legibility at f9–f12 is clearly affected). Closing: from f5044 fade to deep emerald over 20 frames; from f5055 fade to black by f5064. Do not extend the composition beyond 5064 frames.
- **Countdown overlay timing:** countdown scene starts exactly at `countdown_start_frame` (e.g. Q1 f598), ring counts 90 frames, reveal scene begins at `countdown_end_frame` (Q1 f688). For Q1–Q12 the reveal scene's first rendered frame (f688) must already show the answer + green ✓ (chime starts sample 0 of that frame). For Q13 f4754 must show the comment CTA, not an answer or check.
- Keep the question text/stage alive and readable during the countdown; the countdown appears as an overlaid ring/pill/medallion near the stage hero, not a full-screen blank number card.
- Hold frames for QA are listed per scene in `scene_plan.json` (72 total; recommended audit set). Use `qa/SCENE_PLAN.md` for the compact table.

---

## 5. Visual design — rich Ep07 style, new Part 2 content

Match the owner-approved Ep07 Part 1 visual standard (see `reference/Ep07_Part1_visual_reference_1080x1920.mp4`, and the template source). Ep07 Part 2 must be **full-screen illustrated**, not plain text strips:

- **Persistent chrome:** emerald girih background with animated gradient/soft golden bokeh and crescent tiles (**crescents only, no stars**), top header pill with exact house header, bottom brand lockup (`logo.jpg` + `آؤ عربی سیکھیں` / `Aao Arabi Seekhen`). Keep the same safe boxes as the template: header around y 38–134, brand around y 1641–1782, stage content safely inside x 24–1056 and above the brand.
- **Rich stage pieces:** ornamental arches, pedestals, dais, lantern, book, pen, medallions, ribbons/capsules, girih panels, soft glow, sparkle dots; hand-drawn faceless SVG props in emerald/gold/ivory palette. Reuse/adapt template components (`Art.tsx`, `QMedallion.tsx`, `Background.tsx`, `Chrome.tsx`, `Ui.tsx`, `InkText.tsx`, `Karaoke.tsx`, `SceneFrame.tsx`, GSAP `useGsap`). Build **new** animal art for Ep07 P2 (camel `اونٹ`, horse `گھوڑا`, dog `کتا`) in the same clean ornamental SVG style — faceless silhouettes/ornaments are safest and consistent with the template; no photos/emoji.
- **Question scenes (ask):** large readable Urdu question (Noto Nastaliq Urdu, karaoke or soft highlight synced to supplied voice words where feasible), a marker beat (`پہلا سوال!` etc.) before the question, strong subject illustration/theme per question, question number badge, and question mark medallions (plain rings + `؟` + glyph, no crescent inside). Suggested art per question:
  - Q1 pen on glowing pedestal (PenArt); Q2 book on distant stand (BookArt); Q3 ornate arch with quiet silhouette + `؟` medallion (“who?”); Q4 distant glowing object/curtain + `؟` medallion (“what is that?”); Q5 camel, horse, dog triptych of three animal medallions/panels; Q6 two facing portrait medallions for “میں” / “تم” (decorative silhouette/initial motifs, no Arabic answer text yet); Q7 size-contrast pair — big luminous crescent/pillar vs small motif; Q8 inverse size-contrast — small motif under large arch/crescent; Q9 balanced scale/dais with `عاقل` and `غیر عاقل` sides neutral; Q10 two large choice medallions `مَنْ` vs `مَا` neutral; Q11 horse art + `؟` medallion; Q12 horse on dais with neutral gold capsule (do not print the answer before reveal); Q13 dog panel + camel panel, speech/thought bubbles containing only Urdu `؟` / `...` — **no Arabic words**.
- **Countdown:** question scene remains visible; overlay a circular/ring medallion or lantern-like counter with big `3 → 2 → 1`, a depleting 3-second ring, tick pop animation at each digit frame (ticks already in audio). No `0`, no extra text.
- **Reveal scenes (Q1–Q12):** Arabic answer as huge Amiri hero, painted-ink centred horizontally and vertically on the stage; a **green ✓/right mark** (green circle/rosette or bold green tick in a clean seal — only right mark, never any red cross), soft gold glow, confetti/sparkles as crescents/dots (no stars), subject illustration upgraded/lit. Optional Urdu gloss is allowed **only** when it is part of the supplied line (e.g. none for these answers; do not invent Urdu translations that are not in the script/README!). Show exactly the supplied Arabic answer text; don't add extra Arabic example sentences. Q5 reveal shows three animal medallions with the three Arabic words appearing with their sub-part voice frames (f1892 camel `جَمَلٌ`, f1932 horse `فَرَسٌ`, f1970 dog `كَلْبٌ`; full answer line text in the hero/strip as supplied). Q9 reveal highlights `غیر عاقل میں۔` as hero and dims/neutralises `عاقل` (no red cross). Q10 reveal makes `مَا۔` hero and dims/neutralises `مَنْ` (no red cross). Q7 `أَنَا كَبِيرٌ۔` and Q8 `أَنْتَ صَغِيرٌ۔` keep the owner's size motif: `كَبِيرٌ` visually big, `صَغِيرٌ` visually small, consistent with the scene art; still centre the full hero ink properly.
- **Q13 comment CTA (f4754–4840):** comment bubble/speech-card + phone or pen motif, the supplied Urdu line 45 as readable karaoke/card text, **no Arabic lesson text, no green ✓, no red ✗, no answer, no chime**. Keep it visually warm and inviting (viewer should comment their answer).
- **Interlude (f2867–2967):** celebratory “ماشاءاللہ!” moment after Q8, 2 beats (f2879–2899, f2918–2954), crescent motifs, encouraging tone before Q9.
- **Review (L46, f4840–4975):** playful score-check question (`کتنے سوالوں کے صحیح جواب دیے؟`) with 13 small generic quiz/star-free crescent tokens or a scorecard; no answer reveal, no wrong marks, no Q13 answer. **Outro (L47, f4975–5064):** warm farewell with supplied `ان شاء اللہ` line and closing fade, brand intact; no Q13 answer.
- **Safe/ink rules (non-negotiable):**
  - Every Arabic hero / Urdu phrase / pill / plate / strip / card / chip / button / badge / label: text centred on **painted/raster ink** (canvas `measureText` actualBoundingBox metrics, `document.fonts.ready` first), not CSS advance widths; margins balanced both axes (centre offset ≤2–3 px on real pixels); multi-line blocks balanced as a block; all ink including Nastaliq/Amiri descenders and tails visible with **≥8 px real gap** to any neighbour/box edge; amber/gold wash highlights positioned from the same ink metrics.
  - For wide Arabic answers (e.g. Q5 `جَمَلٌ، فَرَسٌ، كَلْبٌ۔`, Q11 `هَلْ هٰذَا فَرَسٌ؟`, Q12 `نَعَمْ، هٰذَا فَرَسٌ۔`), size the hero so the full painted ink fits with margins and doesn't clip or collide with art/check/brand; do not shrink into illegibility (test real pixels at 1080 wide).
  - Use `displayText()` only for display cleanup of Arabic-attached `۔` if needed; keep source tokens exact.
  - Crescents only — no star polygons (`grep` for 8/5-point star paths should be zero). No inner circle/pearl dot inside crescents. Glyph medallions = plain rings + glyph.
  - Keep the Ep07 template's crisp green/gold/emerald palette; do not use red in scene content (no red cross/wrong mark).
  - Performance: the template ran on CPU Chrome with `swangle`, no GPU; use concurrency 1–4 and watch RAM/disk (the cloud machine is small). Deterministic GSAP timelines seeked per frame (`useGsap`) — no real-time timers/Date.now/random nondeterminism.

---

## 6. Implementation workflow on the cloud

1. **Unpack and verify:** extract all three ZIPs into one directory; run `sha256sum -c manifest/INPUT_SHA256.txt` from `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/` (paths in manifest are relative to that root). Confirm script/title/header and master hash before coding.
2. **Create a new cloud working copy** from `ep07_part1_remotion_template/` (e.g. `work/Ep07Part2/`) — keep the unpacked inputs untouched as reference. Run `npm ci` there. Template config contains Windows paths (`remotion.config.ts` `setBrowserExecutable('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')`, `package.json` render script, `scripts/stills.mjs` `chrome = 'C:\\...'`, `qa/encode_deliverable.py` uses `NUL`/Windows paths). **Adapt those paths for Debian/Linux** in your working copy (omit/override browser executable if Remotion's managed Chrome works, or point to installed chromium; use `/dev/null` for null sink; use POSIX passlogfile paths).
3. **Plan new Ep07 P2 composition:** new ID (e.g. `Ep07Part2Quiz`) in `src/Root.tsx`, duration 5064 frames, 1080×1920, 30 fps. Replace `timeline.ts` with Ep07 P2 data derived from `timing_map.json`/`scene_plan.json` (47 lines, 13 questions, 46 scenes, subparts, tick/reveal frames). Keep Ep07 P1 template components/lib; build new Ep07 P2 scenes/components under a new host (e.g. `src/Ep07Part2.tsx`, new scene files) and new art. Remove all Ep07 P1 lesson text/audio from the new composition. Copy `ep07_part2_lesson/audio/voiceover_timed_master.wav` to `public/audio/` and mount it as the sole audio source.
4. **Static QA before rendering:**
   - Typecheck (`npm run typecheck`).
   - Script audit: reconstruct all 47 lines from the new timeline/scene source codepoint-exact against `qa/script_supplied.txt`; assert title and header exact; assert U+0670/diacritics/quotes preserved.
   - Timing audit: parse scene windows, tick frames, reveal frames from the new source and compare against `timing_map.json`/`scene_plan.json`; assert 46 scenes cover 0–5064 exactly once, 13 countdowns × 90 frames, 39 tick frames, 12 chime/reveal frames, Q13 no chime/reveal/answer.
   - Q13 guard: no Q13 answer constants/forms in project sources; Q13 ask/countdown/CTA/review scene-specific content has no Arabic lesson script (outro allowed only supplied `اِنْ شَاءَ اللّٰهْ`); no green check/wrong mark wired into Q13 CTA. No red ✗/wrong-mark components or strings anywhere (names/paths/CSS colors included).
   - GSAP static target check (template `scripts/check_gsap_targets.py`, adapt to new scene IDs).
   - Confirm final composition uses only `voiceover_timed_master.wav` (single `<Audio>`), frame 0 start, no extra audio.
5. **Still proof & real-pixel QA:** use `scripts/stills.mjs` adapted to the new composition ID/Linux Chrome path to render the hold frames in `SCENE_PLAN.md` (72 frames; at minimum all countdown holds, all reveals, Q13 ask/CTA, intro, interlude, review, outro). Run a pixel audit (adapt template `scripts/qa_pixels.py` and/or build an outline-aware panel/ink auditor):
   - header pill/brand in safe boxes; stage content within x 24–1056 and away from brand;
   - each Arabic hero/answer ink bbox centred on the stage (report |offset|; aim ≤1 px horizontally, ≤1.5 px vertically on raster ink); every text plate/pill text centred with margins and no clipped descenders (real gap ≥8 px);
   - green check present on Q1–Q12 reveal holds and **no red pixels/cross** anywhere (check red-dominant pixels or static shape audit);
   - Q13 ask/countdown/CTA/review holds contain no Arabic lesson ink and no check mark;
   - countdown hold frames at digit 3/2/1 show the correct digit and visible question. Inspect the stills visually (contact sheet) and fix every genuine issue in the working copy before full render. Do not call a flagged audit a pass.
6. **Proof clip:** render a short proof (ideally Q1 ask→countdown→reveal→Q2 ask, or first ~20 s) with master audio and inspect frames/sync: digit 3/2/1 at f598/f628/f658, reveal at f688 with green check + chime, Q1 answer voice at f703, etc. Check audio in the proof has no clipping and tones are audible but soft.
7. **Full render:** render all 5064 frames at 1080×1920 30 fps with the master audio (or video-only for final encode). Use concurrency 1–4 on the small CPU machine; monitor memory/disk; keep console errors zero; expect a long render (~2–3× Ep07 P1 duration). Verify rendered frame count = 5064 and last frame exists before encoding. Never use `-shortest`.
8. **Final encode:** produce `Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`:
   - Video: H.264 High@4.0, yuv420p, BT.709 (primaries/transfer/matrix, tv range), 30 fps CFR, 5064 frames, 168.800 s, GOP ~60, bf 2.
   - Audio: AAC-LC 48 kHz stereo, ~160 kb/s, from `voiceover_timed_master.wav` (48 kHz stereo 24-bit PCM), unity gain, no filters/fades/trim, starts at sample 0.
   - Container: `-movflags +faststart`, `-t 168.8` (or exact), **NO `-shortest`**; ensure video has exactly 5064 frames and container duration 168.800 s.
   - Size/quality: aim **≤13.5 MiB** (14,155,776 B); do not exceed **14.0 MiB** without asking the owner. Recommended: start from a CRF 18–20 high-quality master, then 2-pass x264 (`-preset slow` or `veryslow`, `-b:v ~500k`, `-maxrate 2000k`, `-bufsize 4000k`, maybe `-tune animation` test) + AAC 160k; if size is still high, lower video bitrate to ~485–500k or simplify motion/noisy backgrounds rather than dropping text legibility. Verify PSNR/SSIM against the master and inspect encoded stills of dense text scenes (Q5 answer, Q11, Q12, Q13 ask) for readability. Record final video/audio bitrates.
   - Report exact encode command(s) and CRF/bitrates used.
9. **Final independent verification (script + report):** write `VERIFICATION_REPORT_Ep07_Part2.md` (and raw QA logs) in the working copy and publish alongside the final MP4:
   - input SHA-256 checks; script audit counts; static guard results; QA hold frames count + flags=0;
   - `ffprobe`: codec/profile/level `High@4.0`, 1080×1920, yuv420p, bt709 tags, 30/1 fps, `nb_frames=5064`, video duration 168.800 s, container duration 168.800 s, audio AAC-LC 48 kHz stereo ~160 kb/s, audio duration ~168.78–168.80 s; bitrates; file size/bytes/MiB;
   - faststart: `moov` atom offset before `mdat`; full decode `ffmpeg -v error -i final.mp4 -f null -` exit 0 with empty stderr; loudness measurement (should stay ≈ −14.4 LUFS, TP ≤ −3 dBFS); SHA-256 of final MP4; proof frames extracted from the final MP4 (not the master) at Q1 digit/reveal, Q5, Q13 CTA, review, outro showing correct visuals and no wrong marks;
   - confirm final audio contains 13 countdowns/39 ticks/12 chimes aligned by checking final audio against master (e.g. decode final to WAV and compare envelope or cross-correlate; allow AAC codec delay tolerance ≤ a few ms, verify reveal/tick onsets align to expected frames).
10. **Deliver:** publish the final MP4 to a mobile-downloadable GitHub link / cloud_outputs path (never overwrite owner files), provide the report and SHA-256, and state any deviations explicitly. If a genuine design ambiguity arises (not minor CSS), ask the owner instead of changing lesson content.

---

## 7. Cloud operating constraints

- The laptop must not render Remotion/Chrome/FFmpeg frames; cloud does all rendering/encoding. Work in a new cloud directory only. Do not modify the owner's original Ep07 P1 folder, the template originals, Ep06 files, or delivered MP4s.
- No GPU assumption; template used CPU Chrome `swangle`, concurrency 2–6. Start at concurrency 1–2 and watch RAM (small machine); rendering all 5064 frames is expected to be slow — avoid parallel duplicate renders and clean intermediate chunk frames if disk is tight.
- Clouds are Linux/Debian: adapt Windows-specific paths in template scripts (`remotion.config.ts`, `scripts/stills.mjs`, `qa/encode_deliverable.py`, `NUL`) in your working copy. Do not edit the unpacked reference copies of the inputs; put changes in a working copy.
- Use the existing template primitives (`InkText`, `WordLine`, `HeroInk`, `QMedallion`, `Background`, `Chrome`, `useGsap`) rather than reinventing the visual system from scratch, but replace all Part 1 content with new Ep07 Part 2 content.
- Do not add any background music/ambience/SFX/TTS. Only the tones already baked into `voiceover_timed_master.wav` are allowed. Do not add any wrong buzzer or red mark.
- Do not display the Q13 Arabic answer on any frame, in any debug overlay, contact sheet used inside the video, or metadata. Keep proof screenshots of Q13 comment CTA strictly answer-free.
- Keep the final MP4 under the size target and verify it after encoding (not just the master). The QA is not complete until every gate in section 6.9 passes on the actual final file.

---

## 8. Reference assets & template notes

- `reference/Ep07_Part1_visual_reference_1080x1920.mp4` is **visual reference only**; do not use its voiceover, ambience (it has none), or Part 1 lesson content. It is 2070 frames / 69.0 s, not the Ep07 P2 structure.
- `ep07_part1_remotion_template/src/timeline.ts` and `PartA/B/C.tsx` are Part 1 lesson code — copy their patterns, not their lesson text. Its `Ep07Demo.tsx` references `public/audio/voiceover_norm.wav` (P1, not included) and must not be used as the P2 host.
- Template `qa/encode_deliverable.py`, `scripts/verify_output.py`, `scripts/qa_pixels.py` target the P1 output/frame set — adapt constants and paths for Ep07 P2 (`Ep07Part2Quiz`, 5064 frames, new hold frames, final filename).
- Template fonts: Amiri Regular/Bold, AmiriQuran, Noto Nastaliq Urdu, NotoSans under `public/fonts/` plus `public/logo.jpg`. Font manifest info in template `README.md`.
- Ep07 P1 reference specs (for calibration): 1080×1920 30 fps 2070 frames 13.20 MiB, H.264 High@4.0 yuv420p bt709, AAC-LC 48 kHz stereo 156.7 kb/s, faststart, −14.5 LUFS, TP −3.1 dBFS, full decode exit 0.

---

## 9. SHA-256 input checks

| Input (relative to `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/`) | SHA-256 |
|---|---|
| `ep07_part2_lesson/qa/script_supplied.txt` | `1D5AFE7482E42D0279EF41E61E8717C2516A7C6E9879C4910B88D2C3D5821597` |
| `ep07_part2_lesson/assets/voiceover.wav` | `2B4C4D6E9B1035F18AE01034DCB55F77C5F0F1F81D1FF1E7BB37FC0326FD965D` |
| `ep07_part2_lesson/audio/voiceover_timed_master.wav` | `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1` |

(Intermediate `voiceover_norm.wav` is not shipped; its SHA-256 for provenance is `91C3B78020578C58EF304153EF8B58664C2C7F41290F770EA8E8DEA33449FFFB`.)
| `reference/Ep07_Part1_visual_reference_1080x1920.mp4` | `1DEAE07634E2BA08DB9BF17F7BFE7DEA0095CD4240B415FC875506EB04C8B745` |

All other input file hashes are in `manifest/INPUT_SHA256.txt`.

---

## 10. Final delivery checklist

- [ ] Working copy on cloud only; inputs untouched; final MP4 uniquely named `Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`.
- [ ] 47-line script exact reconstruction PASS; title/header exact; Q13 no-answer guard PASS; no wrong-mark guard PASS; tick/reveal frame audit PASS.
- [ ] Hold-frame still audit (72 recommended): 0 flagged after fixes; contact sheet visually reviewed; Q13 CTA has no ✓/no Arabic answer; Q1–Q12 reveals have green ✓ and no red cross.
- [ ] Full render 5064 frames with master audio; no `-shortest`.
- [ ] Final MP4: H.264 High@4.0, yuv420p, bt709, 1080×1920, 30 fps, 5064 frames, 168.800 s, AAC-LC 48 kHz stereo ~160 kb/s, faststart (`moov` before `mdat`), full decode exit 0, size target met (≤13.5 MiB aim, ≤14.0 MiB hard), audio ≈ −14.4 LUFS / TP ≤ −3 dBFS, SHA-256 recorded.
- [ ] Final report published with exact specs, QA logs, commands, hashes and mobile-downloadable link.
