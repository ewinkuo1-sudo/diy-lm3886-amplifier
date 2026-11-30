"""Where to put the meter probes on the amp board V0.6.1 (after the pin3-pin4 short).
Input : pcb/preview/mono-layout-v061.png
Output: docs/diagrams/amp_v061_test_points.png
Run   : py -3.13 -X utf8 tools/annotate_amp_test_points.py
Pin facts from tools/pcb_layout_v06.py: J5.1=VCC (left), J5.2=GND, J5.3=VEE (right);
J2.1=speaker out (under L1), J2.2=GND.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
src = Image.open(ROOT / "pcb/preview/mono-layout-v061.png").convert("RGB").crop((70, 110, 900, 850))
W, H = src.size
TOP, BOT, PW = 90, 230, 720
img = Image.new("RGB", (W + PW, TOP + H + BOT), "#0f1b22")
img.paste(src, (0, TOP))
d = ImageDraw.Draw(img)
F = "C:/Windows/Fonts/msjhbd.ttc"; FR = "C:/Windows/Fonts/msjh.ttc"
ft = ImageFont.truetype(F, 34); fb = ImageFont.truetype(F, 27); fm = ImageFont.truetype(F, 23)
fs = ImageFont.truetype(FR, 23)
RED = "#ff4d4d"; YEL = "#ffd84d"; GRN = "#7ee08a"; ORG = "#ffb070"; BLU = "#8fc3ff"; BOX = "#24343c"


def P(x, y):  # preview coords -> canvas
    return x - 70, y - 110 + TOP


def ring(x, y, r, c, w=6):
    x, y = P(x, y)
    d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)


def tag(cx, cy, text, fill, fg="#000", font=fm):
    b = d.multiline_textbbox((0, 0), text, font=font, spacing=6)
    tw, th = b[2] - b[0], b[3] - b[1]
    d.rounded_rectangle((cx - tw / 2 - 10, cy - th / 2 - 8, cx + tw / 2 + 10, cy + th / 2 + 12), 8, fill=fill)
    d.multiline_text((cx - tw / 2, cy - th / 2 - 4), text, font=font, fill=fg, spacing=6, align="center")


d.text((20, 22), "放大板（左聲道）：表棒放哪裡", font=ft, fill="#ffffff")

# J5
for x, c in ((491, ORG), (537, GRN), (583, BLU)):
    ring(x, 723, 22, c)
for x, lab, c in ((470, "① V+", ORG), (537, "② 地", GRN), (604, "③ V-", BLU)):
    tag(*P(x, 662), lab, c)
# J2
ring(170, 786, 22, RED); ring(216, 786, 22, GRN)
tag(*P(165, 616), "銅線圈", YEL)

# labels below the board
by = TOP + H
jx, _ = P(193, 0); kx, _ = P(537, 0)
d.line((jx, P(0, 808)[1], jx, by + 30), fill="#9fb3bb", width=2)
tag(jx + 40, by + 62, "J2（2 格）\n左＝輸出　右＝地", BOX, "#ffffff", fs)
d.line((kx, P(0, 745)[1], kx, by + 30), fill="#9fb3bb", width=2)
tag(kx, by + 62, "J5（3 格）\n電源三條線", BOX, "#ffffff", fs)
# probe path for step 2
x1, y1 = P(170, 786); x2, y2 = P(583, 723)
yy = by + 140
d.line((x1, y1 + 24, x1, yy), fill=YEL, width=5)
d.line((x2, y2 + 24, x2 + 0, y2 + 60), fill=YEL, width=5)
d.line((x2, y2 + 60, x2 + 120, y2 + 60, x2 + 120, yy), fill=YEL, width=5)
d.line((x1, yy, x2 + 120, yy), fill=YEL, width=5)
d.text((x1 + 20, yy + 14), "② 用電阻檔量這兩點：J2 輸出 對 J5 ③", font=fm, fill=YEL)

# right panel
X = W + 30
y = TOP + 10
steps = [
    ("先認端子", "#ffffff",
     "3 格的綠色端子＝J5（電源三條線）\n2 格、緊靠銅線圈的＝J2（接保護板）\n板子在機殼裡可能轉了方向，\n用「銅線圈旁邊那格是輸出」來認"),
    ("① 確認電容沒電（DC 電壓檔）", ORG,
     "J5 的 ① 對 ②、② 對 ③ 各量一次\n兩次都要小於 2 V 才往下做"),
    ("② 確認 IC 沒燒穿（電阻檔）", YEL,
     "一支棒：J2 輸出（銅線圈那格）\n另一支：J5 的 ③ V-\n數字慢慢往上跑到 OL → 正常\n一直停在 0 Ω 附近 → IC 壞，別開機"),
    ("③ 開機量輸出（DC 電壓檔）", RED,
     "拔掉喇叭、RCA 短路、RUN 插上\n紅棒：J2 輸出　黑棒：J2 地\n在 50 mV 以內 → 正常\n超過 100 mV → 立刻關機"),
]
for title, c, body in steps:
    d.text((X, y), title, font=fb, fill=c)
    d.multiline_text((X, y + 42), body, font=fs, fill="#e6eef0", spacing=9)
    y += 42 + 34 * (body.count("\n") + 1) + 40
d.rounded_rectangle((X - 10, y, X + PW - 50, y + 60), 10, outline=RED, width=3)
d.text((X + 6, y + 14), "通電時，表棒只碰端子螺絲，不碰 IC 的腳", font=fm, fill=RED)

out = ROOT / "docs/diagrams/amp_v061_test_points.png"
img.save(out)
print(out)
