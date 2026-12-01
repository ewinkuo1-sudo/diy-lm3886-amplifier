"""Concept sketch: the two amplifier grounds leave the PSU board from two different points (1.3 mV apart,
measured 2026-12-01 between the RCA shells with both RCA unplugged) vs. both from one point.
Usage: py -3.13 -X utf8 tools/draw_psu_ground_fix.py docs/diagrams/psu_ground_fix.png
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

plt.rcParams["font.family"] = "Microsoft JhengHei"
RED, INK, BLUE, GRN, ORG, GREY = "#D62828", "#1F2933", "#1D6FB8", "#2B6E2B", "#C77700", "#8A9099"


def panel(ax, title, sub, col, fixed):
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_aspect("equal"); ax.axis("off")
    ax.text(50, 98, title, ha="center", va="top", fontsize=18, weight="bold", color=INK)
    ax.text(50, 91, sub, ha="center", va="top", fontsize=13.5, weight="bold", color=col)
    # PSU board
    ax.add_patch(Rectangle((4, 22), 34, 56, fc="#E7F5E1", ec="#3A8F3A", lw=2))
    ax.text(21, 80, "電源板", ha="center", fontsize=13, color=INK)
    ax.add_patch(Rectangle((8, 56), 14, 16, fc="#3B6FD6", ec=INK)); ax.text(15, 64, "正電容組", ha="center", va="center", color="white", fontsize=10.5)
    ax.add_patch(Rectangle((8, 28), 14, 16, fc="#3B6FD6", ec=INK)); ax.text(15, 36, "負電容組", ha="center", va="center", color="white", fontsize=10.5)
    A, B = (30, 64), (30, 36)
    ax.plot([22, 30], [64, 64], color=INK, lw=3); ax.plot([22, 30], [36, 36], color=INK, lw=3)
    ax.plot([30, 30], [36, 64], color=ORG, lw=7, solid_capstyle="round")
    ax.text(28.3, 50, "板上銅箔\n（有充電電流）", ha="right", va="center", fontsize=9.5, color=ORG)
    for p, n in ((A, "地 A"), (B, "地 B")):
        ax.plot(*p, "o", ms=11, color=INK, zorder=5)
    ax.text(31, 68.5, "地 A", fontsize=11, color=INK, weight="bold")
    ax.text(31, 29.5, "地 B", fontsize=11, color=INK, weight="bold")
    # amp boards
    for y, n in ((56, "放大板 1"), (20, "放大板 2")):
        ax.add_patch(Rectangle((62, y), 22, 18, fc="#DCEBFA", ec=BLUE, lw=2))
        ax.text(73, y + 9, n, ha="center", va="center", fontsize=12.5, color=INK)
    g1, g2 = (62, 64), (62, 30)
    # RCA / source
    ax.add_patch(Rectangle((91, 40), 8, 14, fc="#333", ec="#111")); ax.text(95, 47, "訊\n源", ha="center", va="center", color="white", fontsize=11)
    ax.plot([84, 95, 95], [66, 66, 54], color=BLUE, lw=3); ax.plot([84, 95, 95], [28, 28, 40], color=BLUE, lw=3)
    ax.text(90, 69, "RCA 外層", ha="center", fontsize=10, color=BLUE)
    ax.text(90, 22.5, "RCA 外層", ha="center", fontsize=10, color=BLUE)
    if not fixed:
        ax.plot([A[0], g1[0]], [64, 64], color=INK, lw=4); ax.plot([B[0], 46, 46, g2[0]], [36, 36, 30, 30], color=INK, lw=4)
        ax.text(46, 66.5, "黑色地線", ha="center", fontsize=10, color=INK)
        ax.text(48, 25.5, "黑色地線", ha="left", fontsize=10, color=INK)
        ax.text(41, 50, "A、B 相差\n約 1.3 mV", ha="left", va="center", fontsize=13, color=RED, weight="bold")
        for a, b, r in (((60, 61), (34, 61), 0.0), ((34, 39), (60, 33), 0.0), ((86, 31), (93, 39), 0.0), ((93, 55), (86, 63), 0.0)):
            ax.add_patch(FancyArrowPatch(b, a, arrowstyle="-|>", mutation_scale=20, color=RED, lw=2.5, zorder=6))
        ax.text(50, 9, "1.3 mV 推著電流繞一圈，流過 RCA 外層 → 喇叭端 12 mV 哼聲", ha="center", fontsize=12.5, color=RED, weight="bold")
    else:
        ax.plot([A[0], g1[0]], [64, 64], color=INK, lw=4)
        ax.plot([46, 46, g2[0]], [64, 30, 30], color=GRN, lw=4)
        ax.plot(46, 64, "o", ms=13, color=GRN, zorder=6)
        ax.text(50, 71, "兩條地線在這裡會合", ha="center", fontsize=11, color=GRN, weight="bold")
        ax.plot([B[0], 40], [36, 36], color=GREY, lw=3, ls=":")
        ax.text(48.5, 44, "地 B 端子\n空著不接", ha="left", va="center", fontsize=10.5, color=GREY)
        ax.text(50, 9, "兩片放大板的地從同一點出發 → 沒有電壓差 → 圈裡沒有電流", ha="center", fontsize=12.5, color=GRN, weight="bold")


fig, axes = plt.subplots(1, 2, figsize=(16, 7.6), dpi=130)
panel(axes[0], "現在", "兩片放大板的地，從電源板上兩個不同的點拉出來", RED, False)
panel(axes[1], "改法", "把放大板 2 的黑色地線，改接到和放大板 1 同一點", GRN, True)
fig.text(0.5, 0.015, "示意圖：只畫地線，V+／V- 兩條電源線不動。", ha="center", fontsize=11, color=INK)
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.04, wspace=0.03)
fig.savefig(sys.argv[1], facecolor="white")
