import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch

plt.rcParams["font.family"] = "Microsoft JhengHei"
plt.rcParams["axes.unicode_minus"] = False

RED = "#D62828"
GREY = "#9AA0A6"
INK = "#1F2933"
BLUE = "#1D6FB8"


def base(ax, title, sub, subcolor):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 13.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(5, 12.9, title, ha="center", va="top", fontsize=17, weight="bold", color=INK)
    ax.text(5, 12.1, sub, ha="center", va="top", fontsize=13.5, color=subcolor, weight="bold")
    # chassis
    ax.add_patch(Rectangle((0.8, 0.8), 8.4, 6.2, fc="#F3F4F6", ec=INK, lw=2))
    ax.text(0.95, 0.95, "機殼（俯視示意，非實際位置）", fontsize=9.5, color="#555", va="bottom")
    ax.text(9.1, 7.12, "後面板", fontsize=9.5, color="#555", ha="right", va="bottom")
    # boards
    for x, name in ((1.4, "左放大板"), (6.6, "右放大板")):
        ax.add_patch(Rectangle((x, 4.1), 2.0, 1.8, fc="#DCEBFA", ec=BLUE, lw=1.5))
        ax.text(x + 1.0, 4.3, name, ha="center", fontsize=11, color=INK)
    ax.add_patch(Rectangle((4.1, 4.1), 1.8, 1.8, fc="#E7F5E1", ec="#3A8F3A", lw=1.5))
    ax.text(5, 4.3, "電源板", ha="center", fontsize=11, color=INK)
    # transformer
    ax.add_patch(Circle((5, 2.3), 1.1, fc="#FFE8B3", ec="#B7791F", lw=1.8))
    ax.add_patch(Circle((5, 2.3), 0.35, fc="#F3F4F6", ec="#B7791F", lw=1.2))
    ax.text(5, 0.98 + 0.55, "", ha="center")
    ax.text(6.3, 2.3, "環形\n變壓器", ha="left", va="center", fontsize=10.5, color="#8A5A00")
    # KA17
    ax.add_patch(FancyBboxPatch((4.1, 10.75), 1.8, 0.7, boxstyle="round,pad=0.05",
                                fc="#333", ec="#111"))
    ax.text(5, 11.1, "KA17", ha="center", va="center", color="white", fontsize=11)
    ax.plot([5], [10.45], marker="s", ms=9, color=INK)
    ax.text(6.15, 11.1, "3.5 mm 插頭\n（左右共用一個地）", fontsize=9.5, color=INK, va="center")


def jacks(ax):
    for x in (2.4, 7.6):
        ax.plot([x], [7.0], marker="o", ms=10, mfc="white", mec=INK, mew=2, zorder=5)


def field(ax):
    for r in (1.7, 2.4, 3.1):
        ax.add_patch(Circle((5, 2.3), r, fc="none", ec="#E0A030", lw=1.1, ls=(0, (4, 4)), zorder=1))
    ax.text(1.0, 2.9, "漏磁場", fontsize=10, color="#B7791F")


fig, axes = plt.subplots(1, 3, figsize=(17, 8.2), dpi=130)

# ---- panel 1: both plugged
ax = axes[0]
base(ax, "① 兩條 RCA 都插", "地線繞成一大圈 → 有哼聲", RED)
field(ax)
loop = [(2.4, 5.4), (2.4, 7.0), (2.4, 9.3), (5, 10.45), (7.6, 9.3), (7.6, 7.0), (7.6, 5.4), (5, 5.4)]
ax.add_patch(Polygon(loop, closed=True, fc=RED, alpha=0.13, ec="none", zorder=2))
ax.add_patch(Polygon(loop, closed=True, fc="none", ec=RED, lw=3.2, zorder=4, joinstyle="round"))
ax.plot([5], [5.4], marker="*", ms=17, color="#3A8F3A", zorder=6)
ax.text(5, 4.85, "星形接地點", ha="center", fontsize=9.5, color="#2B6E2B", zorder=6)
jacks(ax)
ax.text(1.0, 8.6, "左 RCA\n外殼", fontsize=10.5, color=RED, ha="left")
ax.text(9.0, 8.6, "右 RCA\n外殼", fontsize=10.5, color=RED, ha="right")
ax.text(5, 8.1, "這塊面積\n就是「天線」", ha="center", va="center", fontsize=12.5, color=RED, weight="bold")

# ---- panel 2: one unplugged
ax = axes[1]
base(ax, "② 拔掉其中一條", "圈斷了 → 沒有哼聲（你剛測到的）", "#2B6E2B")
field(ax)
ax.plot([7.6, 7.6, 5, 5], [5.4, 9.3, 10.45, 10.45], color=INK, lw=3, zorder=4)
ax.plot([7.6, 5, 2.4], [5.4, 5.4, 5.4], color=INK, lw=3, zorder=4)
ax.plot([2.4, 2.4], [5.4, 7.0], color=INK, lw=3, zorder=4)
ax.plot([5, 2.9, 2.9], [10.45, 9.5, 8.2], color=GREY, lw=3, ls="--", zorder=3)
ax.plot([2.9], [8.2], marker="v", ms=11, color=GREY)
ax.plot([2.1,2.7],[7.45,8.0],color=RED,lw=4); ax.plot([2.1,2.7],[8.0,7.45],color=RED,lw=4)
ax.text(0.9, 8.9, "拔掉", fontsize=11.5, color=RED, weight="bold")
ax.plot([5], [5.4], marker="*", ms=17, color="#3A8F3A", zorder=6)
jacks(ax)
ax.text(5, 8.0, "沒有封閉的圈\n感應不出電流", ha="center", va="center", fontsize=12, color="#2B6E2B", weight="bold")

# ---- panel 3: bundled
ax = axes[2]
base(ax, "③ 兩條線併攏走", "圈還在，但面積變很小 → 哼聲變小", BLUE)
field(ax)
loop = [(4.75, 5.4), (4.75, 6.55), (2.4, 6.55), (2.4, 7.0), (2.4, 7.35), (4.88, 7.6),
        (4.88, 10.45), (5.12, 10.45), (5.12, 7.6), (7.6, 7.35), (7.6, 7.0), (7.6, 6.55),
        (5.25, 6.55), (5.25, 5.4)]
ax.add_patch(Polygon(loop, closed=True, fc=RED, alpha=0.13, ec="none", zorder=2))
ax.add_patch(Polygon(loop, closed=True, fc="none", ec=RED, lw=2.6, zorder=4, joinstyle="round"))
ax.plot([5], [5.4], marker="*", ms=17, color="#3A8F3A", zorder=6)
jacks(ax)
ax.annotate("機外：紅白兩條\n全程綁在一起", xy=(5.15, 9.0), xytext=(6.2, 9.3),
            fontsize=11, color=BLUE, weight="bold", va="center",
            arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.6))
ax.annotate("機內：兩條輸入線\n貼著走、離變壓器遠", xy=(3.4, 6.55), xytext=(0.95, 8.3),
            fontsize=11, color=BLUE, weight="bold", va="center",
            arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.6))

fig.text(0.5, 0.035,
         "紅線＝地線繞成的圈：左放大板地 → 左 RCA 外殼 → 3.5 mm 插頭 → 右 RCA 外殼 → 右放大板地 → 星形接地點 → 回左放大板。"
         "圈圍住的面積越大、離變壓器越近，哼聲越大。",
         ha="center", fontsize=11.5, color=INK)
fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.07, wspace=0.03)
fig.savefig(sys.argv[1], facecolor="white")
