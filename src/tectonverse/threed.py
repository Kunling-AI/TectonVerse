"""Lightweight 3-D conceptual and multi-source templates."""

from __future__ import annotations

from collections.abc import Sequence

import matplotlib.pyplot as plt
import numpy as np

from .palettes import COLD_WARM, OKABE_ITO, recommend_style
from .specs import FigureRecipe, VariableSpec


def _new_3d(figsize=(7.2, 4.6)):
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")
    fig.subplots_adjust(left=0.02, right=0.94, bottom=0.04, top=0.92)
    return fig, ax


def conceptual_3d(
    surfaces: Sequence[dict],
    *,
    title="Conceptual lithosphere block",
    vertical_exaggeration=1.0,
    elev=24,
    azim=-58,
):
    """Compose labeled 3-D surfaces for a geological concept model."""

    fig, ax = _new_3d()
    for idx, surface in enumerate(surfaces):
        x = np.asarray(surface["x"])
        y = np.asarray(surface["y"])
        z = np.asarray(surface["z"]) * vertical_exaggeration
        ax.plot_surface(x, y, z, color=surface.get("color", ["#6FA8DC", "#E76F51", "#6C5AA8", "#E9C46A"][idx % 4]), alpha=surface.get("alpha", 0.72), edgecolor=surface.get("edgecolor", "none"), linewidth=0.25, antialiased=True)
        if surface.get("label"):
            ax.text(float(np.mean(x)), float(np.mean(y)), float(np.mean(z)), surface["label"], ha="center")
    ax.view_init(elev=elev, azim=azim)
    ax.set(xlabel="X", ylabel="Y", zlabel=f"Depth/elevation (VE {vertical_exaggeration:g}×)", title=title)
    ax.invert_zaxis()
    recipe = FigureRecipe("conceptual_3d", "three_d", [], {"vertical_exaggeration": vertical_exaggeration, "view": {"elev": elev, "azim": azim}})
    return fig, ax, recipe


def volume_fusion_view(
    points,
    values,
    *,
    reservoirs: Sequence[dict] | None = None,
    variable: VariableSpec | None = None,
    title="Tomography and event fusion",
    alpha=0.38,
    elev=22,
    azim=-62,
):
    """Point-cloud/hidden-structure preview with controlled transparency."""

    if alpha > 0.45:
        raise ValueError("三维等值体/点云默认透明度上限为 0.45")
    points = np.asarray(points)
    values = np.asarray(values)
    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError("points 必须为 (n, 3) 数组")
    variable = variable or VariableSpec("Event time", "time")
    style = recommend_style(variable, values)
    fig, ax = _new_3d()
    scatter = ax.scatter(points[:, 0], points[:, 1], points[:, 2], c=values, cmap=style.cmap, norm=style.norm, s=10, alpha=alpha, linewidth=0)
    for idx, item in enumerate(reservoirs or []):
        center = item["center"]
        ax.scatter(*center, s=item.get("size", 220), color=item.get("color", [OKABE_ITO[0], OKABE_ITO[1]][idx % 2]), edgecolor="#222222", linewidth=0.7, alpha=0.82, label=item.get("label"))
    if reservoirs:
        ax.legend()
    cb = fig.colorbar(scatter, ax=ax, pad=0.03, shrink=0.72)
    cb.set_label(f"{variable.name} ({variable.units})" if variable.units else variable.name)
    ax.view_init(elev=elev, azim=azim)
    ax.set(xlabel="X", ylabel="Y", zlabel="Depth", title=title)
    ax.invert_zaxis()
    recipe = FigureRecipe("volume_fusion_view", "three_d", [variable], {"alpha": alpha, "view": {"elev": elev, "azim": azim}, "occlusion_policy": "points before reservoirs"})
    return fig, ax, recipe
