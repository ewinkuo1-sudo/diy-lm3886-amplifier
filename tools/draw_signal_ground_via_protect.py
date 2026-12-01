"""Signal ground -> chassis, daisy-chained through the protection board ground terminal (2026-12-01).
py -3.13 -X utf8 tools/draw_signal_ground_via_protect.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs/photos/20261201-chassis-top-view.jpg"
OUT = ROOT / "docs/diagrams/signal_ground_via_protect.png"
W = 2212
K = W / 2000
GREEN, NEW, RED, WHITE, INK = (20, 170, 70), (255, 150, 0), (215, 40, 40), (255, 255, 255), (30, 30, 30)


def font(size, bold=True):
    return ImageFont.truetype(r"C:\Windows\Fonts\msjhbd.ttc" if bold else r"C:\Windows\Fonts\msjh.ttc", size)


def P(x, y):
    return (round(x * K), round(y * K))


photo = Image.open(SRC).convert("RGB")
photo = photo.resize((W, round(photo.height * W / photo.width)), Image.LANCZOS)
PH = photo.height
LEG = 560

# translucent highlight over the existing green wire
ov = Image.new("RGBA", photo.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
wire = [P(562, 572), P(640, 640), P(720, 648), P(860, 605), P(1010, 580), P(1160, 560), P(1305, 552)]
od.line(wire, fill=(40, 255, 110, 120), width=46, joint="curve")
photo = Image.alpha_composite(photo.convert("RGBA"), ov).convert("RGB")

img = Image.new("RGB", (W, PH + LEG), WHITE)
img.paste(photo, (0, 0))
d = ImageDraw.Draw(img)


def marker(xy, text, color, r=38):
    x, y = xy
    d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], fill=WHITE)
    d.ellipse([x - r, y - r, x + r, y + r], fill=color)
    f = font(46)
    w = d.textlength(text, font=f)
    d.text((x - w / 2, y - 33), text, font=f, fill=WHITE)


def ring(xy, color, r):
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], outline=WHITE, width=14)
    d.ellipse([x - r, y - r, x + r, y + r], outline=color, width=8)


def label(xy, text, color):
    f = font(38)
    x, y = xy
    w = d.textlength(text, font=f)
    d.rounded_rectangle([x - 14, y - 8, x + w + 14, y + 54], 12, fill=WHITE, outline=color, width=4)
    d.text((x, y), text, font=f, fill=color)


# new wire: protection-board ground terminal -> chassis ground bolt (position is schematic)
new = [P(1305, 552), P(1250, 430), P(1330, 300), P(1440, 255)]
d.line(new, fill=WHITE, width=26, joint="curve")
d.line(new, fill=NEW, width=14, joint="curve")
gx, gy = P(1440, 255)
for i, half in enumerate((46, 30, 14)):
    d.line([gx - half, gy + 20 + i * 16, gx + half, gy + 20 + i * 16], fill=WHITE, width=14)
    d.line([gx - half, gy + 20 + i * 16, gx + half, gy + 20 + i * 16], fill=NEW, width=8)

ring(P(562, 560), GREEN, 60)
ring(P(1305, 552), RED, 50)
marker(P(470, 640), "1", GREEN)
marker(P(930, 520), "2", GREEN)
marker(P(1220, 640), "3", RED)
marker(P(1190, 330), "4", NEW)
label(P(600, 700), "電源板的地", GREEN)
label(P(840, 655), "現有綠線", GREEN)
label(P(1010, 250), "新加這一段", NEW)
label(P(1290, 120), "機殼接地螺栓（位置示意）", NEW)

y0 = PH + 24
d.text((40, y0), "訊號地經保護板接到機殼：電源板 → 綠線 → 保護板地端子 → 新線 → 機殼接地螺栓", font=font(42), fill=INK)
items = [
    ("1", GREEN, "電源板這一端不動。"),
    ("2", GREEN, "現有綠線：要 18AWG 或更粗。太細就整條換掉，因為漏電時故障電流要走這條線去燒保險絲。"),
    ("3", RED, "保護板的地端子：綠線和新線兩條一起鎖進同一個孔，鎖緊。"),
    ("4", NEW, "新加一段線（同樣 18AWG 或更粗），另一端用圓形端子鎖在你接電源座地線的那顆機殼螺栓。"),
]
y = y0 + 86
for k, c, t in items:
    marker((74, y + 32), k, c, r=30)
    d.text((130, y + 4), t, font=font(34, False), fill=INK)
    y += 74
d.rounded_rectangle([40, PH + LEG - 122, W - 40, PH + LEG - 22], 16, outline=(230, 120, 0), width=4, fill=(255, 245, 230))
d.text((70, PH + LEG - 100),
       "接之前、接之後各量一次喇叭端交流 mV（兩條 RCA 都插）。沒變大就定案；變大再告訴我。",
       font=font(36), fill=(190, 80, 0))
img.save(OUT, optimize=True)
print(OUT, img.size)
