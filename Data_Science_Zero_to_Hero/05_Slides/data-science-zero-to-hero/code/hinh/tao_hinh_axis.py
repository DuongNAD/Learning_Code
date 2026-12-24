"""Vẽ hình minh họa axis cho Bài 2.1. Chạy: python tao_hinh_axis.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BANG = [[7.0, 8.5, 6.0, 9.0], [5.5, 6.0, 7.5, 8.0], [9.0, 9.5, 8.0, 7.0]]
MAU = ["#bfdbfe", "#fde68a", "#bbf7d0", "#fbcfe8"]
HS = ["Học sinh 1", "Học sinh 2", "Học sinh 3"]
MON = ["Môn 1", "Môn 2", "Môn 3", "Môn 4"]


def o(ax, x, y, chu, mau, dam=False):
    ax.add_patch(FancyBboxPatch((x + .06, y + .06), .88, .68,
                 boxstyle="round,pad=0,rounding_size=.1", fc=mau, ec="#334155"))
    ax.text(x + .5, y + .4, chu, ha="center", va="center", fontsize=19,
            color="#0f172a", weight="bold" if dam else "normal")


def ve(axis, ten):
    fig, ax = plt.subplots(figsize=(10, 6), dpi=160)
    ax.set_xlim(-1.7, 6.4)
    ax.set_ylim(-1.6, 4.0)
    ax.axis("off")
    for j, m in enumerate(MON):
        ax.text(j + .5, 3.15, m, ha="center", fontsize=15, color="#0f172a")
    for i, hang in enumerate(BANG):
        y = 2 - i * .8
        ax.text(-.1, y + .4, HS[i], ha="right", va="center", fontsize=15,
                color="#0f172a")
        for j, v in enumerate(hang):
            o(ax, j, y, f"{v:g}", MAU[j] if axis == 0 else MAU[i])
    mui = dict(arrowstyle="-|>", color="#dc2626", lw=2.5, mutation_scale=20)
    if axis == 0:
        for j in range(4):
            ax.annotate("", xy=(j + .5, -.3), xytext=(j + .5, .38), arrowprops=mui)
            o(ax, j, -1.15, f"{sum(r[j] for r in BANG):g}", MAU[j], True)
        ax.text(-.1, -.75, "sum(axis=0)", ha="right", va="center", fontsize=15,
                color="#dc2626", weight="bold")
        ax.text(2, 3.65, "axis=0: ép từ trên xuống, mỗi CỘT còn một số",
                ha="center", fontsize=18, color="#0f172a", weight="bold")
    else:
        for i, hang in enumerate(BANG):
            y = 2 - i * .8
            ax.annotate("", xy=(4.65, y + .4), xytext=(4.02, y + .4), arrowprops=mui)
            o(ax, 4.75, y, f"{sum(hang):g}", MAU[i], True)
        ax.text(5.25, 3.15, "sum(axis=1)", ha="center", fontsize=15,
                color="#dc2626", weight="bold")
        ax.text(2.2, 3.65, "axis=1: ép từ trái sang, mỗi HÀNG còn một số",
                ha="center", fontsize=18, color="#0f172a", weight="bold")
    fig.savefig(Path(__file__).parent / ten, facecolor="white",
                bbox_inches="tight")
    plt.close(fig)


ve(0, "axis0.png")
ve(1, "axis1.png")
