"""Multi-panel layout and annotation utilities."""

from __future__ import annotations

import string

import matplotlib.pyplot as plt
import numpy as np


def publication_subplots(
    nrows: int,
    ncols: int,
    *,
    width: str | float = "double",
    aspect: float = 0.72,
    sharex=False,
    sharey=False,
    **kwargs,
):
    """Create a compact journal layout in single- or double-column width."""

    width_in = {"single": 3.5, "double": 7.2}.get(width, width)
    height = float(width_in) * aspect * nrows / max(ncols, 1)
    return plt.subplots(
        nrows,
        ncols,
        figsize=(float(width_in), height),
        sharex=sharex,
        sharey=sharey,
        constrained_layout=True,
        squeeze=False,
        **kwargs,
    )


def label_panels(axes, labels=None, *, x=-0.10, y=1.04, weight="bold") -> None:
    flat = np.asarray(axes, dtype=object).ravel()
    labels = labels or list(string.ascii_lowercase)
    for ax, label in zip(flat, labels):
        if ax.get_visible():
            ax.text(x, y, str(label), transform=ax.transAxes, ha="left", va="bottom", fontweight=weight)


def add_scalebar(ax, length: float, *, label: str | None = None, location=(0.07, 0.07)) -> None:
    x0, y0 = location
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    x = xmin + x0 * (xmax - xmin)
    y = ymin + y0 * (ymax - ymin)
    ax.plot([x, x + length], [y, y], color="#111111", lw=2.0, solid_capstyle="butt", zorder=20)
    ax.text(x + length / 2, y + 0.025 * (ymax - ymin), label or f"{length:g}", ha="center", va="bottom")


def add_north_arrow(ax, *, location=(0.92, 0.12), size=0.08) -> None:
    x, y = location
    ax.annotate(
        "N",
        xy=(x, y + size),
        xytext=(x, y),
        xycoords="axes fraction",
        ha="center",
        va="center",
        fontweight="bold",
        arrowprops={"arrowstyle": "-|>", "color": "#111111", "lw": 1.0},
    )

