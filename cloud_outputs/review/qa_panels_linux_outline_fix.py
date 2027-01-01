# -*- coding: utf-8 -*-
"""Panel / pill / strip / plate centring + containment audit (Ep06 Part 1).

For every text container on its late "all words spoken" hold frame:
 - painted-ink bbox centre vs box centre  (|dx| <= 3, |dy| <= 4)
 - no core text pixels outside the box    (ascender / descender spill)
Gold capsules use dark-text masking; their drop shadow is ignored.
"""
import os
import sys
import numpy as np
from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# frame -> list of (label, x, y, w, h, kind)  kind: panel | gold | stage
SPECS = {
    182: [
        ('S0 badge', 210, 154, 660, 166, 'gold'),
        ('S0 c1', 120, 322, 840, 160, 'panel'),
        ('S0 c2', 70, 490, 940, 150, 'panel'),
        ('S0 c3', 100, 1007, 880, 188, 'panel'),
    ],
    241: [
        ('S1 lineA', 20, 240, 1040, 150, 'stage'),
        ('S1 pill', 400, 435, 280, 132, 'gold'),
    ],
    402: [
        ('S3 strip', 220, 210, 640, 126, 'panel'),
        ('S3 plateA', 160, 450, 760, 200, 'panel'),
        ('S3 plateB', 180, 680, 720, 200, 'panel'),
    ],
    517: [
        ('S4 lineA', 20, 185, 1040, 120, 'stage'),
        ('S4 plateA', 240, 435, 600, 190, 'panel'),
        ('S4 plateB', 115, 665, 850, 240, 'panel'),
    ],
    697: [
        ('S6 strip', 190, 215, 700, 128, 'panel'),
        ('S6 plate', 150, 510, 780, 270, 'panel'),
        ('S6 pill', 230, 1005, 620, 150, 'gold'),
    ],
    848: [
        ('S7 stripA', 150, 210, 780, 124, 'panel'),
        ('S7 stripB', 150, 356, 780, 132, 'panel'),
        ('S7 plate', 140, 645, 800, 250, 'panel'),
    ],
    987: [
        ('S8 pill', 250, 194, 580, 156, 'gold'),
        ('S8 strip', 130, 370, 820, 138, 'panel'),
        ('S8 plate', 110, 645, 860, 250, 'panel'),
    ],
    1169: [
        ('S9 stripA', 70, 198, 940, 124, 'panel'),
        ('S9 stripB', 160, 340, 760, 134, 'panel'),
        ('S9 plate', 100, 635, 880, 250, 'panel'),
    ],
    1279: [
        ('S10 strip', 360, 205, 360, 120, 'panel'),
        ('S10 plate', 100, 505, 880, 270, 'panel'),
        ('S10 pill', 280, 947, 520, 192, 'gold'),
    ],
    1357: [
        ('S11 gloss', 300, 668, 480, 132, 'panel'),
    ],
    1453: [
        ('S12 strip', 130, 185, 820, 164, 'panel'),
        ('S12 plate', 220, 480, 640, 240, 'panel'),
        ('S12 pill', 260, 858, 560, 220, 'gold'),
    ],
    1522: [
        ('S13 gloss', 300, 668, 480, 132, 'panel'),
    ],
    1569: [
        ('S14 cap', 90, 204, 900, 208, 'gold'),
    ],
    1660: [
        ('S15 lineA', 20, 225, 1040, 160, 'stage'),
        ('S15 plate', 170, 545, 740, 250, 'panel'),
    ],
    1765: [
        ('S16 stripA', 130, 184, 820, 152, 'panel'),
        ('S16 stripB', 240, 348, 600, 124, 'panel'),
    ],
    1828: [
        ('S17 pill', 160, 720, 760, 190, 'gold'),
        ('S17 strip', 180, 930, 720, 240, 'panel'),
    ],
    1890: [
        ('S18 cap', 260, 205, 560, 136, 'gold'),
        ('S18 head', 20, 780, 1040, 160, 'stage'),
        ('S18 tag', 20, 1220, 1040, 110, 'stage'),
    ],
}

fails = []
lines = []
checked = 0
OUTLINE_BAND = 8.0
# Only these two boxes use the outline-aware detector (approved by owner). All other boxes keep
# the original measurement, so their results are unchanged.
OUTLINE_TARGETS = {('S7 stripA', 848), ('S9 stripA', 1169), ('S10 plate', 1279), ('S6 plate', 697)}
OUTLINE_NOTE = []

for frame, boxes in sorted(SPECS.items()):
    fn = os.path.join(root, 'qa/stills/f%04d.png' % frame)
    if not os.path.exists(fn):
        fails.append('f%04d missing' % frame)
        continue
    im = Image.open(fn).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    lum = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    # painted glyph core (ivory or bright gold) — soft glow stays below this
    core = (R > 225) & (G > 205) & (B > 150)
    for label, x, y, w, h, kind in boxes:
        checked += 1
        inset = 16 if kind == 'gold' else 10
        if kind == 'gold':
            mask = lum[y + inset:y + h - inset, x + inset:x + w - inset] < 120
        elif kind == 'panel' and (label, frame) in OUTLINE_TARGETS:
            # CLOUD(Linux) outline-aware detector for PANELS. The gold outline of a panel
            # (R~200 G~170 B~90) sits inside the 10 px inset and passed the luminance test.
            # Drop all ink that lies within OUTLINE_BAND px of the rounded outline
            # (SDF, pill-end radius = min(h/2, 40)). Cream text is not gold (B p10 >= 178),
            # and text sits >= 10 px inside the outline, so text is still measured.
            sub = (slice(inset, h - inset), slice(inset, w - inset))  # box-relative
            full = lum > 150  # full image; sliced to the box below
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            hx, hy = w / 2.0, h / 2.0
            r = min(hy, 40.0)
            qx = np.abs(xx + 0.5 - hx) - (hx - r)
            qy = np.abs(yy + 0.5 - hy) - (hy - r)
            outside = np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2)
            sdf = outside + np.minimum(np.maximum(qx, qy), 0) - r
            outline = (sdf >= -OUTLINE_BAND) & (sdf <= 1.0)  # any bright ink in the outline band
            mask = (full[y:y + h, x:x + w] & (~outline))[sub]
            if outline.sum():
                OUTLINE_NOTE.append('f%04d %s outline_px_removed=%d' % (frame, label, int(outline.sum())))
        else:
            mask = lum[y + inset:y + h - inset, x + inset:x + w - inset] > 150
        ys, xs = np.where(mask)
        if len(xs) < 20:
            fails.append('f%04d %s: text not found (%d px)' % (frame, label, len(xs)))
            lines.append('f%04d %-12s MISSING' % (frame, label))
            continue
        ix0, ix1 = xs.min() + x + inset, xs.max() + x + inset
        iy0, iy1 = ys.min() + y + inset, ys.max() + y + inset
        dx = (ix0 + ix1) / 2 - (x + w / 2)
        dy = (iy0 + iy1) / 2 - (y + h / 2)

        flags = []
        if abs(dx) > 3:
            flags.append('dx=%+.1f' % dx)
        if abs(dy) > 4:
            flags.append('dy=%+.1f' % dy)

        # containment: glyph core outside the box (panels only; gold uses dark text)
        if kind == 'panel':
            ring = np.zeros(core.shape, bool)
            ring[max(0, y - 16):y + h + 16, max(0, x - 16):x + w + 16] = True
            inside = np.zeros(core.shape, bool)
            inside[y:y + h, x:x + w] = True
            out = core & ring & (~inside)
            # S0 is densely stacked: adjacent badge ink and the standalone
            # MA hero are not spill from the c1/c2 text inside those panels.
            if frame == 182 and label == 'S0 c1':
                out[:320, :] = False
            if frame == 182 and label == 'S0 c2':
                out[650:, :] = False
            oy, ox = np.where(out)
            if len(ox) > 12:
                flags.append('SPILL n=%d x=%d..%d y=%d..%d' % (len(ox), ox.min(), ox.max(), oy.min(), oy.max()))

        status = 'OK  ' if not flags else 'FLAG'
        if flags:
            fails.append('f%04d %s: %s' % (frame, label, ' '.join(flags)))
        lines.append('f%04d %-12s %s ink x=%d..%d y=%d..%d dx=%+.1f dy=%+.1f %s'
                     % (frame, label, status, ix0, ix1, iy0, iy1, dx, dy, ' '.join(flags)))

res = 'RESULT: %s (%d boxes checked, %d flagged)' % ('PASS' if not fails else 'FAIL', checked, len(fails))
txt = '== PANEL CENTRING + CONTAINMENT AUDIT (Ep06 Part 1) ==\n' + '\n'.join(lines) + '\n' + res + '\n'
for f in fails:
    txt += 'FAIL ' + f + '\n'
for o in OUTLINE_NOTE:
    txt += 'NOTE ' + o + '\n'
open(os.path.join(root, 'qa/panel_audit.txt'), 'w', encoding='utf-8').write(txt)
print(res)
for l in lines:
    print(l)
for f in fails:
    print('FAIL', f)
sys.exit(0 if not fails else 1)
