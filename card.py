"""Draws the yellow-on-dark AI hack image (1080x1350)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H = 1080, 1350
ACC, CARD, WHITE, GREY = (255, 210, 63), (24, 22, 30), (245, 245, 250), (160, 160, 175)
import os
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + os.sep

def _f(name, size):
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except OSError:  # fallback if Inter isn't installed
        return ImageFont.truetype("DejaVuSans-Bold.ttf", size)

def _wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

def draw_card(n, hook, label, prompt, path):
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        c = (int(22 - 10 * t), int(18 - 8 * t), int(30 - 14 * t))
        for x in range(W):
            px[x, y] = c
    glow = Image.new("RGB", (W, H)); ImageDraw.Draw(glow).ellipse((W - 420, -260, W + 260, 420), fill=(120, 95, 20))
    im = ImageChops.add(im, glow.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(im)
    x, y = 90, 110
    d.rounded_rectangle((x, y, x + 300, y + 64), radius=32, fill=ACC)
    d.text((x + 150, y + 32), f"AI HACK #{n}", font=_f("InterDisplay-Bold.otf", 32), fill=(14, 14, 20), anchor="mm")
    y += 130
    hf = _f("InterDisplay-Bold.otf", 84)
    for ln in _wrap(d, hook, hf, W - 2 * x):
        d.text((x, y), ln, font=hf, fill=ACC); y += 100
    y += 50
    pf = _f("Inter-SemiBold.otf", 46)
    plines = _wrap(d, "\u201c" + prompt + "\u201d", pf, W - 2 * x - 100)
    bh = 110 + len(plines) * 62 + 50
    d.rounded_rectangle((x, y, W - x, y + bh), radius=36, fill=CARD, outline=ACC, width=2)
    d.text((x + 50, y + 50), label.upper(), font=_f("InterDisplay-Bold.otf", 30), fill=ACC)
    yy = y + 110
    for ln in plines:
        d.text((x + 50, yy), ln, font=pf, fill=WHITE); yy += 62
    d.line((x, H - 200, W - x, H - 200), fill=(50, 50, 65), width=2)
    d.text((x, H - 150), "Save this for later", font=_f("Inter-SemiBold.otf", 38), fill=ACC)
    d.text((W - x, H - 150), "1 AI hack daily \u2192 Follow", font=_f("Inter-Regular.otf", 34), fill=GREY, anchor="ra")
    im.save(path)
