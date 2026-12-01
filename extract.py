#!/usr/bin/env python3
"""Extract final slide state per slide from FOSDEM talk video.
Sample frames, dHash them, walk timeline: stable run = same hash (hamming<=8)
for >=4 samples (8s). Bullet builds = successive runs of near-equal-but-not-equal
frames; keep every run whose hash differs from the kept previous >8 bits,
drop runs shorter than 8s (cutaways/blinks)."""
import subprocess, os, sys, json
from PIL import Image

SRC='fosdem2017/talk.mp4'
OUT='fosdem2017/frames'
os.makedirs(OUT, exist_ok=True)
STEP=2  # seconds per sample
os.system(f'ffmpeg -v error -i {SRC} -vf "fps=1/{STEP},scale=640:-1" {OUT}/f_%04d.jpg -y')

def dhash(path, size=9):
    g = Image.open(path).convert('L').resize((size,size))
    px = list(g.getdata())
    bits=[]
    for r in range(size):
        row = px[r*size:(r+1)*size]
        bits += [1 if row[c] > row[c+1] else 0 for c in range(size-1)]
    return int(''.join(map(str,bits)),2)

def ham(a,b): return (a^b).bit_count()

files = sorted(os.listdir(OUT))
hashes = [dhash(OUT+'/'+f) for f in files]
t = lambda i: i*STEP  # timestamp

# 2) group into stable runs: a run continues while ham(current, anchor) <= 8
runs=[]
i=0
while i < len(hashes):
    j=i+1
    while j < len(hashes) and ham(hashes[j], hashes[i]) <= 8:
        j+=1
    runs.append((i,j-1))
    i=j
# runs built greedily from stable anchor; builds produce many short runs —
# merge strategy: keep run if duration>=8s OR (duration>=4s and hash far from previous KEPT run)
kept=[]
for s,e in runs:
    dur=(e-s+1)*STEP
    h = hashes[s]
    far = all(ham(h,kh)>10 for _,_,kh in kept)
    if dur>=8 and far:
        kept.append((s,e,h))
    elif dur>=4 and far and kept and (e-s+1)*STEP>=4:
        # possible final state of a build: only keep if clearly distinct from previous kept
        kept.append((s,e,h))

# 3) for each kept run, choose the frame nearest its MIDDLE of LAST third (full content)
finals=[]
os.makedirs('fosdem2017/slides', exist_ok=True)
for k,(s,e,h) in enumerate(kept):
    idx = e - max(0,(e-s)//6)   # late in run, avoids transition smear
    src = OUT+'/'+files[idx]
    dst = f'fosdem2017/slides/slide_{k+1:02d}_{t(s)//60}m{t(s)%60:02d}s.jpg'
    Image.open(src).save(dst.replace('.jpg','.png'))
    finals.append({'file':dst.split("/")[-1].replace('.jpg','.png'),'ts':t(s),'dur':(e-s+1)*STEP})
json.dump(finals, open('fosdem2017/slides/index.json','w'), indent=1)
print(len(runs),'runs,',len(kept),'kept')
for f in finals: print(f)
