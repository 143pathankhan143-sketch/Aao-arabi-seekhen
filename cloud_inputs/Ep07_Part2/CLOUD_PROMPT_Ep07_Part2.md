# Copy-paste cloud prompt — Ep07 Part 2 (`آپ نے کتنی عربی سیکھی؟`)

You are the cloud Remotion render agent. Build the **new Ep07 Part 2** video in a new cloud working copy, render it, encode it, verify it independently, and report back with a mobile-downloadable link. Do not touch the owner's original folders; the laptop must do no rendering.

## 1. Download and unpack the three input ZIPs

All three ZIPs share the root folder `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/`. Extract all three into the **same directory** so they merge:

```bash
mkdir -p ~/ep07p2 && cd ~/ep07p2
BASE="https://raw.githubusercontent.com/143pathankhan143-sketch/Aao-arabi-seekhen/arena/6d3864cd-aao-arabi-seekhen/cloud_inputs/Ep07_Part2"
curl -L -o 01_Project.zip "$BASE/Aao_Arabi_Seekhen_Cloud_Ep07P2_01_Project.zip"
curl -L -o 02_Voiceover.zip "$BASE/Aao_Arabi_Seekhen_Cloud_Ep07P2_02_Voiceover.zip"
curl -L -o 03_Ep07_Reference.zip "$BASE/Aao_Arabi_Seekhen_Cloud_Ep07P2_03_Ep07_Reference.zip"
unzip -q -o 01_Project.zip && unzip -q -o 02_Voiceover.zip && unzip -q -o 03_Ep07_Reference.zip
cd Aao_Arabi_Seekhen_Ep07_Part2_Cloud
sha256sum -c manifest/INPUT_SHA256.txt
```

Read these first (they are authoritative):

- `CLOUD_RENDER_BRIEF_Ep07_Part2.md` — full build brief.
- `ep07_part2_lesson/README.md` — lesson rules + question quick table.
- `ep07_part2_lesson/qa/TIMING_MAP.md` — all 47 lines and 13 questions.
- `ep07_part2_lesson/qa/SCENE_PLAN.md` — 46 scenes, hold frames, art direction.
- `reference/REFERENCE_NOTES.md` — how to use the visual reference only.

Key input hashes you must confirm:

| Input | SHA-256 |
|---|---|
| `ep07_part2_lesson/qa/script_supplied.txt` | `1D5AFE7482E42D0279EF41E61E8717C2516A7C6E9879C4910B88D2C3D5821597` |
| `ep07_part2_lesson/assets/voiceover.wav` | `2B4C4D6E9B1035F18AE01034DCB55F77C5F0F1F81D1FF1E7BB37FC0326FD965D` |
| `ep07_part2_lesson/audio/voiceover_timed_master.wav` | `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1` |
| `reference/Ep07_Part1_visual_reference_1080x1920.mp4` | `1DEAE07634E2BA08DB9BF17F7BFE7DEA0095CD4240B415FC875506EB04C8B745` |

## 2. What you are building

**Locked lesson title:** `سبق نمبر ۷، حصہ دوم — آپ نے کتنی عربی سیکھی؟`  
**House header pill (always visible):** `آسان عربی — سبق نمبر 7 — حصہ 2`  
**Composition:** new ID `Ep07Part2Quiz`, 1080×1920, 30 fps, **exactly 5064 frames = 168.800 s**.  
**Final file:** `Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`.

Ep07 Part 2 is a **13-question revision quiz**. `qa/script_supplied.txt` holds **47 exact lines** — use them codepoint-exact, never rewrite, reorder, shorten, reverse Arabic, or invent answers/examples. Use `qa/timing_map.json` + `qa/scene_plan.json` as the single reference for every frame, text line, and scene boundary.

### Audio — fixed, ready, do not re-time

`ep07_part2_lesson/audio/voiceover_timed_master.wav` is the **only audio source** for the whole video: 48 kHz stereo 24-bit PCM, **168.800 s = 8,102,400 samples = 5064 frames**, 48,614,444 bytes, SHA-256 `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1`. It already contains the supplied normalised voice + 13 inserted 3.000 s countdown blocks + all **39 soft countdown ticks** + all **12 soft Q1–Q12 success chimes** (+ 0.300 s opening pad, 0.720 s tail). Loudness −14.41 LUFS, TP −3.76 dBFS.

- Copy it into `public/audio/` and mount **one** `<Audio src={staticFile('audio/voiceover_timed_master.wav')} />` at frame 0 (sample 0), at unity gain. Remove the template's P1 audio.
- Do **not** re-time, trim, normalise, compress, remix, or add any audio element, tick/chime track, music, ambience, TTS, buzzer or P1 VO. Do not substitute the original VO or any intermediate normalised file — the master is the only mix input.
- The master is frame-exact: sample 1600 = frame 1. Ticks are at each countdown digit frame (`3` = `countdown_start_frame`, `2` = +30, `1` = +60). Q1–Q12 chimes start at `countdown_end_frame` (= reveal frame). Q13 has **no** chime and **no** answer reveal.

### 13 questions and the decisive rules

Use `qa/timing_map.json` (`questions[0..12]`) and `qa/SCENE_PLAN.md`. Each question: marker speech → question speech → **90-frame (3.000 s) countdown** → reveal.

- **Q1–Q12:** on the reveal frame (`countdown_end_frame`: Q1 f688, Q2 f984, Q3 f1296, Q4 f1577, Q5 f1878, Q6 f2228, Q7 f2530, Q8 f2806, Q9 f3304, Q10 f3676, Q11 f3951, Q12 f4243) show the exact supplied Arabic answer from `answer_text` as the large hero, plus **only a green ✓ / right mark**. Show it on that frame, not later. The chime is already sounding then; answer speech follows at `answer_voice_start_frame`.
- **No red ✗/cross, no wrong-option highlight, no wrong buzzer, no “غلط” mark anywhere.** On Q9 (عاقل / غیر عاقل) and Q10 (مَنْ / مَا), both choices start neutral; at reveal highlight the correct option with the green ✓ and only dim/neutralise the other.
- **Q13 is comment-only:** after Q13 question speech and its 3.000 s countdown, at **f4754** show **only** the supplied comment CTA line 45 `اس کا جواب آپ کو کمنٹ میں لکھنا ہے۔` with a comment/phone/ink-bubble motif. **Never show a Q13 Arabic answer, any Arabic lesson text, a ✓, or a chime for Q13.** Never invent, write in code/comments/data, or hint the Arabic translation of the dog/camel conversation anywhere. Q13 ask scene may only show the supplied Urdu question lines plus dog/camel artwork with Urdu `؟`/`...` bubbles. `S_review_score` and `S_outro` also contain no Q13 answer; the only Arabic in the outro is the supplied `اِنْ شَاءَ اللّٰهْ` of line 47.
- **Countdown overlay:** exactly 90 frames each, 13 times. Large `3 → 2 → 1` digits at start / +30 / +60 with a depleting ring/medallion **overlaid on the still-readable question scene** — not a blank title card. No `0`, no extra ticks/countdowns.
- **Sub-part pauses:** L19 has three voiced words at f1892–1916, f1932–1952, f1970–1984 (`جَمَلٌ`, `فَرَسٌ`, `كَلْبٌ`) — reveal each animal/word with its voice. L29 interlude has two beats (f2879–2899, f2918–2954). L43 Q13 question has three clauses (f4430–4482, f4506–4518, f4534–4554) — animate dog/camel panels as a question only, no answer.
- **Scene plan:** 46 scenes covering `[0,5064)` contiguously. Scene ranges in `scene_plan.json` are **half-open** `[start, end)` → Remotion `<Sequence from={start} durationInFrames={end-start}>`. Speech/tick frames in `timing_map.json` are inclusive read positions. Hold frames (72 recommended for QA) are in the scene plan. Closing fade: deep emerald from f5044, black from f5055 to f5064; opening fade per template; audio tail untouched.

## 3. Visual direction — rich Ep07 style (not plain text strips)

Start from `ep07_part1_remotion_template/` (Remotion 4.0.553, React 18.3.1, GSAP 3.13.0, TS 5.7.3, local fonts/logo). Make a **new cloud working copy**, run `npm ci`, adapt Windows paths for Linux (`remotion.config.ts`, `package.json`, `scripts/stills.mjs`, `qa/encode_deliverable.py`, `NUL` → `/dev/null`). Keep the template components/lib/GSAP pattern, but replace all Part 1 content with **new Ep07 Part 2** timeline/scenes/art and the new master. The reference MP4 is **visual only** (no audio, no Part 1 lesson content). No GPU; CPU Chrome `swangle`, concurrency 1–4, watch RAM/disk.

Match the reference's premium full-screen look: emerald/gold animated girih background with golden bokeh, **crescents only — no star polygons**, **no inner circle/pearl inside crescents**, **glyph medallions = plain rings + glyph**, ornamental arches/pedestals/dais, hand-drawn faceless SVG props (pen, book, lantern, cushions, scales, comment bubble, phone), Amiri Arabic heroes with painted-ink centring, Noto Nastaliq Urdu karaoke/lines, gold/green capsules, sparkles as dots/crescents, exact header pill top and brand lockup bottom (`logo.jpg` + `آؤ عربی سیکھیں` / `Aao Arabi Seekhen`). Build **new animal SVG art** (camel, horse, dog) in the same ornamental style — no photos/emoji.

Per-question art cues are in `qa/SCENE_PLAN.md` (`art_hint_ur`) and brief section 5: Q1 pen on pedestal; Q2 book; Q3 arch/silhouette + `؟`; Q4 distant glowing object + `؟`; Q5 camel/horse/dog triptych; Q6 two facing portrait medallions for “میں”/“تم”; Q7 big-vs-small contrast; Q8 small-vs-big contrast; Q9 neutral عاقل/غیر عاقل scale or panels; Q10 neutral `مَنْ`/`مَا` choice medallions; Q11 horse + `؟`; Q12 horse on dais; Q13 dog + camel panels. Reveal scenes: huge Arabic answer hero (exact supplied text, Q5 staged by its three sub-parts), green ✓ seal, lit art/confetti crescents/dots. Q7 `كَبِيرٌ` visually big, Q8 `صَغِيرٌ` visually small. Q13 CTA: comment bubble/phone + Urdu line 45 only, no Arabic answer, no check.

**Ink/layout quality (all scenes):** centre every Arabic hero and every pill/plate/strip/card/chip/button/badge/label on **painted raster ink** (canvas `measureText` actualBoundingBox + `document.fonts.ready`), not CSS advance widths; balance margins on both axes (centre offset target ≤2–3 px on real pixels); balance multi-line blocks as a block; keep full ink boxes including Nastaliq/Amiri descenders and tails visible with **≥8 px real gap** to neighbours/box edges; position gold wash boxes from the same ink metrics. Wide answers (`جَمَلٌ، فَرَسٌ، كَلْبٌ۔`, `هَلْ هٰذَا فَرَسٌ؟`, `نَعَمْ، هٰذَا فَرَسٌ۔`) must fit with margins without colliding with art/check/brand or shrinking to illegibility. Display-only cleanup of Arabic-attached `۔` via `displayText()` is allowed; source tokens stay exact. No red in scene content.

## 4. QA gates (all must pass before delivery)

1. **Static audits in the working copy:** `npm run typecheck`; all 47 lines reconstructed codepoint-exact vs `script_supplied.txt`; title + header exact; U+0670/diacritics/quotes preserved; scene windows == `scene_plan.json` (46 scenes, 0–5064 contiguous, no overlap); countdown/tick/reveal/chime frames == `timing_map.json` (13 × 90f, 39 ticks, 12 chimes, Q13 none); Q13 guard (no Q13 answer constants/forms in any source; Q13 ask/countdown/CTA/review scene-specific content has no Arabic lesson script; outro only supplied `اِنْ شَاءَ اللّٰهْ`; no check mark/chime wired to Q13 CTA); no red ✗/wrong-mark component/string anywhere; GSAP target check; single audio element using only `voiceover_timed_master.wav`; composition ID new, 5064 frames, 1080×1920, 30 fps.
2. **Still proof + real-pixel audit:** render hold frames from `SCENE_PLAN.md` (all 72 recommended; at minimum all countdown holds, all reveals, intro, interlude, Q13 ask/CTA, review, outro) and audit **real page pixels**: header/brand safe boxes; stage content inside x 24–1056 and clear of brand; hero ink horizontal offset ≤1 px, vertical ≤1.5 px; every text box/plate label centred with real margins; no clipped/touching descenders (≥8 px gap); green check present on Q1–Q12 reveals; zero red-dominant/wrong pixels in scene content; Q13 ask/countdown/CTA/review holds contain no Arabic lesson ink and no check; countdown holds at +10 frames show correct digit 3/2/1 with readable question. View a contact sheet and fix every genuine issue before full render — a flagged audit is never a pass.
3. **Proof clip:** render ~first 20 s or Q1–Q2 cycle with master audio; verify on real frames: Q1 digit 3 at f598, 2 at f628, 1 at f658; f688 already answer + green ✓; Q1 answer voice f703–731; f745 Q2 ask; no clip/click, ticks/chime soft, all timing matches.
4. **Full render:** all 5064 frames at 1080×1920 30 fps, zero console errors; monitor the small cloud CPU/RAM. Do not use `-shortest`.
5. **Encode:** final MP4 H.264 **High@4.0**, yuv420p, BT.709 (primaries/transfer/matrix, tv), 30 fps CFR, **5064 frames**, **168.800 s**; AAC-LC 48 kHz stereo ~160 kb/s from `voiceover_timed_master.wav` at unity gain (no filters/fades/trim/cut); `-movflags +faststart`; **NO `-shortest`**. Aim **≤13.5 MiB** (14,155,776 B) and never exceed 14.0 MiB without asking the owner. Suggested: CRF18–20 master → 2-pass x264 `-preset slow` (or `veryslow`) `-b:v ~500k -maxrate 2000k -bufsize 4000k -g 60 -bf 2` (test `-tune animation`) + AAC 160k; if still over, trim video bitrate ~485–500k / simplify noisy motion, never text legibility. Check PSNR/SSIM vs master and inspect encoded stills of dense text scenes (Q5, Q11, Q12, Q13 ask) at full res.
6. **Independent final-file verification:** raw QA logs + `VERIFICATION_REPORT_Ep07_Part2.md` with: input hashes; static audit counts; hold stills count + 0 flagged; `ffprobe` (profile/level High@4.0, 1080×1920, yuv420p, bt709 tags, 30/1 fps, `nb_frames=5064`, video 168.800 s, container 168.800 s, AAC-LC 48 kHz stereo ~160 kb/s, sizes, bitrates); `moov` before `mdat`; full decode `ffmpeg -v error -i final.mp4 -f null -` exit 0 with empty stderr; loudness (≈ −14.4 LUFS, TP ≤ −3 dBFS); file size/bytes; final SHA-256; proof stills extracted **from the final MP4** at Q1 digit/reveal, Q5, Q13 CTA, review, outro; confirm tick/reveal/chime onsets in decoded final audio align with master (AAC delay tolerance only a few ms). State exact encode commands. Confirm no `-shortest` in any command.

## 5. Deliver back

Publish the final MP4 to a mobile-downloadable GitHub path (e.g. `cloud_outputs/final/Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`, never overwriting owner files) and reply with:

- clickable download link + GitHub link, final filename, byte size/MiB, SHA-256;
- exact frame count, video duration, container duration, resolution, fps, codecs/profile/level, audio bitrate, faststart status, full decode status, loudness/TP;
- static QA results, hold-still audit result (#frames, 0 flagged), proof-clip result, contact-sheet link, final report link;
- explicit confirmation: 13 countdowns/39 ticks/12 chimes, Q13 comment-only with no answer/✓/chime, no red ✗/wrong mark anywhere, only the timed master audio used, no `-shortest`, and size target met;
- any deviation or unresolved issue — be honest, never claim a flagged gate passed.

If a genuine lesson-content ambiguity appears, ask the owner before changing any content. Minor layout/CSS fixes are yours to solve on the cloud copy.
