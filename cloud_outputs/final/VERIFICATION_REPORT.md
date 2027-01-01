# Ep06 Part 1 (Aqil / Ghair Aqil) — Stage B Verification Report

Output: out/Aao_Arabi_Seekhen_Ep06_Part1_Aqil_Ghair_Aqil_Demo_1080x1920.mp4
Size: 14,069,681 B (13.42 MiB) — within 14.0 MiB limit
SHA-256: a52ec011d126eeba188048a458eba119bade72e4be0b75318396ca8768e4db74

## Specs (ffprobe)
- Video: H.264 High (profile 100) @ level 4.0, yuv420p, BT.709 (space/primaries/transfer), 1080x1920, 30 fps, 1898 frames, 63.2667 s, B-frames 2, ~1610 kbps
- Audio: AAC-LC (profile 1), 48 kHz, stereo, ~160 kbps, 63.266 s (decoded 63.275 s incl. pad), peak -3.73 dBFS, RMS -17.48 dBFS
- Container: +faststart (moov@32, mdat after), ffmpeg Lavf 61.7.100

## Checks
- Full video decode (ffmpeg -map 0:v -c:v rawvideo -f null): PASS, no errors
- Full audio decode: PASS
- verify_output.py (checker fixed in cloud copy, re-run, no re-render): RESULT PASS 0 fail, 18 PASS lines. Fixes: profile/level numeric comparison (100 = High, level 40 = 4.0; AAC profile 1 = LC); full decode now maps video with rawvideo output (bundled ffmpeg has no default null encoder); loudness uses loudnorm JSON (bundled ffmpeg has no ebur128). Result: integrated loudness -14.3 LUFS, LRA 3.1 LU, true peak -3.6 dBFS. Log: out/final/verify_output_rerun.txt
- qa_script.py: PASS 56/56
- check_gsap_targets.py: PASS
- Input hashes: script_final.txt B82F590F…5486D ✔; normalized VO 006032F8…7251 ✔; Ep07 reference 1DEAE076…C8B745 ✔ (visual reference only, no audio/footage used)
- Audio = only public/audio/voiceover_norm.wav (no music/SFX/ambience)
- Sample frame t=30 s checked visually: header, gold plate, outlined plate, logo render as expected.

## Render notes
- Master: CRF 18 intermediate (27.3 MB) kept at out/final/master_crf18_Ep06Part1.mp4
- Pass 1/2 x264 at 1600k target; render concurrency 1; ~737 s render; peak Chromium RSS ~1.8 GB, free RAM never below ~0.8 GB; no OOM.
- Remotion notice: shared-memory capture unavailable, fell back to encoded screenshots (cosmetic; output unaffected).
- Doubt-plate centring fixes (S0 c1–c3, S9, S12, S17) included; audits re-run after fix.

## Not done
- Contact sheet could not be generated (bundled ffmpeg lacks tile/fps filter); individual frames at 0/5/15/30/45/60 s are in out/final/frames/.
- Stage B outputs not committed to the repo.
