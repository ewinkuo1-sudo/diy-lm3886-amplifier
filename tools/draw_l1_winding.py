# -*- coding: utf-8 -*-
"""L1 0.7 uH 空心電感繞製四步驟圖（pyvista 算圖 + matplotlib 加中文圖說）。
輸出：docs/diagrams/l1_winding_steps.png
執行：py -3.13 tools/draw_l1_winding.py
"""
import os
import sys
import numpy as np
import pyvista as pv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "diagrams", "l1_winding_steps.png")
TMP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs", "diagrams")

WIRE_R = 0.5          # 線徑 1.0
R = 5.5               # 平均半徑（棒 10 + 線 1）/2
PITCH = 1.07          # 含漆膜
TURNS = 9.5           # 兩腳自然同朝下
LEN = PITCH * TURNS   # 線圈長

COPPER = (0.78, 0.38, 0.14)
TIN = (0.86, 0.87, 0.90)
STEEL = (0.62, 0.65, 0.70)
BOARD = (0.05, 0.38, 0.20)


def tube(points, r=WIRE_R):
    return pv.lines_from_points(np.array(points, dtype=float)).tube(radius=r, n_sides=24)


def helix():
    t = np.linspace(0, 2 * np.pi * TURNS, 1200)
    pts = np.c_[PITCH * t / (2 * np.pi), R * np.cos(t), R * np.sin(t)]
    return pv.Spline(pts, 2400).tube(radius=WIRE_R, n_sides=24)


def add_wire(p, pts, color=COPPER):
    p.add_mesh(tube(pts), color=color, smooth_shading=True, specular=0.6, specular_power=30)
    for q in pts:
        p.add_mesh(pv.Sphere(radius=WIRE_R, center=q), color=color, smooth_shading=True,
                   specular=0.6, specular_power=30)


def add_coil(p):
    p.add_mesh(helix(), color=COPPER, smooth_shading=True, specular=0.7, specular_power=30)


def label(p, pos, text, size=30):
    p.add_point_labels(np.array([pos], dtype=float), [text], font_size=size, shape=None,
                       text_color="black", show_points=False, always_visible=True, bold=True)


def new_plotter():
    p = pv.Plotter(off_screen=True, window_size=(1300, 950))
    p.set_background("white")
    p.enable_anti_aliasing("ssaa")
    return p


def shot(p, name, pos, focal, zoom=1.0):
    p.camera_position = [pos, focal, (0, 0, 1)]
    p.camera.zoom(zoom)
    path = os.path.join(TMP, name)
    p.screenshot(path)
    p.close()
    return path


A = (0.0, R, 0.0)        # 起點（切線朝下）
B = (LEN, -R, 0.0)       # 終點（切線朝下）
FOCAL = (LEN / 2, 0, -4)
CAM = (LEN / 2 + 38, -62, 34)

# ---- 1 繞在圓棒上 ----
p = new_plotter()
rod = pv.Cylinder(center=(LEN / 2 + 6, 0, 0), direction=(1, 0, 0), radius=5.0, height=70, resolution=80)
p.add_mesh(rod, color=STEEL, smooth_shading=True, specular=0.8, specular_power=40)
add_coil(p)
add_wire(p, [A, (0, R, -30)])
add_wire(p, [B, (LEN, -R, -30)])
label(p, (44, 0, 7), "10 mm rod")
label(p, (-9, R, -22), "30 mm")
img1 = shot(p, "_l1_s1.png", (LEN / 2 + 48, -78, 40), (LEN / 2 + 4, 0, -9), 1.25)

# ---- 2 抽出圓棒 ----
p = new_plotter()
rod = pv.Cylinder(center=(LEN / 2 + 52, 0, 0), direction=(1, 0, 0), radius=5.0, height=60, resolution=80)
p.add_mesh(rod, color=STEEL, smooth_shading=True, specular=0.8, specular_power=40, opacity=0.55)
add_coil(p)
add_wire(p, [A, (0, R, -30)])
add_wire(p, [B, (LEN, -R, -30)])
arrow = pv.Arrow(start=(LEN + 4, 0, 13), direction=(1, 0, 0), scale=20, tip_length=0.3,
                 tip_radius=0.12, shaft_radius=0.045)
p.add_mesh(arrow, color=(0.85, 0.15, 0.15))
img2 = shot(p, "_l1_s2.png", (LEN / 2 + 62, -92, 46), (LEN / 2 + 18, 0, -9), 1.25)

# ---- 3 折腳到 20 mm、刮漆上錫 ----
ZB = -7.0   # 線圈底下橫走的高度
ZE = -15.0  # 腳尖
XL = LEN / 2 - 10.0
XR = LEN / 2 + 10.0
STRIP = -9.0  # 這以下刮漆上錫


def formed_legs(p):
    add_wire(p, [A, (0, R, ZB), (XL, 0, ZB), (XL, 0, STRIP)])
    add_wire(p, [B, (LEN, -R, ZB), (XR, 0, ZB), (XR, 0, STRIP)])
    add_wire(p, [(XL, 0, STRIP), (XL, 0, ZE)], TIN)
    add_wire(p, [(XR, 0, STRIP), (XR, 0, ZE)], TIN)


p = new_plotter()
add_coil(p)
formed_legs(p)
dim = pv.lines_from_points(np.array([(XL, 0, ZE - 3), (XR, 0, ZE - 3)], dtype=float)).tube(radius=0.12)
p.add_mesh(dim, color="black")
for x in (XL, XR):
    p.add_mesh(pv.lines_from_points(np.array([(x, 0, ZE - 1), (x, 0, ZE - 5)], dtype=float)).tube(radius=0.12),
               color="black")
label(p, (LEN / 2 - 3.5, 0, ZE - 6.5), "20 mm")
label(p, (XR + 2, 0, -12.5), "strip + tin")
img3 = shot(p, "_l1_s3.png", CAM, (LEN / 2, 0, -7), 1.15)

# ---- 4 焊上板子（L1 與 R7 並聯）----
p = new_plotter()
ZT = -8.5  # 板面
board = pv.Box(bounds=(XL - 9, XR + 9, -17, 9, ZT - 1.6, ZT))
p.add_mesh(board, color=BOARD, smooth_shading=False, specular=0.2)
for x in (XL, XR):
    for y in (0.0, -11.0):
        pad = pv.Cylinder(center=(x, y, ZT + 0.03), direction=(0, 0, 1), radius=1.6, height=0.08, resolution=60)
        p.add_mesh(pad, color=TIN, specular=0.8)
        cone = pv.Cone(center=(x, y, ZT + 0.5), direction=(0, 0, 1), height=1.0, radius=1.3, resolution=40)
        p.add_mesh(cone, color=TIN, smooth_shading=True, specular=0.9)
add_coil(p)
add_wire(p, [A, (0, R, ZB), (XL, 0, ZB), (XL, 0, ZT - 3.5)])
add_wire(p, [B, (LEN, -R, ZB), (XR, 0, ZB), (XR, 0, ZT - 3.5)])
# R7 10 ohm 2 W
ry, rz = -11.0, ZT + 3.2
body = pv.Cylinder(center=(LEN / 2, ry, rz), direction=(1, 0, 0), radius=2.4, height=11, resolution=60)
p.add_mesh(body, color=(0.35, 0.55, 0.75), smooth_shading=True, specular=0.4)
for x, c in ((LEN / 2 - 3.2, (0.45, 0.25, 0.1)), (LEN / 2 - 1.2, (0.05, 0.05, 0.05)),
             (LEN / 2 + 0.8, (0.05, 0.05, 0.05)), (LEN / 2 + 3.4, (0.8, 0.65, 0.2))):
    band = pv.Cylinder(center=(x, ry, rz), direction=(1, 0, 0), radius=2.45, height=0.9, resolution=60)
    p.add_mesh(band, color=c)
p.add_mesh(tube([(XL, ry, ZT - 3.5), (XL, ry, rz), (XR, ry, rz), (XR, ry, ZT - 3.5)], 0.4), color=TIN,
           smooth_shading=True, specular=0.8)
label(p, (LEN / 2 - 4, -16.2, ZT + 0.3), "R7 10R")
img4 = shot(p, "_l1_s4.png", (LEN / 2 + 40, -66, 40), (LEN / 2, -4, -6), 1.2)

# ---- 合成 ----
plt.rcParams["font.family"] = "Microsoft JhengHei"
titles = [
    "① 繞：漆包線在 10 mm 圓棒上緊貼繞 9 圈半",
    "② 抽：把圓棒抽掉，線圈會微微彈開",
    "③ 折：兩腳折到相距 20 mm，腳尖刮漆上錫",
    "④ 焊：插進 L1 兩孔，線圈離板面約 2 mm",
]
notes = [
    "頭尾各留 3 cm 直線；繞 9 圈半時兩隻腳剛好都朝下",
    "不要留任何鐵芯、螺絲在線圈裡",
    "銀色那段是刮掉漆膜的地方，沒刮乾淨吃不了錫",
    "旁邊藍色的是 R7（10 Ω），在板上和 L1 並聯",
]
fig, axes = plt.subplots(2, 2, figsize=(15, 12.8), dpi=130)
for ax, img, t, n in zip(axes.ravel(), (img1, img2, img3, img4), titles, notes):
    ax.imshow(plt.imread(img))
    ax.set_title(t, fontsize=17, fontweight="bold", loc="left", pad=8)
    ax.text(0.0, -0.035, n, transform=ax.transAxes, fontsize=14, color="#333333", va="top")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#bbbbbb")
fig.suptitle("L1 輸出電感（0.7 µH 空心）怎麼繞　線徑 1.0 mm，一聲道一顆，共兩顆", fontsize=20,
             fontweight="bold", x=0.02, ha="left")
fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.05, wspace=0.06, hspace=0.24)
fig.savefig(OUT, facecolor="white")
print(OUT)
