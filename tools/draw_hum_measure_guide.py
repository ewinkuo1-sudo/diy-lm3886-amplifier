"""Annotate an internal photo with where to put the multimeter probes for the residual-hum (AC mV) check.
Pixel coordinates were read off the photo by eye, in a 2000 x 1500 frame.
Usage: py -3.13 -X utf8 tools/draw_hum_measure_guide.py <photo.jpg> docs/diagrams/hum_measure_guide.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA").resize((2000, 1500), Image.LANCZOS)
ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/msjhbd.ttc", s)
RED, BLK, YEL, WHITE = (235, 40, 40, 255), (20, 20, 20, 255), (255, 225, 0, 255), (255, 255, 255, 255)


def note(xy, text, size=34, fg=WHITE, bg=(0, 0, 0, 205), anchor="la"):
    f = F(size)
    box = d.multiline_textbbox(xy, text, font=f, anchor=anchor, spacing=10)
    d.rectangle((box[0] - 14, box[1] - 12, box[2] + 14, box[3] + 12), fill=bg)
    d.multiline_text(xy, text, font=f, fill=fg, anchor=anchor, spacing=10)


# speaker terminal pairs (red post, black post)
A_RED, A_BLK = (690, 197), (722, 268)
B_RED, B_BLK = (858, 197), (880, 277)

# multimeter drawn over the lid at the left
mx0, my0, mx1, my1 = 30, 150, 285, 520
d.rounded_rectangle((mx0, my0, mx1, my1), radius=24, fill=(250, 190, 30, 255), outline=BLK, width=5)
d.rectangle((mx0 + 25, my0 + 28, mx1 - 25, my0 + 125), fill=(200, 215, 190, 255), outline=BLK, width=3)
d.text(((mx0 + mx1) // 2, my0 + 76), "0.3 mV", font=F(46), fill=BLK, anchor="mm")
d.ellipse((mx0 + 65, my0 + 150, mx1 - 65, my0 + 275), fill=(60, 60, 60, 255), outline=BLK, width=3)
d.text(((mx0 + mx1) // 2, my0 + 212), "V~", font=F(50), fill=WHITE, anchor="mm")
d.text(((mx0 + mx1) // 2, my0 + 300), "交流電壓檔", font=F(30), fill=BLK, anchor="mm")
jr, jb = (mx0 + 85, my1 - 35), (mx1 - 85, my1 - 35)
d.ellipse((jr[0] - 16, jr[1] - 16, jr[0] + 16, jr[1] + 16), fill=RED, outline=BLK, width=3)
d.ellipse((jb[0] - 16, jb[1] - 16, jb[0] + 16, jb[1] + 16), fill=BLK, outline=WHITE, width=3)

# probe leads
d.line([jr, (115, 600), (330, 520), (520, 300), A_RED], fill=WHITE, width=13, joint="curve")
d.line([jr, (115, 600), (330, 520), (520, 300), A_RED], fill=RED, width=8, joint="curve")
d.line([jb, (215, 640), (400, 560), (590, 370), A_BLK], fill=WHITE, width=13, joint="curve")
d.line([jb, (215, 640), (400, 560), (590, 370), A_BLK], fill=BLK, width=8, joint="curve")
for p, c in ((A_RED, RED), (A_BLK, BLK)):
    d.ellipse((p[0] - 20, p[1] - 20, p[0] + 20, p[1] + 20), outline=YEL, width=6)

# pair outlines
d.rounded_rectangle((655, 150, 760, 310), radius=18, outline=YEL, width=6)
d.rounded_rectangle((820, 150, 925, 320), radius=18, outline=YEL, width=6)
note((640, 78), "第一組：先量這組", size=30, fg=YEL)
note((935, 150), "第二組：\n同樣量一次", size=30, fg=YEL)

note((40, 1105),
     "量測步驟\n"
     "1. 兩條 RCA 都插上，KA17 接手機，不要播音樂\n"
     "2. 電錶轉到交流電壓 V~（有 mV 檔就用 mV 檔）\n"
     "3. 開機，等保護板繼電器「喀」一聲\n"
     "4. 紅棒碰紅色端子、黑棒碰同一組的黑色端子，等讀數穩定後記下\n"
     "5. 換第二組再量一次\n"
     "注意：探棒只碰喇叭端子，不要碰到機殼或隔壁的端子。從機殼外面的端子量也一樣。",
     size=31)

Image.alpha_composite(im, ov).convert("RGB").save(dst, quality=90)
