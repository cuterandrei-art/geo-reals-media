"""After rendering: mux audio, cut TikTok parts, chapters, thumbnail, cover, zip.
usage: python3 finish.py"""
import json, os, subprocess, zipfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

OUTD = 'out'
EP = 14                     # episode number; TikTok parts continue the series numbering (E1 = 1-6, E2 = 7-12, ...)
OFS = 6 * (EP - 1)
COLD = '00:00 Cold open: 15 June 2036, 23:58'
THUMBS = [('thumb_a.png', 'THE FIRST EXIT', '3,412 VOTES', 'A_FIRST_EXIT'),
          ('thumb_b.png', 'BOUGHT?', None, 'B_BOUGHT'),
          ('thumb_c.png', '12 TRUCKS', '4 NUKES', 'C_12_TRUCKS')]
COVER = ('WHAT IS INSIDE?', '40 ENVELOPES A NIGHT')
os.makedirs(OUTD, exist_ok=True)
TL = json.load(open('timeline.json'))
LN = {x['id']: x for x in TL['lines']}


def run(*a):
    subprocess.run(a, check=True)


# long video
run('ffmpeg', '-y', '-loglevel', 'error', '-i', 'video_h.mp4', '-i', 'audio/mix.wav', '-c:v', 'copy', '-c:a', 'aac',
    '-b:a', '128k', '-af', 'loudnorm=I=-14:TP=-1.5', '-shortest', f'{OUTD}/europa2031_ep{EP:02d}_16x9.mp4')

# parts: same ranges as the renderer
import importlib.util, sys
sys.argv = ['x', 'v', '/dev/null']
for n in range(1, 7):
    v = f'part{n}_v.mp4'
    if not os.path.exists(v): continue
    rng = json.load(open(f'part{n}.json'))
    t0, t1 = rng['t0'], rng['t1']
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', v, '-ss', f'{t0:.3f}', '-to', f'{t1:.3f}', '-i', 'audio/mix_v.wav',
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-af', f'loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={max(0, t1 - t0 - 0.6):.2f}:d=0.6',
        '-shortest', f'{OUTD}/europa2031_ep{EP:02d}_part{n + OFS:02d}_9x16.mp4')

# chapters
KEEP = {'II', 'NATO', 'NORAD', 'HQ', 'US', 'EU', 'UK', 'KM', 'F-35', 'EMP', 'UN'}


def tc(s):
    """Title case that keeps acronyms and lowercases after an apostrophe (EUROPE'S -> Europe's)."""
    cap = lambda w: w if w in KEEP else (w[:1] + w[1:].lower())
    return ' '.join('–'.join(cap(p) for p in w.split('–')) for w in s.split(' '))


def mmss(t):
    t = int(t); return f'{t // 60:02d}:{t % 60:02d}'


ch = [COLD]
for x in TL['lines']:
    if x['kind'] == 'chapter':
        m = x['meta']; ch.append(f"{mmss(x['start'])} Chapter {m['num']} · {tc(m['title'])} ({tc(m['when']).replace('·', '–')})")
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


def thumb(base, l1, l2, out, c2=(235, 64, 52)):
    im = Image.open(base).convert('RGB').resize((1280, 720), Image.LANCZOS)
    im = Image.fromarray((np.asarray(im).astype(np.float32) * 1.08).clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    stroke_text(d, (48, 40), l1, 150, (255, 255, 255))
    if l2: stroke_text(d, (48, 200), l2, 110, c2)
    d.rectangle([48, 640, 470, 690], fill=(150, 20, 20))
    d.text((62, 646), f'EUROPA 2031 · EP. {EP}', font=font(36), fill=(255, 255, 255))
    im.save(f'{OUTD}/{out}', quality=92)


for base, l1, l2, tag in THUMBS:
    thumb(base, l1, l2, f'thumbnail_{tag}_1280x720.jpg')

im = Image.open('cover_base.png').convert('RGB')
d = ImageDraw.Draw(im)
stroke_text(d, (540, 170), COVER[0], 150, (255, 255, 255), 'ma')
stroke_text(d, (540, 370), COVER[1], 84, (235, 64, 52), 'ma')
stroke_text(d, (540, 1640), f'PART {OFS + 1}', 110, (255, 255, 255), 'ma')
im.save(f'{OUTD}/cover_tiktok_1080x1920.jpg', quality=92)

# zip
with zipfile.ZipFile(f'europa2031_ep{EP:02d}_parti_si_texte.zip', 'w', zipfile.ZIP_STORED) as z:
    for f in sorted(os.listdir(OUTD)):
        if f.endswith('_16x9.mp4'): continue          # the long video is delivered separately
        z.write(os.path.join(OUTD, f), f)
    for f in sorted(os.listdir('engine_src')):
        z.write(os.path.join('engine_src', f), 'engine_src/' + f)
print('zip', os.path.getsize(f'europa2031_ep{EP:02d}_parti_si_texte.zip') // 1e6, 'MB')
