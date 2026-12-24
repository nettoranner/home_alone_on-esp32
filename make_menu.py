"""Renders the three 320x240 game-select screens as raw little-endian RGB565.
usage: make_menu.py OUTDIR [title0.ppm title1.ppm title2.ppm]   (screenshots are optional)"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]; shots = sys.argv[2:]; os.makedirs(out, exist_ok=True)
def font(names, s):
    for n in names:
        try: return ImageFont.truetype(n, s)
        except OSError: pass
    return ImageFont.load_default(s)
B = ["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"]
GAMES = [("HOME ALONE", "1992"), ("HOME ALONE 2", "Lost in New York, 1993"), ("HOME ALONE BETA", "Early version of the first game")]
BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
for i, (name, sub) in enumerate(GAMES):
    im = Image.new("RGB", (320, 240)); d = ImageDraw.Draw(im)
    for y in range(240):
        t = y / 239; d.line((0, y, 319, y), fill=(int(8 + 22 * t), int(14 + 40 * t), int(44 + 66 * t)))
    # string of lights
    pts = [(x, 25 + 5 * math.sin((x % 80) / 80 * math.pi)) for x in range(0, 321, 2)]; d.line(pts, fill=(30, 70, 50), width=1)
    for k, x in enumerate(range(10, 320, 20)):
        y = 25 + 5 * math.sin((x % 80) / 80 * math.pi); c = [(240, 70, 60), (250, 200, 70), (90, 210, 110), (90, 170, 250)][k % 4]; d.ellipse((x - 2, y, x + 2, y + 5), fill=c)
    d.text((160, 12), "CHOOSE YOUR GAME", font=font(B, 14), fill=(255, 255, 255), anchor="mm")
    # snowy ground
    for x in range(320): d.line((x, 222 + 5 * math.sin(x / 38) + 2 * math.sin(x / 11), x, 239), fill=(226, 236, 248))
    x0, y0, w, h = 66, 41, 188, 132
    d.rectangle((x0 - 3, y0 - 3, x0 + w + 2, y0 + h + 2), fill=(200, 40, 40)); d.rectangle((x0 - 1, y0 - 1, x0 + w, y0 + h), fill=(0, 0, 0))
    if i < len(shots): im.paste(Image.open(shots[i]).convert("RGB").resize((w, h), Image.LANCZOS), (x0, y0))
    for s in (-1, 1):
        cx = 160 + s * 126; d.polygon([(cx + s * 9, 107), (cx - s * 6, 95), (cx - s * 6, 119)], fill=(255, 214, 90))
    d.text((160, 188), name, font=font(B, 17), fill=(255, 214, 90), anchor="mm"); d.text((160, 206), sub, font=font(B, 11), fill=(255, 255, 255), anchor="mm")
    for k in range(3):
        cx = 148 + k * 12; d.ellipse((cx - 3, 229, cx + 3, 235), fill=(200, 40, 40) if k == i else (150, 170, 195))
    im.save(os.path.join(out, f"{i}.png")); px = im.load(); raw = bytearray()
    for y in range(240):
        for x in range(320):
            r, g, b = px[x, y]; t = BAY[(y & 3) * 4 + (x & 3)] / 16 - .5
            if y0 <= y < y0 + h and x0 <= x < x0 + w: t = 0
            q = lambda v, st: max(0, min(255, int(v + t * st)))
            v = (q(r, 8) >> 3) << 11 | (q(g, 4) >> 2) << 5 | q(b, 8) >> 3; raw += bytes((v & 255, v >> 8))
    open(os.path.join(out, f"{i}.565"), "wb").write(raw)
