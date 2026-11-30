"""Explain hum from floating ground: current state vs single-point fix.
Output: docs/diagrams/grounding_hum_explain.png
Run: py -3.13 -X utf8 tools/draw_grounding_hum.py
"""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch

plt.rcParams["font.family"] = ["Microsoft JhengHei", "sans-serif"]
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/diagrams/grounding_hum_explain.png"

RED = "#d62728"; GREEN = "#2ca02c"; BLUE = "#1f77b4"; GRAY = "#555"; ORANGE = "#ff7f0e"


def box(ax, x, y, w, h, text, fc, ec="#333", fs=11, lw=1.5, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def earth(ax, x, y, c="#333"):
    ax.plot([x, x], [y, y - 0.3], c=c, lw=2)
    for i, w in enumerate([0.35, 0.22, 0.09]):
        yy = y - 0.3 - i * 0.12
        ax.plot([x - w, x + w], [yy, yy], c=c, lw=2)


def wire(ax, pts, c, lw=3, ls="-", z=2, alpha=1.0):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, c=c, lw=lw, ls=ls, solid_capstyle="round", zorder=z, alpha=alpha)


def arrow(ax, p0, p1, c, rad=0.0, lw=2.5, ls="-"):
    ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>",
                                 mutation_scale=18, color=c, lw=lw, ls=ls, zorder=6))


def scene(ax, fixed):
    ax.set_xlim(0, 15.6); ax.set_ylim(-1.6, 10.6); ax.set_aspect("equal"); ax.axis("off")
    # wall outlet
    box(ax, 0.2, 6.2, 1.6, 1.4, "插座", "#eee")
    earth(ax, 1.0, 6.2)
    ax.text(1.0, 5.2, "大地", ha="center", fontsize=10)
    # chassis
    ax.add_patch(Rectangle((2.6, 1.0), 8.2, 8.4, fc="#f4f4f4", ec=GRAY, lw=5, zorder=0.5))
    ax.text(6.7, 9.75, "鐵殼（機殼）", ha="center", fontsize=12, color=GRAY)
    # IEC + mains cord
    box(ax, 2.3, 6.5, 0.9, 0.8, "IEC", "#ddd", fs=9)
    wire(ax, [(1.8, 6.9), (2.3, 6.9)], "#333", lw=2)
    # transformer
    ax.add_patch(Circle((4.6, 7.4), 0.9, fc="#e8c39e", ec="#8a5a2b", lw=2))
    ax.text(4.6, 7.4, "變壓器", ha="center", va="center", fontsize=10)
    # PSU star
    box(ax, 3.4, 3.4, 2.4, 1.8, "", "#cfe8cf")
    ax.text(4.6, 4.85, "電源板", ha="center", fontsize=10)
    ax.add_patch(Circle((4.6, 3.95), 0.18, fc="k"))
    ax.text(4.6, 4.25, "星形接地點", ha="center", fontsize=8.5)
    # amp board
    box(ax, 6.8, 3.4, 2.6, 1.8, "放大板\n（地＝GND）", "#cfe8cf", fs=10)
    wire(ax, [(4.78, 3.95), (6.8, 3.95)], "k", lw=2.5)
    # standoffs insulated
    for xx in (7.1, 9.1):
        ax.plot([xx, xx], [1.0, 3.4], c="#999", lw=3)
        ax.add_patch(Rectangle((xx - 0.2, 1.05), 0.4, 0.15, fc="#ffd54f", ec="#333"))
    ax.text(8.1, 1.5, "尼龍華司（絕緣）", ha="center", fontsize=8.5)
    # RCA jack on back wall, insulated
    ax.add_patch(Rectangle((10.62, 5.9), 0.36, 0.8, fc="#ffd54f", ec="#333"))
    ax.add_patch(Circle((11.1, 6.3), 0.28, fc="#c9a227", ec="#333", lw=1.5))
    ax.text(10.6, 7.05, "RCA\n絕緣墊片", ha="center", fontsize=8.5)
    wire(ax, [(9.4, 4.6), (10.3, 4.6), (10.3, 6.3), (10.82, 6.3)], "k", lw=2.5)
    # phone + KA17 + hand
    box(ax, 12.0, 5.7, 1.5, 1.2, "KA17", "#e0e0ff", fs=10)
    box(ax, 12.0, 3.2, 1.5, 2.0, "手機", "#e0e0ff", fs=10)
    wire(ax, [(11.38, 6.3), (12.0, 6.3)], "k", lw=2.5)
    wire(ax, [(12.75, 5.7), (12.75, 5.2)], "k", lw=2.5)
    ax.text(12.75, 2.75, "你的手／身體", ha="center", fontsize=9)
    # transformer stray coupling to ground system
    arrow(ax, (5.25, 6.75), (6.9, 5.25), ORANGE, rad=-0.2, ls="--")
    ax.text(6.7, 6.45, "變壓器的雜散電容\n讓「地」帶一點交流電", fontsize=8.5, color=ORANGE)

    if not fixed:
        # current path: amp GND → RCA sleeve → KA17 → phone → hand → earth
        path = [(8.1, 4.3), (9.4, 4.6), (10.3, 4.6), (10.3, 6.3), (12.0, 6.3), (12.75, 6.3), (12.75, 0.2)]
        wire(ax, path, RED, lw=7, z=0.9, alpha=0.75)
        for a, b in [((10.3, 4.9), (10.3, 5.9)), ((12.75, 2.5), (12.75, 1.0))]:
            arrow(ax, a, b, "#7a0000", lw=2.5)
        earth(ax, 12.75, 0.2, RED)
        ax.text(13.75, 2.0, "只剩這條路\n回大地\n（經過你的身體）", fontsize=10, color=RED, ha="left", fontweight="bold")
        ax.text(6.1, 0.15, "綠色 PE 線：還沒接", fontsize=10, color=GRAY)
        ax.text(6.7, -1.05, "電流流過 RCA 的地線 → 疊進訊號 → 喇叭「嗡」",
                ha="center", fontsize=12, color=RED, fontweight="bold")
        ax.set_title("現在：整台的地是浮的", fontsize=16, color=RED, pad=6)
    else:
        # chassis bolt
        bx, by = 3.2, 1.6
        ax.add_patch(Circle((bx, by), 0.22, fc="#bbb", ec="#333", lw=2))
        ax.text(bx + 0.35, by - 0.45, "機殼接地螺絲", fontsize=8.5)
        # PE green: IEC → bolt
        wire(ax, [(2.75, 6.5), (2.75, 2.6), (bx, 2.6), (bx, by + 0.22)], GREEN, lw=4)
        ax.text(0.1, 3.4, "① 綠色 PE 線\nIEC 地腳→機殼", fontsize=9.5, color=GREEN, fontweight="bold")
        # star → 10R||100n → bolt (blue)
        wire(ax, [(4.6, 3.77), (4.6, 2.9)], BLUE, lw=3)
        box(ax, 4.0, 2.15, 1.2, 0.7, "10Ω∥100nF", "#dbe9f7", ec=BLUE, fs=8.5)
        wire(ax, [(4.6, 2.15), (4.6, 1.6), (bx + 0.22, 1.6)], BLUE, lw=3)
        ax.text(5.4, 2.3, "② 唯一一條\n訊號地→機殼", fontsize=9.5, color=BLUE, fontweight="bold")
        # leak current path: amp → star → 10R||100n → bolt → PE → IEC → outlet earth
        path = [(8.1, 4.3), (6.8, 3.95), (4.6, 3.95), (4.6, 1.6), (bx, by), (2.75, 2.6), (2.75, 6.9), (1.0, 6.9), (1.0, 6.2)]
        wire(ax, [(8.1, 4.3), (6.8, 3.95), (4.6, 3.95), (4.6, 1.6), (bx, 1.6), (bx, 2.6), (2.75, 2.6), (2.75, 6.9), (1.0, 6.9), (1.0, 6.2)], GREEN, lw=7, z=0.9, alpha=0.6)
        for a, b in [((6.5, 3.75), (5.3, 3.75)), ((2.55, 3.4), (2.55, 5.4)), ((2.2, 7.15), (1.6, 7.15))]:
            arrow(ax, a, b, "#0b5d0b", lw=2.5)
        ax.text(12.75, 1.8, "手機這邊\n沒有電流流過", ha="center", fontsize=10, color=GREEN, fontweight="bold")
        ax.text(6.7, -1.05, "漏電有短路可回大地，不再擠過 RCA 地線 → 安靜",
                ha="center", fontsize=12, color=GREEN, fontweight="bold")
        ax.set_title("改好：PE 接好＋訊號地單點接機殼", fontsize=16, color=GREEN, pad=6)


fig, axes = plt.subplots(1, 2, figsize=(18, 8.6), dpi=130)
scene(axes[0], False)
scene(axes[1], True)
fig.tight_layout()
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, facecolor="white")
print(OUT)
