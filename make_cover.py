#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import glob

W, H = 1280, 720
BG = (8, 12, 24)
TXT = (255, 255, 255)
ACCENT = (236, 72, 153)
GLOW = (167, 139, 250)
GOLD = (250, 204, 21)
MUTED = (148, 163, 184)

def find_font(paths, size):
    for p in paths:
        for path in glob.glob(p):
            try: return ImageFont.truetype(path, size)
            except: pass
    return ImageFont.load_default()

bold = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
reg = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
mono = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"]

f_huge = find_font(bold, 180)
f_med = find_font(reg, 36)
f_small = find_font(bold, 22)
f_money = find_font(mono, 56)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

for x in range(-H, W, 32):
    d.line([(x, 0), (x+H, H)], fill=(20, 28, 48), width=1)

d.text((48, 48), "SUPRAPACK", font=f_small, fill=ACCENT)

title = "588 SKILLS"
bb = d.textbbox((0,0), title, font=f_huge)
tw = bb[2]-bb[0]
d.text(((W-tw)/2, 220), title, font=f_huge, fill=TXT)

d.rectangle([(W/2 - 200, 410), (W/2 + 200, 414)], fill=GLOW)

sub_l = "29 repos. cross-bundle deduplicated. one vault."
bbs = d.textbbox((0,0), sub_l, font=f_med)
tws = bbs[2]-bbs[0]
d.text(((W-tws)/2, 450), sub_l, font=f_med, fill=GLOW)

sub2 = "from 7,221 files → 588 quality 7+/10"
bbs2 = d.textbbox((0,0), sub2, font=f_med)
tws2 = bbs2[2]-bbs2[0]
d.text(((W-tws2)/2, 510), sub2, font=f_med, fill=MUTED)

badge = "$29"
bb = d.textbbox((0,0), badge, font=f_money)
bw = bb[2]-bb[0]; bh = bb[3]-bb[1]
pad = 18
bx = W - bw - 80; by = H - bh - 80
d.rectangle([bx-pad, by-pad, bx+bw+pad, by+bh+pad+12], outline=GOLD, width=3)
d.text((bx, by), badge, font=f_money, fill=GOLD)

d.text((48, H-50), "github.com/bshelby88/suprapack", font=f_small, fill=MUTED)

img.save("/home/sprit/suprapack-landing/og.png", "PNG", optimize=True)
print("saved og.png")
