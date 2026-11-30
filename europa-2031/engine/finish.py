"""After rendering: mux audio, cut TikTok parts, chapters, thumbnail, cover, zip.
usage: python3 finish.py"""
import json, os, subprocess, zipfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

OUTD = 'out'
os.makedirs(OUTD, exist_ok=True)
TL = json.load(open('timeline.json'))
LN = {x['id']: x for x in TL['lines']}


def run(*a):
    subprocess.run(a, check=True)


# long video
run('ffmpeg', '-y', '-loglevel', 'error', '-i', 'video_h.mp4', '-i', 'audio/mix.wav', '-c:v', 'copy', '-c:a', 'aac',
    '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5', '-shortest', f'{OUTD}/europa2031_ep01_16x9.mp4')

# parts: same ranges as the renderer
import importlib.util, sys
sys.argv = ['x', 'v', '/dev/null']
for n in range(1, 7):
    v = f'part{n}_v.mp4'
    if not os.path.exists(v): continue
    rng = json.load(open(f'part{n}.json'))
    t0, t1 = rng['t0'], rng['t1']
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', v, '-ss', f'{t0:.3f}', '-to', f'{t1:.3f}', '-i', 'audio/mix.wav',
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-af', f'loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={max(0, t1 - t0 - 0.6):.2f}:d=0.6',
        '-shortest', f'{OUTD}/europa2031_ep01_part{n}_9x16.mp4')

# chapters
def mmss(t):
    t = int(t); return f'{t // 60:02d}:{t % 60:02d}'


ch = ['00:00 Cold open: 03:12 a.m.']
for x in TL['lines']:
    if x['kind'] == 'chapter':
        m = x['meta']; ch.append(f"{mmss(x['start'])} Chapter {m['num']} · {m['title'].title()} ({m['when']})")
open(f'{OUTD}/chapters.txt', 'w').write('\n'.join(ch) + '\n')
txt = open('upload_texts.txt').read()
a = txt.index('00:00 Cold open'); b = txt.index('(chapter times are filled in chapters.txt)')
txt = txt[:a] + '\n'.join(ch) + '\n' + txt[b + len('(chapter times are filled in chapters.txt)') + 1:]
open(f'{OUTD}/upload_texts.txt', 'w').write(txt)

# thumbnail (1280x720) and TikTok cover (1080x1920) from rendered frames
F = 'assets/Oswald.ttf'


def font(sz):
    f = ImageFont.truetype(F, sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f


def stroke_text(d, xy, s, sz, fill, anchor='la'):
    d.text(xy, s, font=font(sz), fill=fill, stroke_width=max(3, sz // 18), stroke_fill=(0, 0, 0), anchor=anchor)


im = Image.open('thumb_base.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im = Image.fromarray((np.asarray(im).astype(np.float32) * 1.08).clip(0, 255).astype(np.uint8))
d = ImageDraw.Draw(im)
stroke_text(d, (48, 40), 'WW3 STARTED', 120, (255, 255, 255))
stroke_text(d, (48, 168), 'HERE', 150, (235, 64, 52))
d.rectangle([48, 640, 470, 690], fill=(150, 20, 20))
d.text((62, 646), 'EUROPA 2031 · EP. 1', font=font(36), fill=(255, 255, 255))
im.save(f'{OUTD}/thumbnail_youtube_1280x720.jpg', quality=92)

im = Image.open('cover_base.png').convert('RGB')
d = ImageDraw.Draw(im)
stroke_text(d, (540, 300), 'WORLD WAR III', 130, (255, 255, 255), 'ma')
stroke_text(d, (540, 450), 'STARTED HERE', 130, (235, 64, 52), 'ma')
stroke_text(d, (540, 1640), 'PART 1', 110, (255, 255, 255), 'ma')
im.save(f'{OUTD}/cover_tiktok_1080x1920.jpg', quality=92)

# zip
with zipfile.ZipFile('europa2031_ep01.zip', 'w', zipfile.ZIP_STORED) as z:
    for f in sorted(os.listdir(OUTD)):
        z.write(os.path.join(OUTD, f), f)
print('zip', os.path.getsize('europa2031_ep01.zip') // 1e6, 'MB')
