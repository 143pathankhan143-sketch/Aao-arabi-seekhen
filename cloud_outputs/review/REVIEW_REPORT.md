# Ep06 Part 1 — Stage A review report (Linux cloud copy, updated)

**Status:** S10 plate text fixed as approved. Full 1898-frame render NOT started. Stage B NOT approved.

## S10 plate fix (only change to the design)
- File: S10 plate `WordPanel` in `src/scenes/PartB.tsx`. Added `nudgeX={-20} nudgeY={20}`, using the existing painted-ink centring correction. Words, timing, font size (62) and the rest of the design are unchanged. Patch: `S10_plate_fix.patch`.
- Hold frame 1279, painted ink (gold outline excluded):

| Measure | Before | After |
|---|---|---|
| Horizontal centre offset | +19.5 px | 0.0 px |
| Vertical centre offset | −20 px | 0.0 px |
| Left margin to plate inner edge | 50 px | 30 px |
| Right margin to plate inner edge | 10 px | 29 px |
| Top / bottom margin | 41 / 80 px | 61 / 60 px |

- Full-size after still: `S10_therefore_f1279_after_full.png`.
- Animated gold-word frames (`s10_anim_f1231.png`, `s10_anim_f1236.png`): right margin stays 29 px through the reveal. Frames 1200–1279 have no cream or gold text inside the 8 px outline band.

## Audits (19 hold stills, 1080×1920)
| Audit | Result |
|---|---|
| `qa_script.py` | PASS 56/56 |
| `check_gsap_targets.py` | PASS |
| `tsc --noEmit` | PASS |
| `qa_pixels.py` | PASS 19/19, 0 flags |
| `qa_panels.py` (42 containers) | **PASS 42/42, 0 flags** |

- Outline-aware detector now covers 3 boxes: S7 stripA, S9 stripA, S10 plate. These exclude ink within 8 px of the rounded outline. The other 39 boxes use the original measurement.

## Other scenes unchanged
- Re-rendered all 19 hold stills. The 18 non-S10 stills are byte-identical to the previous set (SHA-256 checked). Only f1279 changed.

## Open notes (not changed)
- S6 plate text sits about 24 px above centre on its hold frame (f0697). The original audit reports it as a flag, and I have not changed it, because you asked to keep other scenes unchanged. Same with the other vertical offsets in the panel audit (S0 c3, S9 plate).
- `check_protected.py` cannot run here (Windows paths). The laptop-file hashes are unverified.

## Stage B (not approved)
- Encode plan: H.264 High@4.0, yuv420p, BT.709, 30 fps, 2-pass at 1,600 kb/s video; AAC-LC 48 kHz stereo 160 kb/s; audio padded/trimmed to 63.2667 s; no `-shortest`. Expected ≈13.3 MiB.
- Full render starts only after your explicit permission.
