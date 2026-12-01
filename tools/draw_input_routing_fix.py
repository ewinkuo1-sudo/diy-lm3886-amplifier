"""Annotate the 2026-12-01 internal wiring photo: present internal ground-loop area and the proposed
input-cable route. Pixel coordinates were read off the photo by eye (approximate).
Usage: py -3.13 -X utf8 tools/draw_input_routing_fix.py docs/photos/20261201-internal-wiring.jpg docs/diagrams/input_routing_fix.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA").resize((2000, 1500), Image.LANCZOS)   # coordinates below are in 2000 x 1500
ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/msjhbd.ttc", s)

RED, YEL, WHITE = (230, 30, 30), (255, 225, 0), (255, 255, 255)

J1U, J5U = (1400, 650), (1300, 745)
J1D, J5D = (1160, 1000), (1255, 895)
arc = [(1140, 645), (1040, 665), (960, 705), (915, 790), (905, 870), (930, 960), (1040, 1015)]
loop = [J1U] + arc + [J1D, J5D, J5U]
d.polygon(loop, fill=RED + (95,))
d.line(loop + [J1U], fill=RED + (255,), width=6, joint="curve")

# proposed route for the lower-board input cable
new = [(1530, 520), (1565, 640), (1560, 760), (1500, 830), (1380, 845), (1260, 858), (1175, 868), (1140, 930), J1D]
for off in (0,):
    d.line(new, fill=(0, 0, 0, 255), width=20, joint="curve")
    d.line(new, fill=YEL + (255,), width=12, joint="curve")

# slack coil at the left RCA socket
d.ellipse((985, 285, 1215, 425), outline=YEL + (255,), width=7)

# transformer marker
d.ellipse((395, 640, 775, 1000), outline=(255, 150, 0, 255), width=6)


def note(xy, text, size=38, fg=WHITE, bg=(0, 0, 0, 190), anchor="la"):
    f = F(size)
    box = d.multiline_textbbox(xy, text, font=f, anchor=anchor, spacing=8)
    d.rectangle((box[0] - 12, box[1] - 10, box[2] + 12, box[3] + 10), fill=bg)
    d.multiline_text(xy, text, font=f, fill=fg, anchor=anchor, spacing=8)


for p, n in ((J1U, "上板輸入"), (J5U, "上板電源"), (J1D, "下板輸入"), (J5D, "下板電源")):
    d.ellipse((p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13), fill=WHITE + (255,), outline=(0, 0, 0, 255), width=3)

note((620, 470), "① 紅色＝現在機內的圈\n    藍線這個大彎朝著變壓器", fg=(255, 150, 150))
d.line([(960, 560), (980, 760)], fill=RED + (255,), width=5)
note((1655, 600), "② 黃線＝建議\n下板輸入線改走\n右邊，跟電源線\n一起進兩板中間，\n再沿板邊到輸入", fg=YEL, size=34)
note((700, 215), "③ 這一圈餘線拉直，或折成 S 形", fg=YEL, size=34)
note((430, 1010), "變壓器（漏磁來源）", fg=(255, 190, 80), size=32)
note((40, 1395), "位置是照相片目測標的，僅供示意。白點＝兩片放大板的輸入端子與電源端子。", size=30)

Image.alpha_composite(im, ov).convert("RGB").save(dst, quality=90)
