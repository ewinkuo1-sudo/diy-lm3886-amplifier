"""Which plug pin is which, and the two continuity checks to the chassis (2026-12-01).
py -3.13 -X utf8 tools/draw_plug_continuity.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "docs/diagrams/plug_continuity_check.png"
W, H = 2100, 1500
INK, GREY, GREEN, RED, BLUE = (30, 30, 30), (120, 120, 120), (20, 150, 60), (215, 40, 40), (40, 90, 200)
METAL, BODY = (205, 205, 210), (55, 55, 60)


def font(size, bold=True):
    return ImageFont.truetype(r"C:\Windows\Fonts\msjhbd.ttc" if bold else r"C:\Windows\Fonts\msjh.ttc", size)


img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)


def ctext(x, y, t, f, fill=INK):
    d.text((x - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill)


def plug(cx, cy, s=1.0, hi=None):
    """Plug seen from the pin side: two flat blades on top, round pin below."""
    r = 190 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BODY, outline=INK, width=5)
    pins = {
        "L": [cx - 95 * s, cy - 110 * s, cx - 65 * s, cy - 10 * s],
        "R": [cx + 65 * s, cy - 110 * s, cx + 95 * s, cy - 10 * s],
    }
    for k, b in pins.items():
        d.rectangle(b, fill=METAL, outline=RED if hi == "flat" else INK, width=8 if hi == "flat" else 3)
    g = [cx - 30 * s, cy + 50 * s, cx + 30 * s, cy + 110 * s]
    d.ellipse(g, fill=METAL, outline=GREEN if hi == "round" else INK, width=8 if hi == "round" else 3)
    return {"L": (cx - 80 * s, cy - 60 * s), "R": (cx + 80 * s, cy - 60 * s), "G": (cx, cy + 80 * s)}


def chassis(x, y, w=330, h=170):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(150, 165, 180), outline=INK, width=4)
    d.ellipse([x + w / 2 - 22, y + h / 2 - 22, x + w / 2 + 22, y + h / 2 + 22], fill=METAL, outline=INK, width=3)
    ctext(x + w / 2, y + h + 8, "機殼沒漆的金屬", font(28, False), GREY)
    return (x + w / 2, y + h / 2)


def meter(cx, y, text, color):
    d.rounded_rectangle([cx - 150, y, cx + 150, y + 150], 18, fill=(250, 200, 40), outline=INK, width=4)
    d.rectangle([cx - 120, y + 22, cx + 120, y + 92], fill=(215, 230, 210), outline=INK, width=3)
    ctext(cx, y + 28, text, font(46), color)
    ctext(cx, y + 100, "蜂鳴檔", font(30, False), INK)
    return (cx - 90, y + 150), (cx + 90, y + 150)


def lead(a, b, color):
    d.line([a, (a[0], (a[1] + b[1]) / 2), (b[0], (a[1] + b[1]) / 2), b], fill=color, width=9, joint="curve")
    d.ellipse([b[0] - 13, b[1] - 13, b[0] + 13, b[1] + 13], fill=color)


ctext(W / 2, 30, "電源線插頭的「圓腳」和「扁腳」，以及兩個導通檢查", font(56))
ctext(W / 2, 108, "電源線插在機器後面，另一頭拿在手上，不要插牆上插座", font(36, False), RED)

# ---- panel 1: which pin is which ----
d.rounded_rectangle([40, 190, 680, 1300], 24, outline=(200, 200, 200), width=4)
ctext(360, 215, "插頭長這樣（從金屬腳那面看）", font(38))
p = plug(360, 560, 1.25)
d.line([p["L"], (150, 330)], fill=RED, width=5); d.line([p["R"], (570, 330)], fill=RED, width=5)
ctext(150, 280, "扁腳", font(40), RED); ctext(570, 280, "扁腳", font(40), RED)
d.line([p["G"], (360, 860)], fill=GREEN, width=5)
ctext(360, 865, "圓腳", font(44), GREEN)
ctext(360, 960, "扁腳 ×2＝火線、中性線（送電）", font(32, False))
ctext(360, 1010, "圓腳 ×1＝地線（保護用）", font(32, False))
ctext(360, 1110, "如果你的插頭只有兩支扁腳、", font(30, False), GREY)
ctext(360, 1152, "沒有圓腳：告訴我，", font(30, False), GREY)
ctext(360, 1194, "那條線沒有地線，接地不會生效。", font(30, False), GREY)

# ---- panel 2: round pin -> chassis must beep ----
for x0, title, hi, res, col, note in [
    (730, "檢查 1：圓腳 → 機殼", "round", "嗶  通", GREEN, "要嗶。表示地線有接到機殼。"),
    (1410, "檢查 2：扁腳 → 機殼", "flat", "不嗶", RED, "不能嗶。兩支扁腳各量一次，\n電源開關開、關也各量一次。"),
]:
    d.rounded_rectangle([x0, 190, x0 + 650, 1300], 24, outline=col, width=5)
    ctext(x0 + 325, 215, title, font(40), col)
    a, b = meter(x0 + 325, 300, res, col)
    p = plug(x0 + 180, 800, 0.8, hi)
    c = chassis(x0 + 340, 720, 280, 150)
    lead(a, p["G"] if hi == "round" else p["L"], RED)
    lead(b, c, INK)
    y = 1040
    for line in note.split("\n"):
        ctext(x0 + 325, y, line, font(34), col); y += 50
    if hi == "flat":
        ctext(x0 + 325, 1160, "嗶了＝市電碰到機殼，絕對不要插電，", font(30, False), INK)
        ctext(x0 + 325, 1202, "先告訴我。", font(30, False), INK)
    else:
        ctext(x0 + 325, 1120, "不嗶＝地線沒接好，", font(30, False), INK)
        ctext(x0 + 325, 1162, "檢查電源座地腳那條線和螺絲。", font(30, False), INK)

d.rounded_rectangle([40, 1340, W - 40, 1460], 18, outline=(230, 120, 0), width=4, fill=(255, 245, 230))
ctext(W / 2, 1368, "另外兩顆 IC：一支表棒碰 IC 的金屬背板，一支碰散熱片沒漆的地方 → 不能嗶。",
      font(34), (190, 80, 0))
img.save(OUT, optimize=True)
print(OUT)
