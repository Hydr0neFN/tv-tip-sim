import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "figures.json").read_text(encoding="utf-8"))

# Palette shared by all repos. OURS = our result; STOCK = baseline.
OURS, OURS_LIGHT, OURS_PALE = "#f47230", "#f9a77e", "#fcd3be"
STOCK, STOCK_DARK = "#8c8c8c", "#555555"
BLUE, SKY, GREEN, PURPLE = "#0072b2", "#56b4e9", "#009e73", "#cc79a7"
INK, MUTED = "#222222", "#666666"

plt.rcParams.update({
    "font.size": 11, "axes.titlesize": 12, "axes.labelsize": 11,
    "axes.edgecolor": "#cccccc", "axes.labelcolor": MUTED, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": INK, "figure.dpi": 150, "savefig.dpi": 150,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "font.family": "DejaVu Sans",
})


def clean(ax, grid="x"):
    ax.grid(axis=grid, color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def finish(fig, name, source, y=-0.06):
    fig.text(0.01, y, source, fontsize=8.5, color=MUTED, ha="left", va="top")
    fig.savefig(HERE / name, bbox_inches="tight", pad_inches=0.2, facecolor="white")
    plt.close(fig)


def tipping():
    d = D["tipping"]
    colors = [STOCK, BLUE, PURPLE, OURS]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for (name, vals), col in zip(d["series"].items(), colors):
        ax.plot(d["sizes"], vals, marker="o", color=col, lw=2, label=name)
    ax.set_xticks(d["sizes"], [f"{s} in" for s in d["sizes"]])
    ax.set_ylim(0, 1.5)
    ax.set_ylabel("starts to tip forward at (g)")
    ax.set_title("From 55 in up, a plain pedestal stand tips sooner than the TV's own feet", loc="left")
    ax.legend(frameon=False, ncol=2, loc="upper right")
    clean(ax, grid="y")
    finish(fig, "tipping-threshold.png", "Model, not a measurement. Source: " + d["source"], y=0.01)


tipping()
