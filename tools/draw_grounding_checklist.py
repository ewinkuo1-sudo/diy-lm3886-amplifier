"""Grounding checklist drawn on the real chassis photo (2026-12-01).
py -3.13 -X utf8 tools/draw_grounding_checklist.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs/photos/20261201-internal-wiring-rerouted.jpg"
OUT = ROOT / "docs/diagrams/grounding_checklist_photo.png"
W = 2212
GREEN, RED, WHITE, INK = (20, 150, 60), (215, 40, 40), (255, 255, 255), (30, 30, 30)


def font(size, bold=True):
    return ImageFont.truetype(r"C:\Windows\Fonts\msjhbd.ttc" if bold else r"C:\Windows\Fonts\msjh.ttc", size)


photo = Image.open(SRC).convert("RGB")
photo = photo.resize((W, round(photo.height * W / photo.width)), Image.LANCZOS)
PH = photo.height
LEG = 640
img = Image.new("RGB", (W, PH + LEG), WHITE)
img.paste(photo, (0, 0))
d = ImageDraw.Draw(img)


def marker(xy, text, color, r=36):
    x, y = xy
    d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], fill=WHITE)
    d.ellipse([x - r, y - r, x + r, y + r], fill=color)
    f = font(44)
    w = d.textlength(text, font=f)
    d.text((x - w / 2, y - 31), text, font=f, fill=WHITE)


def ring(xy, color, r=70):
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], outline=WHITE, width=14)
    d.ellipse([x - r, y - r, x + r, y + r], outline=color, width=8)


def dashed(p, q, color, width=10, dash=28):
    (x0, y0), (x1, y1) = p, q
    n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 // dash))
    for i in range(0, n, 2):
        a, b = i / n, min(1, (i + 1) / n)
        d.line([x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b],
               fill=color, width=width)


# ---- green: connect to chassis ----
ring((620, 265), GREEN, 95);  marker((500, 200), "1", GREEN)
marker((1130, 150), "2", GREEN)                       # rear panel / covers
marker((1560, 430), "3", GREEN); marker((1620, 1290), "3", GREEN)   # heatsinks
ring((890, 1100), GREEN, 60); marker((990, 1010), "4", GREEN)
for a, b in [((890, 1040), (890, 420)), ((890, 420), (700, 340))]:
    dashed(a, b, WHITE, 16); dashed(a, b, GREEN, 9)

# ---- red: must NOT touch chassis ----
ring((1445, 515), RED, 55);  marker((1345, 470), "A", RED)
ring((1425, 1125), RED, 55); marker((1425, 1215), "A", RED)
ring((1340, 272), RED, 50);  ring((1730, 272), RED, 50); marker((1535, 215), "B", RED)
ring((770, 305), RED, 45);   ring((950, 305), RED, 45);  marker((860, 305), "C", RED)
ring((440, 690), RED, 60);   marker((330, 620), "D", RED)

# ---- legend ----
y0 = PH + 24
d.text((40, y0), "要和機殼相通（綠色）", font=font(46), fill=GREEN)
d.text((W // 2 + 20, y0), "不能碰到機殼（紅色）", font=font(46), fill=RED)
left = [
    ("1", "電源座地線腳 → 機殼螺栓。你已接好。"),
    ("2", "上蓋、前後板：烤漆會絕緣，用電錶確認和接地螺栓相通。"),
    ("3", "兩片散熱片：黑色表面不導電，量螺絲或刮掉一小塊再量。"),
    ("4", "訊號地：電源板 C201 負腳拉一條線到接地螺栓，只接這一點。\n（虛線是示意，走哪裡順就走哪裡）"),
]
right = [
    ("A", "IC 金屬背板：它是負電源，和散熱片之間要不通。"),
    ("B", "RCA 座外殼：保留白色絕緣墊片。"),
    ("C", "喇叭黑色端子：只回放大板。"),
    ("D", "變壓器螺栓頂端：蓋上蓋後不能頂到上蓋。"),
]
for col, items, color in ((40, left, GREEN), (W // 2 + 20, right, RED)):
    y = y0 + 90
    for k, t in items:
        marker((col + 34, y + 34), k, color, r=30)
        d.multiline_text((col + 90, y + 4), t, font=font(34, False), fill=INK, spacing=10)
        y += 78 + 46 * t.count("\n")
d.line([W // 2 - 10, y0, W // 2 - 10, PH + LEG - 150], fill=(200, 200, 200), width=3)
d.rounded_rectangle([40, PH + LEG - 128, W - 40, PH + LEG - 24], 16, outline=(230, 120, 0), width=4, fill=(255, 245, 230))
d.text((70, PH + LEG - 106),
       "接完不插牆上插座量：插頭圓腳到機殼＝通；兩支扁腳到機殼＝不通；IC 背板到散熱片＝不通。",
       font=font(36), fill=(190, 80, 0))
img.save(OUT, optimize=True)
print(OUT, img.size)
