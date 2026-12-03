# Turns a record.mjs capture into the seamless UI loop that scene.py renders:
# re-times it to constant 30 fps at 1920x1080, finds each visible page switch
# (the biggest frame change shortly after its key press) and cuts the first
# loopSeconds. The seam is a hard cut: on the Room spectrum it reads as one more
# hit, where a crossfade would ghost two sets of bars over each other.
#
# Usage: python scripts/promo/loop.py <recDir> <loopDir> [loopSeconds]
# Writes <loopDir>/s0001.jpg.. and <loopDir>/cuts.json.
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

rec, loop = (os.path.abspath(a) for a in sys.argv[1:3])
L = float(sys.argv[3]) if len(sys.argv) > 3 else 24.0
FPS = 30


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


tmp = tempfile.mkdtemp()
try:
    cfr = os.path.join(tmp, 'c%04d.jpg')
    ffmpeg('-f', 'concat', '-safe', '0', '-i', os.path.join(rec, 'frames.ffconcat'),
           '-vf', f'fps={FPS},scale=1920:1080:flags=lanczos', '-q:v', '2', '-start_number', '0', cfr)

    stats = os.path.join(tmp, 'deltas.txt')
    ffmpeg('-start_number', '0', '-i', cfr, '-vf',
           f"scale=480:-1,format=gray,tblend=all_mode=difference,signalstats,"
           f"metadata=print:key=lavfi.signalstats.YAVG:file='{stats.replace(os.sep, '/').replace(':', chr(92) + ':')}'",
           '-f', 'null', '-')
    # tblend output frame n is the difference between source frames n and n+1.
    deltas = [float(m) for m in re.findall(r'YAVG=([\d.]+)', open(stats).read())]

    cuts = []
    for p in json.load(open(os.path.join(rec, 'presses.json'))):
        if p['label'] == 'end':
            continue
        lo = int(p['t'] * FPS)
        hi = min(len(deltas), lo + int(0.8 * FPS))
        n = max(range(lo, hi), key=lambda i: deltas[i])
        cuts.append({'label': p['label'], 't': round((n + 1) / FPS, 3), 'press': round(p['t'], 3)})

    if os.path.isdir(loop):
        shutil.rmtree(loop)
    os.makedirs(loop)
    for n in range(round(L * FPS)):
        shutil.copyfile(os.path.join(tmp, f'c{n:04d}.jpg'), os.path.join(loop, f's{n + 1:04d}.jpg'))
    json.dump(cuts, open(os.path.join(loop, 'cuts.json'), 'w'), indent=2)
    print(json.dumps(cuts))
finally:
    shutil.rmtree(tmp, ignore_errors=True)
