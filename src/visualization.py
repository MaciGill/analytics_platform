import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns


COLORS = {
    "navy": "#0E2931",
    "dark_teal": "#12484C",
    "teal": "#2B7574",
    "crimson": "#861211",
    "off_white": "#E2E2E0",
    "white": "#FFFFFF",
    "light_teal": "#A9C4C1"
}

PALETTE = [
    COLORS["navy"],
    COLORS["dark_teal"],
    COLORS["teal"],
    COLORS["crimson"],
    COLORS["light_teal"]
]


def set_alone_style():
    sns.set_theme(
        style="whitegrid",
        context="notebook"
    )

    mpl.rcParams.update({
        "figure.figsize": (12, 6),
        "figure.dpi": 120,
        "figure.facecolor": COLORS["white"],
        "axes.facecolor": COLORS["white"],
        "axes.edgecolor": COLORS["off_white"],
        "axes.labelcolor": COLORS["navy"],
        "axes.titlecolor": COLORS["navy"],
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "text.color": COLORS["navy"],
        "xtick.color": COLORS["navy"],
        "ytick.color": COLORS["navy"],
        "grid.color": COLORS["off_white"],
        "grid.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.family": "DejaVu Sans"
    })

    sns.set_palette(PALETTE)


def plot_line(df, x, y, title="TREND OVER TIME", xlabel=None, ylabel=None):
    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        df[x],
        df[y],
        color=COLORS["teal"],
        linewidth=2.5,
        marker="o",
        markersize=4
    )

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold",
        loc="left",
        pad=15
    )

    ax.set_xlabel(xlabel if xlabel else x)
    ax.set_ylabel(ylabel if ylabel else y)

    ax.grid(
        axis="y",
        color=COLORS["off_white"]
    )

    plt.tight_layout()

    return fig, ax


set_alone_style()