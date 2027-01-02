# Ep07 Part 2 — cloud inputs (`آپ نے کتنی عربی سیکھی؟`)

Download **all three ZIPs** and extract them into the **same directory**. They merge into `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/`.

1. [Ep07 Part 2 project inputs — brief, prompt, authoritative script/timing/scene plan, Ep07 P1 Remotion template, manifest](Aao_Arabi_Seekhen_Cloud_Ep07P2_01_Project.zip)
2. [Ep07 Part 2 audio — untouched original VO and the ready-to-use 168.800 s timed master WAV (the single audio source)](Aao_Arabi_Seekhen_Cloud_Ep07P2_02_Voiceover.zip)
3. [Ep07 Part 1 visual reference video + reference notes (visual only)](Aao_Arabi_Seekhen_Cloud_Ep07P2_03_Ep07_Reference.zip)

Then read:

- [`CLOUD_RENDER_BRIEF_Ep07_Part2.md`](CLOUD_RENDER_BRIEF_Ep07_Part2.md) — full build brief, rules, QA gates, encode specs.
- [`CLOUD_PROMPT_Ep07_Part2.md`](CLOUD_PROMPT_Ep07_Part2.md) — paste-ready cloud prompt.
- `ep07_part2_lesson/README.md` — lesson/audio rules + question quick table.
- `ep07_part2_lesson/qa/TIMING_MAP.md` / `qa/SCENE_PLAN.md` — 47 lines, 13 questions, 46 scenes.

## At a glance

- **Lesson title (locked):** `سبق نمبر ۷، حصہ دوم — آپ نے کتنی عربی سیکھی؟`
- **House header:** `آسان عربی — سبق نمبر 7 — حصہ 2`
- **Video:** 1080×1920, 30 fps, **5064 frames = 168.800 s**, H.264 High@4.0 yuv420p BT.709, AAC-LC 48 kHz stereo ~160 kb/s, `+faststart`, aim ≤13.5 MiB, **no `-shortest`**.
- **Audio master (use as-is):** `ep07_part2_lesson/audio/voiceover_timed_master.wav` — voice + 13 × 3.000 s countdowns + 39 soft ticks + 12 Q1–Q12 success chimes; no music/ambience/TTS/buzzer. SHA-256 `92725C21CE1BED3EA82C9B3C483E8A3A4699F4A5A3EFB3C4BB1087A706A908C1`.
- **13 questions:** Q1–Q12 show the supplied Arabic answer + green ✓ + chime; **Q13 is comment-only** — never show a Q13 answer, ✓ or chime. **No red ✗/wrong mark anywhere.**
- **Cloud agent:** build a new Remotion composition on a new cloud working copy; this package supplies inputs/template only. Do not modify owner originals. The laptop does no rendering.

Unpacked inputs are read-only reference. Verify hashes with `sha256sum -c manifest/INPUT_SHA256.txt` from inside `Aao_Arabi_Seekhen_Ep07_Part2_Cloud/` before starting.
