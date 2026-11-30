"""Speaker-ground loop through the protection board: now vs fixed.
Output: docs/diagrams/speaker_gnd_loop.png
Run: py -3.13 -X utf8 tools/draw_speaker_gnd_loop.py
"""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon

plt.rcParams["font.family"] = ["Microsoft JhengHei", "sans-serif"]
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/diagrams/speaker_gnd_loop.png"
RED = "#e8452c"; BLK = "#222"; HL = "#ff2d2d"; OK = "#1f9d3a"; BLUE = "#1f6fd1"


def box(ax, x, y, w, h, text, fc, fs=11, z=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec="#333", lw=1.5, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, zorder=z + 1)


def wire(ax, pts, c, lw=2.6, z=2, ls="-", alpha=1):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, c=c, lw=lw, zorder=z, ls=ls, alpha=alpha, solid_capstyle="round")


def dot(ax, x, y, c="k", r=0.09, z=6):
    ax.add_patch(Circle((x, y), r, fc=c, ec=c, zorder=z))


# geometry
PSU = (0.6, 0.6, 3.4, 2.0); STAR = (2.3, 1.6)
LAMP = (4.6, 3.0, 2.8, 1.6); RAMP = (9.4, 3.0, 2.8, 1.6)
PROT = (5.4, 6.6, 3.6, 1.3)
IN_X = {"L+": 5.85, "G1": 6.75, "G2": 7.65, "R+": 8.55}
POST = {"Lr": 5.0, "Lb": 5.8, "Rr": 8.6, "Rb": 9.4}
L_OUTP, L_OUTG = (5.6, 4.6), (6.4, 4.6)
R_OUTP, R_OUTG = (10.4, 4.6), (11.2, 4.6)


def common(ax, title, tc):
    ax.set_xlim(-0.2, 14.2); ax.set_ylim(-0.9, 10.6); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=17, color=tc, pad=4)
    # transformer + field
    for r, a in ((1.0, 1), (1.6, .5), (2.3, .3), (3.1, .18)):
        ax.add_patch(Circle((2.2, 5.6), r, fc="none", ec="#c77d2e", lw=1.5, ls="--" if r > 1 else "-",
                            alpha=a, zorder=1))
    ax.add_patch(Circle((2.2, 5.6), 1.0, fc="#e8c39e", ec="#8a5a2b", lw=2, zorder=3))
    ax.text(2.2, 5.6, "變壓器", ha="center", va="center", fontsize=11, zorder=4)
    ax.text(2.2, 8.95, "虛線＝漏出來的磁場", ha="center", fontsize=9.5, color="#a0601e")
    # boards
    box(ax, *PSU, "", "#cfe8cf")
    ax.text(PSU[0] + 0.15, PSU[1] + PSU[3] - 0.35, "電源板", fontsize=11, zorder=5)
    dot(ax, *STAR, r=0.13); ax.text(STAR[0] - 0.9, STAR[1] + 0.25, "星形接地點", ha="center", fontsize=9, zorder=5)
    box(ax, *LAMP, "左放大板", "#cfe8cf")
    box(ax, *RAMP, "右放大板", "#cfe8cf")
    box(ax, *PROT, "保護板", "#c9d7f5")
    ax.text(PROT[0] + PROT[2] + 0.15, PROT[1] + 0.15, "IN", fontsize=9)
    ax.text(PROT[0] + PROT[2] + 0.15, PROT[1] + PROT[3] - 0.35, "OUT", fontsize=9)
    # speaker posts
    for k, x in POST.items():
        c = RED if k.endswith("r") else BLK
        ax.add_patch(Circle((x, 9.6), 0.25, fc=c, ec="#333", zorder=5))
    ax.text(5.4, 10.15, "左喇叭端子", ha="center", fontsize=10)
    ax.text(9.0, 10.15, "右喇叭端子", ha="center", fontsize=10)
    # power GND wires from star to each amp (the 3-wire bundle, only GND drawn)
    wire(ax, [STAR, (5.2, 1.6), (5.2, 3.0)], BLK, z=4)
    wire(ax, [STAR, (2.3, 1.0), (11.6, 1.0), (11.6, 3.0)], BLK, z=4)
    ax.text(8.2, 0.55, "電源線的 GND（V+、V− 沒畫）", ha="center", fontsize=9, color="#555")
    # red (signal +) wires amp → prot IN → speaker red
    wire(ax, [L_OUTP, (5.6, 5.6), (IN_X["L+"], 5.6), (IN_X["L+"], 6.6)], RED)
    wire(ax, [R_OUTP, (10.4, 5.9), (IN_X["R+"], 5.9), (IN_X["R+"], 6.6)], RED)
    wire(ax, [(IN_X["L+"], 7.9), (IN_X["L+"], 8.6), (POST["Lr"], 8.6), (POST["Lr"], 9.35)], RED)
    wire(ax, [(IN_X["R+"], 7.9), (IN_X["R+"], 8.6), (POST["Rr"], 8.6), (POST["Rr"], 9.35)], RED)
    for p in (L_OUTP, L_OUTG, R_OUTP, R_OUTG):
        dot(ax, *p)


def now(ax):
    common(ax, "現在：喇叭黑線都進保護板 → 繞成一大圈", HL)
    # black wires amp GND → prot IN G1/G2 → OUT → speaker black
    wire(ax, [L_OUTG, (6.4, 5.3), (IN_X["G1"], 5.3), (IN_X["G1"], 6.6)], BLK)
    wire(ax, [R_OUTG, (11.2, 5.3), (IN_X["G2"], 5.3), (IN_X["G2"], 6.6)], BLK)
    wire(ax, [(IN_X["G1"], 7.9), (IN_X["G1"], 8.9), (POST["Lb"], 8.9), (POST["Lb"], 9.35)], BLK)
    wire(ax, [(IN_X["G2"], 7.9), (IN_X["G2"], 8.9), (POST["Rb"], 8.9), (POST["Rb"], 9.35)], BLK)
    # inside prot board: G1–G2 tied
    wire(ax, [(IN_X["G1"], 6.75), (IN_X["G2"], 6.75)], BLK, z=5)
    ax.text(7.2, 6.25, "板內相通", ha="center", fontsize=8.5, zorder=6)
    # loop highlight
    loop = [STAR, (5.2, 1.6), (5.2, 3.8), (6.4, 3.8), L_OUTG, (6.4, 5.3), (IN_X["G1"], 5.3),
            (IN_X["G1"], 6.75), (IN_X["G2"], 6.75), (IN_X["G2"], 5.3), (11.2, 5.3), R_OUTG,
            (11.2, 3.8), (11.6, 3.8), (11.6, 1.0), (2.3, 1.0), STAR]
    ax.add_patch(Polygon(loop, closed=True, fc=HL, alpha=0.13, ec="none", zorder=1.5))
    wire(ax, loop, HL, lw=7, z=1.8, alpha=0.55)
    ax.text(8.3, 2.2, "這一圈＝地迴路\n磁場穿過它 → 感應出電流 → 「嗡」",
            ha="center", fontsize=12.5, color=HL, fontweight="bold", zorder=7)
    # test mark
    ax.annotate("", xy=(9.2, 5.45), xytext=(11.9, 6.1), arrowprops=dict(arrowstyle="-|>", color=HL, lw=2.2), zorder=8)
    ax.text(9.0, 5.3, "✂", fontsize=30, color=HL, ha="center", va="center", zorder=8)
    ax.text(12.6, 6.3, "測試：先拔這條\n（斷電後）", fontsize=10.5, color=HL, ha="center",
            fontweight="bold", zorder=8)


def fixed(ax):
    common(ax, "改好：喇叭黑線直接回放大板，保護板只接一條地", OK)
    # speaker black direct from each amp
    wire(ax, [L_OUTG, (6.4, 5.0), (4.3, 5.0), (4.3, 8.9), (POST["Lb"], 8.9), (POST["Lb"], 9.35)], BLK, lw=3)
    wire(ax, [R_OUTG, (11.2, 5.0), (12.6, 5.0), (12.6, 8.9), (POST["Rb"], 8.9), (POST["Rb"], 9.35)], BLK, lw=3)
    ax.text(3.95, 7.3, "黑線直接\n回左板", ha="right", fontsize=10, color=OK, fontweight="bold")
    ax.text(12.85, 7.3, "黑線直接\n回右板", ha="left", fontsize=10, color=OK, fontweight="bold")
    # prot board single GND to star (J203/J204 middle pin)
    wire(ax, [(IN_X["G1"], 6.6), (IN_X["G1"], 6.1), (3.9, 6.1), (3.9, 2.4), (STAR[0] + 0.4, 2.4),
              (STAR[0] + 0.4, STAR[1] + 0.05), STAR], BLUE, lw=3)
    ax.text(0.6, 3.0, "保護板只留一條地線\n→ 電源板 J203／J204 中腳", fontsize=9.5, color=BLUE,
            fontweight="bold", zorder=7)
    ax.text(8.3, 2.2, "沒有圈了 → 磁場感應不出電流",
            ha="center", fontsize=12.5, color=OK, fontweight="bold", zorder=7)


fig, axes = plt.subplots(1, 2, figsize=(19, 8.4), dpi=130)
now(axes[0]); fixed(axes[1])
fig.tight_layout()
fig.savefig(OUT, facecolor="white")
print(OUT)
