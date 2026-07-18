"""Quantitative and experimental evidence templates."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import numpy as np

from .layout import label_panels, publication_subplots
from .palettes import BLUE_ORANGE, GRAY_ACCENT, categorical_colors
from .specs import FigureRecipe, VariableSpec


def geo_scatter_stats(
    groups: Mapping[str, tuple[np.ndarray, np.ndarray]],
    *,
    xscale="linear",
    yscale="linear",
    xlabel="X",
    ylabel="Y",
    high_value_window: tuple[float, float] | None = None,
):
    """Scatter plus marginal distribution with shape redundancy."""

    fig, axes = publication_subplots(1, 2, width="double", aspect=0.64)
    scatter_ax, dist_ax = axes.ravel()
    markers = ["o", "^", "D", "s"]
    colors = categorical_colors(len(groups))
    for idx, (name, (x, y)) in enumerate(groups.items()):
        x = np.asarray(x)
        y = np.asarray(y)
        scatter_ax.scatter(x, y, s=22, marker=markers[idx % len(markers)], facecolor=colors[idx], edgecolor="#222222", linewidth=0.45, alpha=0.8, label=name)
        finite = y[np.isfinite(y)]
        dist_ax.hist(finite, bins="auto", density=True, histtype="step", color=colors[idx], ls=["-", "--", "-."][idx % 3], label=name)
    if high_value_window:
        scatter_ax.axhspan(*high_value_window, color="#A9C7E8", alpha=0.2, zorder=-1)
    scatter_ax.set(xlabel=xlabel, ylabel=ylabel, xscale=xscale, yscale=yscale)
    dist_ax.set(xlabel=ylabel, ylabel="Density")
    scatter_ax.legend()
    dist_ax.legend()
    label_panels(axes)
    recipe = FigureRecipe("geo_scatter_stats", "stats", [VariableSpec(ylabel, "sequential")], {"xscale": xscale, "yscale": yscale, "group_count": len(groups)})
    return fig, axes, recipe


def uncertainty_plot(
    x,
    y,
    *,
    yerr=None,
    models: Mapping[str, np.ndarray] | None = None,
    constraint_windows: Sequence[tuple[float, float, str]] | None = None,
    xlabel="X",
    ylabel="Y",
):
    """Near-monochrome observation/model comparison with explicit uncertainty."""

    fig, axes = publication_subplots(1, 1, width="single", aspect=0.78)
    ax = axes[0, 0]
    for left, right, label in constraint_windows or []:
        ax.axvspan(left, right, color="#B8B8B8", alpha=0.22, lw=0)
        ax.text((left + right) / 2, 0.98, label, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7.0)
    ax.errorbar(x, y, yerr=yerr, fmt="o", mfc="white", mec="#111111", color="#111111", ecolor="#5F6368", capsize=2.5, lw=0.8, label="Observations")
    for idx, (name, values) in enumerate((models or {}).items()):
        ax.plot(x, values, color=GRAY_ACCENT[idx % len(GRAY_ACCENT)], ls=["-", "--", "-.", ":"][idx % 4], label=name)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.legend()
    recipe = FigureRecipe("uncertainty_plot", "stats", [VariableSpec(ylabel, "sequential")], {"has_uncertainty": yerr is not None, "model_count": len(models or {})})
    if yerr is None:
        recipe.warnings.append("未提供观测不确定性；若结论依赖测量误差，导出前应补充。")
    return fig, ax, recipe
