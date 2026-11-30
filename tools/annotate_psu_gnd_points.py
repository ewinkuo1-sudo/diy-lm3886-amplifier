"""Mark where to take a chassis-ground wire from the PSU board V0.6.1.
Input : pcb/preview/psu-layout-v061.png
Output: docs/diagrams/psu_v061_gnd_points.png
Run   : py -3.13 -X utf8 tools/annotate_psu_gnd_points.py
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
src = Image.open(ROOT / "pcb/preview/psu-layout-v061.png").convert("RGB")
W, H = src.size
img = Image.new("RGB", (W + 430, H), "#0f1b22")
img.paste(src, (0, 0))
d = ImageDraw.Draw(img)
f = ImageFont.truetype("C:/Windows/Fonts/msjhbd.ttc", 22)
fs = ImageFont.truetype("C:/Windows/Fonts/msjh.ttc", 18)

def ring(x, y, r, c, w=5):
    d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)

# J203 / J204 middle pins = GND
for x in (199, 589):
    ring(x, 148, 24, "#ff4d4d")
# STAR (only a bottom-layer trace, no pad)
ring(402, 666, 30, "#ffd84d")

X = W + 20
d.text((X, 120), "① 最方便（建議）", font=f, fill="#ff6b6b")
d.text((X, 152), "J203 或 J204 中間那一腳\n＝GND，和星點同一條銅箔\n任選一個，只接一處", font=fs, fill="#e6eef0", spacing=6)
d.line((X - 5, 140, 215, 148), fill="#ff4d4d", width=3)

d.text((X, 560), "② 星點本身（黃圈）", font=f, fill="#ffd84d")
d.text((X, 592), "只是底層一段銅箔，沒有焊盤\n要拆板刮防焊漆才能焊線\n→ 不建議", font=fs, fill="#e6eef0", spacing=6)
d.line((X - 5, 580, 432, 666), fill="#ffd84d", width=3)

d.text((X, 860), "這條線幾乎沒有電流，\n接在 GND 端子和接在星點\n電氣上沒有差別。", font=fs, fill="#9fd3a8", spacing=6)

out = ROOT / "docs/diagrams/psu_v061_gnd_points.png"
img.save(out)
print(out)
