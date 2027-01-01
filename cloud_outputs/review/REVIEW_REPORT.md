# Ep06 Part 1 — Stage A review report (Linux cloud copy)

**Status:** Stage A review updated. Full 1898-frame render NOT started. Waiting for owner permission.

## Frame checks
- **1178 / 1182:** mid-entry of the S10 "اسی لیے" pill and text. The blank lesson area is the intended entry animation.
- **1279:** S10 hold frame. Header, plate, gold pill, ? medallion and logo all render as designed.

## Automated audits (19 hold stills, 1080×1920)
| Audit | Result |
|---|---|
| `qa_script.py` (script audit, bird guard) | PASS 56/56 |
| `check_gsap_targets.py` | PASS |
| `tsc --noEmit` | PASS |
| `qa_pixels.py` (edges, header, brand, hero centring) | PASS 19/19, 0 flags |
| `qa_panels.py` (42 text containers) | **PASS 42/42, 0 flags** |

### What changed in the panel audit (approved option b)
- Only two boxes use a new outline-aware detector: f0848 S7 stripA and f1169 S9 stripA. The detector removes all bright ink within 8 px of the rounded outline. Text sits at least 10 px inside, so it is still measured.
- The other 40 boxes keep the original measurement. Their numbers are identical to the baseline.
- Changed script: `qa_panels_linux_outline_fix.py` in this folder.
- Results for the two target boxes: S7 stripA dx = 0.0 px (was −63.5); S9 stripA dx = −0.5 px (was −50).

## Finding the audit does NOT catch: S10 plate text is off-centre
- Box: f1279, plate x=100..980.
- With the outline removed, the text spans x=150..969. Its centre is +19.5 px right of the plate centre.
- Visually (crop checked), the start of "کسی" reaches the plate's right edge, while the left margin is about 44 px.
- The original audit passed this box only because the left gold outline was counted as ink. The audit is therefore unreliable for this box.
- **Not changed:** this needs your decision. Options: reduce the font size or add line spacing for this plate, or move the text. Any change will alter the S10 design, so I have not made it.

## Visual review
- Contact sheet of all 19 hold frames: `contact_sheet_19_scenes.jpg`. I checked all 19. The distant-bird answer is not shown on S15.
- The 19 full-size stills are in the cloud preview (port 8088), not in Git.

## Other checks
- `check_protected.py` cannot run on this Linux copy (it expects Windows paths). The 16 laptop-file hashes cannot be verified here.
- The four input hashes (script, original VO, normalised VO, Ep07 reference) all match.

## Stage B (not approved)
- Encode plan: H.264 High@4.0 yuv420p BT.709 30 fps, two-pass 1,600 kb/s video, AAC-LC 48 kHz stereo 160 kb/s, audio padded or trimmed to 63.2667 s, no `-shortest`. Expected ≈13.3 MiB.
- Do not start the full render until the S10 plate issue is decided and you give explicit permission.
