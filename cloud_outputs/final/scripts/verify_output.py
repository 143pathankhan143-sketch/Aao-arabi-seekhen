# -*- coding: utf-8 -*-
"""Technical verification of the rendered demo MP4 (ffprobe / full decode / loudness / faststart / size)."""
import json
import os
import re
import struct
import subprocess
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mp4 = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'out', 'Aao_Arabi_Seekhen_Ep06_Part1_Aqil_Ghair_Aqil_Demo_1080x1920.mp4')
fails = []
lines = []


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')


def check(name, cond, detail):
    (lines if cond else fails).append(('PASS ' if cond else 'FAIL ') + name + ': ' + detail)
    if not cond:
        lines.append('FAIL ' + name + ': ' + detail)


# ---------- ffprobe ----------
rc, out, err = run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4])
if rc != 0:
    print('ffprobe failed:', err)
    sys.exit(1)
info = json.loads(out)
v = next(s for s in info['streams'] if s['codec_type'] == 'video')
a = next(s for s in info['streams'] if s['codec_type'] == 'audio')
fmt = info['format']
size = os.path.getsize(mp4)
check('container', True, 'size=%d B (%.2f MiB)' % (size, size / 1048576.0))
check('video codec', v['codec_name'] == 'h264', '%s profile=%s level=%s' % (v['codec_name'], v.get('profile'), v.get('level')))
check('video profile High@4.0', str(v.get('profile')) in ('High', '100') and int(v.get('level', 0)) == 40, 'profile=%s level=%s' % (v.get('profile'), v.get('level')))
check('resolution 1080x1920', v['width'] == 1080 and v['height'] == 1920, '%dx%d' % (v['width'], v['height']))
check('pixel format yuv420p', v['pix_fmt'] == 'yuv420p', v['pix_fmt'])
check('color bt709', v.get('color_space') == 'bt709' and v.get('color_primaries') == 'bt709' and v.get('color_transfer') == 'bt709',
      'space=%s primaries=%s transfer=%s range=%s' % (v.get('color_space'), v.get('color_primaries'), v.get('color_transfer'), v.get('color_range')))
check('frame rate 30 fps', v['avg_frame_rate'] == '30/1' and v['r_frame_rate'] == '30/1', 'avg=%s r=%s' % (v['avg_frame_rate'], v['r_frame_rate']))
nf = int(v.get('nb_frames', 0))
check('frame count 1898', nf == 1898, 'nb_frames=%d' % nf)
vdur = float(v.get('duration', 0))
check('video duration 63.267 s', abs(vdur - 1898 / 30.0) < 0.05, 'video=%.4f s format=%.4f s' % (vdur, float(fmt['duration'])))
check('audio codec AAC-LC', a['codec_name'] == 'aac' and str(a.get('profile')) in ('LC', '1'), '%s profile=%s' % (a['codec_name'], a.get('profile')))
check('audio 48 kHz stereo', int(a['sample_rate']) == 48000 and int(a['channels']) == 2, '%s Hz, %s ch, %s bps' % (a['sample_rate'], a['channels'], a.get('bit_rate')))
adur = float(a.get('duration', 0))
check('audio duration ~63.25-63.27 s', 63.15 <= adur <= 63.30, 'audio=%.4f s' % adur)
check('bitrate', True, 'video=%s bps overall=%s bps' % (v.get('bit_rate'), fmt.get('bit_rate')))

# ---------- faststart: moov before mdat ----------
def boxes(path):
    res = []
    with open(path, 'rb') as f:
        off = 0
        n = os.path.getsize(path)
        while off + 8 <= n:
            f.seek(off)
            hdr = f.read(8)
            sz, typ = struct.unpack('>I4s', hdr)
            if sz == 1:
                sz = struct.unpack('>Q', f.read(8))[0]
            elif sz == 0:
                sz = n - off
            res.append((typ.decode('latin1'), off, sz))
            if sz < 8:
                break
            off += sz
    return res
bx = boxes(mp4)
order = [(t, o) for t, o, s in bx if t in ('ftyp', 'moov', 'mdat', 'free')]
moov = next((o for t, o, s in bx if t == 'moov'), None)
mdat = next((o for t, o, s in bx if t == 'mdat'), None)
check('faststart (moov before mdat)', moov is not None and mdat is not None and moov < mdat, 'top boxes: ' + ', '.join('%s@%d' % (t, o) for t, o, s in bx[:6]))

# ---------- full decode ----------
rc, out, err = run(['ffmpeg', '-v', 'error', '-i', mp4, '-map', '0:v:0', '-c:v', 'rawvideo', '-f', 'null', '-'])
rc2, out2, err2 = run(['ffmpeg', '-v', 'error', '-i', mp4, '-map', '0:a:0', '-f', 'null', '-'])
rc = rc or rc2; err = err + err2
check('full decode', rc == 0 and err.strip() == '', 'exit=%d stderr=%r' % (rc, err.strip()[:200]))

# ---------- loudness ----------
rc, out, err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', mp4, '-map', '0:a', '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'])
# loudnorm (bundled ffmpeg has no ebur128) prints a JSON block to stderr
_blk = err[err.rfind('{'):err.rfind('}') + 1] if '{' in err else ''
try:
    _j = json.loads(_blk)
    mI, mA, mP = [_j['input_i']], [_j['input_lra']], [_j['input_tp']]
except Exception:
    mI = mA = mP = []
if mI and mA and mP:
    I, LRA, TP = float(mI[-1]), float(mA[-1]), float(mP[-1])
    check('loudness ~ -14 LUFS', -15.5 <= I <= -13.5, 'I=%.1f LUFS LRA=%.1f LU TP=%.1f dBFS' % (I, LRA, TP))
    check('true peak <= -1 dBFS', TP <= -1.0, 'TP=%.1f dBFS' % TP)
else:
    fails.append('FAIL loudness parse: ' + err[-400:])

# ---------- size target ----------
check('size <= 14.0 MiB', size <= 14.0 * 1048576, '%.2f MiB' % (size / 1048576.0))

txt = '== OUTPUT VERIFICATION: %s ==\n' % mp4 + '\n'.join(lines) + '\nRESULT: %s (%d fail)\n' % ('PASS' if not fails else 'FAIL', len(fails))
open(os.path.join(root, 'qa/output_verification.txt'), 'w', encoding='utf-8').write(txt)
print('RESULT:', 'PASS' if not fails else 'FAIL', '(%d fail)' % len(fails))
for l in lines:
    print(l)
sys.exit(0 if not fails else 1)
