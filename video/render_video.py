#!/usr/bin/env python3
"""Render the opind-verifier demo recording into a narrated screencast."""
import os, glob, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

BASE = '/root/lumen-economic-lab/opind_verifier'
SRC = sys.argv[1] if len(sys.argv) > 1 else f'{BASE}/demo_output.txt'
AUDIO = sys.argv[2] if len(sys.argv) > 2 else f'{BASE}/video/narration.mp3'
VIDEO = sys.argv[3] if len(sys.argv) > 3 else f'{BASE}/video/opind-verifier-demo.mp4'
OUT_DIR = f'{BASE}/video/frames'
os.makedirs(OUT_DIR, exist_ok=True)

raw = open(SRC, errors='replace').read().replace('\r\n', '\n').replace('\r', '\n')
lines = [l for l in raw.split('\n') if not l.startswith('Script started')]
while lines and not lines[-1].strip():
    lines.pop()
print('recording lines:', len(lines))

W, H = 1280, 720
BG, FG, ACCENT, TITLEBG, DIM = (13, 17, 23), (201, 209, 217), (88, 166, 255), (22, 27, 34), (139, 148, 158)
cands = glob.glob('/usr/share/fonts/**/DejaVuSansMono.ttf', recursive=True) or glob.glob('/usr/share/fonts/**/*Mono*.ttf', recursive=True)
font_path = cands[0]
print('font:', font_path)
font = ImageFont.truetype(font_path, 15)

VISIBLE, LH = 34, 17
_probe = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', AUDIO],
                        capture_output=True, text=True)
duration = float(_probe.stdout.strip())
print('audio duration: %.1fs' % duration)
fps = 2
n_frames = int(duration * fps)
reveal_end = 0.88
total = len(lines)

for i in range(n_frames):
    t = i / fps
    prog = min(1.0, t / (duration * reveal_end))
    shown = max(6, int(prog * total))
    chunk = lines[:shown]
    window = chunk[-VISIBLE:]
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 30], fill=TITLEBG)
    d.text((14, 8), 'opind-verifier  ·  operator-independence verification  ·  Concordium testnet', font=font, fill=DIM)
    y = 44
    for ln in window:
        clean = ln.rstrip()[:112]
        color = ACCENT if clean.strip().startswith(('===', '---')) else FG
        d.text((16, y), clean, font=font, fill=color)
        y += LH
    img.save(f'{OUT_DIR}/f{i:04d}.png')

print('frames rendered:', n_frames)
cmd = ['ffmpeg', '-y', '-framerate', str(fps), '-i', f'{OUT_DIR}/f%04d.png', '-i', AUDIO,
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', VIDEO]
r = subprocess.run(cmd, capture_output=True, text=True)
print('ffmpeg exit:', r.returncode)
if r.returncode != 0:
    print(r.stderr[-1500:])
else:
    print('wrote', VIDEO, os.path.getsize(VIDEO), 'bytes')
    p = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'default=nw=1', VIDEO], capture_output=True, text=True)
    print(p.stdout.strip())
