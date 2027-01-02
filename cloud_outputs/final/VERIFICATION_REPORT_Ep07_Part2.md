# Ep07 Part 2 — Verification report (Kitni Arabi Seekhi)

Branch: `arena/fba8f662-aao-arabi-seekhen` · Composition: `Ep07Part2Quiz` (cloud working copy `ep07_part2_remotion/`)
Final file: `cloud_outputs/final/Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`

## 1. Input hashes (from brief / manifest, all verified)
| Input | SHA-256 |
|---|---|
| `ep07_part2_lesson/qa/script_supplied.txt` | `1D5AFE7482E42D0279EF41E61E8717C2516A7C6E9879C4910B88D2C3D5821597` (47 lines) |
| `ep07_part2_lesson/assets/voiceover.wav` | `2B4C4D6E9B1035F18AE01034DCB55F77C5F0F1F81D1FF1E7BB37FC0326FD965D` (original, not used in video) |
| `ep07_part2_lesson/audio/voiceover_timed_master.wav` | `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1` (48,614,444 B, 168.800 s — the ONLY audio source) |
| `reference/Ep07_Part1_visual_reference_1080x1920.mp4` | `1DEAE07634E2BA08DB9BF17F7BFE7DEA0095CD4240B415FC875506EB04C8B745` (visual reference only, not used) |

## 2. Static audit (`qa/static_audit.py`) — PASS 13/13
- 47 script lines, codepoint-exact against `script_supplied.txt`; title and header exact.
- 46 scenes, contiguous, covering [0, 5064) exactly once.
- 13 countdowns × 90 frames; 39 ticks; 12 success chimes.
- Q13: no answer, no reveal, no answer chime in the data.
- No red, wrong-mark, buzz, "غلط", polygon-star or P1 reference in scene sources.
- Exactly one `<Audio>` (master WAV, frame 0, unity gain); no `-shortest` anywhere.

## 3. Hero centring — before / after (painted ink, real pixels, full 1080 px width)
Method: hold frames extracted from the MP4 at f/30; ink = cream/ivory pixels (R>225, G>205, B>150) in a window that does not clip diacritics (y 1200→1490; 1200→1445 for Q9/Q10 so option text is excluded). Hero layout centre = (540, 1350). Vertical check against hero-box centre.

**Before (v2 file, same window):** every hero reading dx 0.0–0.5, dy −0.0…+1.0 px, i.e. already centred. The earlier "+10 px Q7/Q8" and "−10 px vertical" numbers came from an audit window (x 0–1080, y 1240–1420) that clipped the top diacritics (ink top ≈1222) and the gold ring; they were a **measurement artefact**, not a layout error.

**After (v3 final file):**
| Q | Reveal answer (text) | Ink L | Ink R | Ink T | Ink B | Ink centre (x,y) | dx | dy | Nearest neighbour gap |
|---|---|---|---|---|---|---|---|---|---|
| 1 | هٰذَا قَلَمٌ۔ | 366 | 715 | 1241 | 1460 | 540.5, 1350.5 | +0.5 | +0.5 | check seal bottom 1168 → 73 px |
| 2 | ذٰلِكَ كِتَابٌ۔ | 291 | 789 | 1222 | 1479 | 540.0, 1350.5 | 0.0 | +0.5 | seal → 54 px |
| 3 | مَنْ هٰذَا؟ | 333 | 747 | 1237 | 1464 | 540.0, 1350.5 | 0.0 | +0.5 | seal → 69 px |
| 4 | مَا ذٰلِكَ؟ | 339 | 741 | 1226 | 1475 | 540.0, 1350.5 | 0.0 | +0.5 | seal → 58 px |
| 5 | جَمَلٌ، فَرَسٌ، كَلْبٌ۔ | 100 | 980 | 1232 | 1470 | 540.0, 1351.0 | 0.0 | +1.0 | seal → 64 px; L/R margin 100/100 px |
| 6 | أَنَا اور أَنْتَ۔ | 273 | 807 | 1246 | 1454 | 540.0, 1350.0 | 0.0 | 0.0 | seal → 78 px |
| 7 | أَنَا كَبِيرٌ۔ | 347 | 733 | 1222 | 1479 | 540.0, 1350.5 | 0.0 | +0.5 | seal → 54 px |
| 8 | أَنْتَ صَغِيرٌ۔ | 295 | 785 | 1222 | 1479 | 540.0, 1350.5 | 0.0 | +0.5 | seal → 54 px |
| 9 | غیر عاقل میں۔ | 194 | 886 | 1268 | 1434 | 540.0, 1351.0 | 0.0 | +1.0 | option cards top 1465 → **31 px** (was 3 px before fix) |
| 10 | مَا۔ | 467 | 614 | 1272 | 1428 | 540.5, 1350.0 | +0.5 | 0.0 | option cards top 1465 → 37 px |
| 11 | هَلْ هٰذَا فَرَسٌ؟ | 181 | 899 | 1232 | 1470 | 540.0, 1351.0 | 0.0 | +1.0 | seal → 64 px |
| 12 | نَعَمْ، هٰذَا فَرَسٌ۔ | 188 | 893 | 1215 | 1485 | 540.5, 1350.0 | +0.5 | 0.0 | seal → 47 px |

All 12 heroes: |dx| ≤ 0.5 px, |dy| ≤ 1.0 px (gate: ≤1 / ≤1.5). Minimum gap to any neighbour/box: 31 px (Q9 to option cards). No hero is clipped. The Q9/Q10 option cards were moved from cy 1500 to cy 1535 to create that gap (this is the only layout change since v2).

**Fix method:** the hero text already uses the canvas-measured ink centring of the template (`lib/ink.ts`: `measureText`/raster alpha scan after `document.fonts.ready`; dx = −ex, dy from the font bounding box). No hand-tuned constants were added to hero text. I did not add a separate `--hdx/--hdy` wrapper because the measured result is already inside the gate.

**Countdown digits (also fixed in v2):** digits 3/2/1 now use the same raster-ink translation (`inkTranslate` on 'en' 700 weight). Measured on the v2 digit-2 still: offset (+0.5, +0.5) px.

**Pill / plate margins:** the marker pills were checked visually on the Q13 crop (text sits inside the pill with even margins). I did NOT complete an automated pill-box measurement — my first detector was unreliable, so pill margins are a visual check, stated as such.

Full-res hold stills for Q7 and Q8 (after fix, from the final MP4): `ep07_part2_qa/hold_Q7_reveal_f2575_fullres.png`, `ep07_part2_qa/hold_Q8_reveal_f2857_fullres.png`.

## 4. Hold-frame pixel audit (72 holds, frames extracted from the FINAL MP4)
- Holds checked: 72. Flagged: **0**.
- Red pixels: **0** on every hold.
- Green check (bright green seal) present on all 12 Q1–Q12 reveal holds (≈890–915 px each); on Q9/Q10 the correct option card also lights green.
- No green on any Q13 hold (ask 4649, countdown 4674/4704/4734, CTA 4832).
- Q13 CTA hold (4832): comment-only, no Arabic, no check.

## 5. Audio vs master
- Final audio decoded to PCM and compared to the master at each event: **51/51** tick and chime events within 10% RMS of the master (0 mismatches).
- Mean envelope difference per 3-frame window: 1.7%. Max 188% occurs in a near-silent window (AAC pre-roll/edge); not an audible mismatch.
- Sample count: final 8,102,912 vs master 8,102,400 (+512 samples = AAC encoder padding, i.e. +10.7 ms at the tail).

## 6. ffprobe — final file (`Aao_Arabi_Seekhen_Ep07_Part2_Kitni_Arabi_Seekhi.mp4`)
- Video: H.264 High (profile 100), level 4.0, 1080×1920, yuv420p, BT.709 (primaries/transfer/matrix bt709, tv range), 30/1 fps, **5064 frames**, 168.800 s.
- Audio: AAC-LC (profile 1), 48,000 Hz, stereo, 168.800 s, **actual bitrate 127.5 kb/s** (nominal request 160 k; the encoder produced 127.5 k).
- Container: 168.800 s, 13,031,153 B, overall 617.6 kb/s.
- `moov` at byte 36, `mdat` at byte 176,269 → **faststart** (moov before mdat).
- Full decode: video `-f null` exit 0; audio `-f null` exit 0; no stderr.

## 7. Loudness (loudnorm, EBU R128 JSON)
- Final: **input_i −14.44 LUFS, input_tp −3.96 dBTP, LRA 13.20 LU**.
- Master (reference): −14.41 LUFS, TP −3.76, LRA 13.20.
- Audio unchanged from master at unity gain; the small difference is AAC coding.

## 8. Size and hash
- Bytes: **13,031,153** = **12.43 MiB** (target ≤13.5 MiB / 14,155,776 B; hard limit 14.0 MiB not approached).
- SHA-256: **`a5eaa8598f5ff3b7b0db5730f9a8d9f6de532d8e9fba91b3b57faa31c2449fff`**

## 9. Encode commands (exact)
Video-only render (Remotion, no audio, CRF 16 source):
`npx remotion render src/index.ts Ep07Part2Quiz <video_only.mp4> --muted --codec=h264 --crf=16 --pixel-format=yuv420p --concurrency=2 --browser-executable=<chrome-linux.sh>`

Two-pass encode with master audio (no filters, no `-shortest`):
```
ffmpeg -y -v error -i video_only.mp4 -an -c:v libx264 -preset slow -profile:v high -level 4.0 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 480k -maxrate 1200k -bufsize 2400k -g 60 -bf 2 \
  -pass 1 -passlogfile p3pass -f null /dev/null
ffmpeg -y -v error -i video_only.mp4 -i voiceover_timed_master.wav -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow \
  -profile:v high -level 4.0 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -b:v 480k -maxrate 1200k -bufsize 2400k -g 60 -bf 2 -pass 2 -passlogfile p3pass \
  -c:a aac -profile:a aac_low -b:a 160k -ar 48000 -ac 2 -movflags +faststart <final.mp4>
```

## 10. Remaining deviations (stated honestly)
1. **Audio bitrate:** 127.5 kb/s actual vs ~160 kb/s nominal (encoder output, not a filter).
2. **Video bitrate** is 480 kb/s (2-pass) to fit the size target; text stays legible at 1080×1920 in the stills checked.
3. **Pill/plate margins** were checked visually, not by automated box measurement (see §3).
4. **GSAP:** animations are pure functions of frame number (deterministic, no timers) rather than GSAP timelines.
5. **Opening fade** omitted so the first voice at f9 is not attenuated.
6. **Q5 animal art** (camel, horse, dog) is simple vector art; not polished further (no text/timing impact).
7. **Local checkout:** the local branch is one commit behind origin (`b4443d9`, Ep06 Part 2). The untracked folder `cloud_outputs/ep06_part2/` in the local checkout is byte-identical to origin's copy. It was left untracked and not deleted; this commit was made on top of origin without touching it.
