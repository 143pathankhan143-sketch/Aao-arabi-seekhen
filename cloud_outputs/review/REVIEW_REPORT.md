# Ep06 Part 1 — Stage A review report (Linux cloud copy, updated)

**Status:** S10 and S6 plate text centred as approved. Full 1898-frame render NOT started. Stage B NOT approved.

## S6 plate fix (frame 697, vertical centring only)
- File: S6 plate `WordPanel` in `src/scenes/PartB.tsx` (AqilDef). Added `nudgeY={24}`. Words, timing, font size (86), horizontal position and everything else unchanged. Patch: `S6_plate_fix.patch`.
- Hold frame f0697, painted ink, gold outline excluded:

| Measure | Before | After |
|---|---|---|
| Vertical centre offset | −24.5 px | −0.5 px |
| Top margin to plate inner edge | 14 px | 38 px |
| Bottom margin to plate inner edge | 62 px | 38 px |
| Horizontal centre offset | +2.5 px | +2.5 px (unchanged, not in scope) |
| Left / right margin | 149 / 143 px | 149 / 143 px (unchanged) |

- Full-size after still: `S6_aqilDef_f0697_after_full.png`.
- Animated frames f0640, f0660, f0680: text reveals right to left. Vertical centre is stable from f0660 onward. No text enters the 8 px outline band on any sampled frame.

## Audits (19 hold stills, 1080×1920)
| Audit | Result |
|---|---|
| `qa_script.py` | PASS 56/56 |
| `check_gsap_targets.py` | PASS |
| `tsc --noEmit` | PASS |
| `qa_pixels.py` | PASS 19/19, 0 flags |
| `qa_panels.py` (42 containers) | **PASS 42/42, 0 flags** |

- Outline-aware detector now covers 4 boxes: S6 plate, S7 stripA, S9 stripA, S10 plate. These exclude ink within 8 px of the rounded outline. The other 38 boxes use the original measurement, unchanged.

## Other scenes unchanged
- All 19 hold stills re-rendered. Compared with the pre-fix set: only f0697 (S6) and f1279 (S10) changed. The other 17 are byte-identical (SHA-256).

## Open notes (not changed)
- Possible vertical offsets on other plates (S0 c1–c3, S9 plate, S12 plate, S17 strip) came from an experimental whole-panel measure, not the official audit. They are NOT verified and are unchanged. Each needs its own measurement before any change.
- `check_protected.py` cannot run on this Linux copy (it expects Windows paths). The laptop-file hashes are unverified.

## Stage B (not approved)
- Encode plan: H.264 High@4.0, yuv420p, BT.709, 30 fps, 2-pass at 1,600 kb/s video; AAC-LC 48 kHz stereo 160 kb/s; audio padded/trimmed to 63.2667 s; no `-shortest`. Expected ≈13.3 MiB.
- Full render starts only after your explicit permission.
