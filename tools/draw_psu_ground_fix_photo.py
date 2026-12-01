"""Annotate a close-up of the PSU DC terminals: which wire to move for the single-point ground fix.
Crop and pixel coordinates were chosen by eye from docs/photos/20261201-internal-wiring-rerouted.jpg.
Usage: py -3.13 -X utf8 tools/draw_psu_ground_fix_photo.py docs/photos/20261201-internal-wiring-rerouted.jpg docs/diagrams/psu_ground_fix_photo.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
s = im.size[0] / 2000
im = im.crop((int(640 * s), int(880 * s), int(1040 * s), int(1340 * s))).resize((1200, 1380), Image.LANCZOS)
ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
F = lambda n: ImageFont.truetype("C:/Windows/Fonts/msjhbd.ttc", n)
YEL, GRN, WHITE, BLK = (255, 225, 0, 255), (60, 230, 90, 255), (255, 255, 255, 255), (0, 0, 0, 255)


def note(xy, text, size=34, fg=WHITE, bg=(0, 0, 0, 215), anchor="la"):
    f = F(size)
    box = d.multiline_textbbox(xy, text, font=f, anchor=anchor, spacing=10)
    d.rectangle((box[0] - 14, box[1] - 12, box[2] + 14, box[3] + 12), fill=bg)
    d.multiline_text(xy, text, font=f, fill=fg, anchor=anchor, spacing=10)


def arrow(pts, color, w=12):
    d.line(pts, fill=BLK, width=w + 8, joint="curve")
    d.line(pts, fill=color, width=w, joint="curve")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    L = 46
    tri = [(x1 + L * math.cos(a), y1 + L * math.sin(a)),
           (x1 + L * 0.7 * math.cos(a + 2.4), y1 + L * 0.7 * math.sin(a + 2.4)),
           (x1 + L * 0.7 * math.cos(a - 2.4), y1 + L * 0.7 * math.sin(a - 2.4))]
    d.polygon(tri, fill=color, outline=BLK)


UP_G, LO_G = (466, 368), (357, 1071)      # middle (G) screws of the upper / lower terminal
d.ellipse((LO_G[0] - 42, LO_G[1] - 42, LO_G[0] + 42, LO_G[1] + 42), outline=YEL, width=8)
d.ellipse((UP_G[0] - 42, UP_G[1] - 42, UP_G[0] + 42, UP_G[1] + 42), outline=GRN, width=8)

# the wire to move (middle wire of the lower terminal, red in this build)
d.line([(425, 1092), (520, 1085), (610, 1040), (690, 985)], fill=YEL, width=7)
arrow([(600, 1010), (640, 800), (620, 560), (560, 430)], GRN)

note((40, 1150), "① 斷電放電後，拆下\n    下面端子「中間」這條\n    （它是紅色的，但它是地線）", fg=YEL, size=32)
note((40, 40), "② 改接到上面端子「中間」的地\n    （和中間黑線、綠線同一點）", fg=GRN, size=32)
note((660, 40),
     "接法二選一\n"
     "A. 焊在綠線焊的同一支腳上\n"
     "B. Wago 221 三孔接線夾：\n"
     "    孔1 上面中間的黑線\n"
     "    孔2 拆下來的這條\n"
     "    孔3 一小段粗線回上面中間孔",
     size=28)
note((560, 1245), "其他線都不動；下面中間孔空著。\n認「中間孔」，不要認顏色。", size=30)

Image.alpha_composite(im, ov).convert("RGB").save(dst, quality=92)
