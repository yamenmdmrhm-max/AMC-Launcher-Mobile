#!/usr/bin/env python3
"""Generates the AMC Launcher Android icons (original artwork, Obsidian & Gold)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "overlay/ZalithLauncher/src/main/res"
FONT = next((p for p in (
    "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf",
    "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") if os.path.exists(p)), None)
GOLD, OBSIDIAN = (229, 181, 47, 255), (20, 20, 20, 255)
S = 4  # supersampling

def badge(size, knockout=False, fill=GOLD, text_fill=OBSIDIAN, scale=0.62):
    """Gold rounded badge with 'AMC' on a transparent square canvas."""
    big = size * S
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    w = int(big * scale); h = int(w * 0.54)
    x0 = (big - w) // 2; y0 = (big - h) // 2
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(h * 0.23), fill=255)
    font = ImageFont.truetype(FONT, int(h * 0.60)) if FONT else ImageFont.load_default()
    tmask = Image.new("L", (big, big), 0)
    td = ImageDraw.Draw(tmask)
    bb = td.textbbox((0, 0), "AMC", font=font)
    tx = (big - (bb[2] - bb[0])) // 2 - bb[0]; ty = (big - (bb[3] - bb[1])) // 2 - bb[1]
    td.text((tx, ty), "AMC", font=font, fill=255)
    if knockout:  # monochrome layer: white badge, text cut out
        a = Image.composite(Image.new("L", (big, big), 0), mask, tmask)
        im = Image.new("RGBA", (big, big), (255, 255, 255, 0)); im.putalpha(a)
    else:
        im.paste(Image.new("RGBA", (big, big), fill), (0, 0), mask)
        im.paste(Image.new("RGBA", (big, big), text_fill), (0, 0), tmask)
    return im.resize((size, size), Image.LANCZOS)

def save(img, rel, fmt):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p, fmt, **({"lossless": True} if fmt == "WEBP" else {})); print("wrote", p)

save(badge(432), "drawable-nodpi/ic_launcher_foreground.png", "PNG")
save(badge(432, knockout=True), "drawable-nodpi/ic_launcher_monochrome.png", "PNG")

for d, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    sq = Image.new("RGBA", (px, px), OBSIDIAN); sq.alpha_composite(badge(px, scale=0.74))
    save(sq, f"mipmap-{d}/ic_launcher.webp", "WEBP")
    rd = Image.new("RGBA", (px * S, px * S), (0, 0, 0, 0))
    m = Image.new("L", (px * S, px * S), 0); ImageDraw.Draw(m).ellipse((0, 0, px * S - 1, px * S - 1), fill=255)
    rd.paste(sq.resize((px * S, px * S), Image.LANCZOS), (0, 0), m)
    save(rd.resize((px, px), Image.LANCZOS), f"mipmap-{d}/ic_launcher_round.webp", "WEBP")

# background colour resource
p = os.path.join(OUT, "values/ic_launcher_background.xml"); os.makedirs(os.path.dirname(p), exist_ok=True)
open(p, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#141414</color>\n</resources>\n')
