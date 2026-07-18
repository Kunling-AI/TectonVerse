"""Map and spatial-distribution templates."""

from __future__ import annotations

from collections.abc import Mapping

import matplotlib.pyplot as plt
import numpy as np

from .layout import add_north_arrow, add_scalebar, label_panels, publication_subplots
from .palettes import categorical_colors, recommend_style
from .projection import choose_projection
from .specs import FigureRecipe, VariableSpec


def regional_geology_map(
    lon,
    lat,
    field=None,
    *,
    points: Mapping[str, tuple] | None = None,
    variable: VariableSpec | None = None,
    title: str = "Regional geology and observations",
    scale_length: float | None = None,
    ax=None,
):
    """Low-saturation context field plus high-contrast thematic point layers."""

    lon = np.asarray(lon)
    lat = np.asarray(lat)
    if ax is None:
        fig, axes = publication_subplots(1, 1, width="single", aspect=0.82)
        ax = axes[0, 0]
    else:
        fig = ax.figure
    artist = None
    if field is not None:
        variable = variable or VariableSpec("Topography", "sequential", cmap="cividis")
        style = recommend_style(variable, field)
        artist = ax.pcolormesh(lon, lat, np.asarray(field), cmap=style.cmap, norm=style.norm, shading="auto", alpha=0.52, rasterized=True)
        cb = fig.colorbar(artist, ax=ax, pad=0.02, shrink=0.78)
        cb.set_label(f"{variable.name} ({variable.units})" if variable.units else variable.name)

    markers = ["^", "o", "s", "D", "P", "X"]
    for index, (name, values) in enumerate((points or {}).items()):
        x, y = values[:2]
        ax.scatter(x, y, s=26, marker=markers[index % len(markers)], color=categorical_colors(index + 1)[-1], edgecolor="white", linewidth=0.55, label=name, zorder=10)
    if points:
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=min(3, len(points)))
    ax.set(xlabel="Longitude (°)", ylabel="Latitude (°)")
    ax.set_title(title, pad=34)
    ax.grid(color="#D5DADF", lw=0.45, ls=":", zorder=-1)
    add_north_arrow(ax)
    if scale_length:
        add_scalebar(ax, scale_length, label=f"{scale_length:g}°")
    projection = choose_projection(float(np.nanmin(lon)), float(np.nanmax(lon)), float(np.nanmin(lat)), float(np.nanmax(lat)))
    recipe = FigureRecipe("regional_geology_map", "map", [variable] if variable else [], {"projection_recommendation": projection, "scale_length": scale_length})
    return fig, ax, recipe


def global_distribution_map(
    groups: Mapping[str, tuple],
    *,
    distances: Mapping[str, np.ndarray] | None = None,
    title: str = "Global distribution and distance evidence",
):
    """Global point distribution with an optional empirical CDF panel."""

    cols = 2 if distances else 1
    fig, axes = publication_subplots(1, cols, width="double" if cols == 2 else "single", aspect=0.65)
    map_ax = axes[0, 0]
    colors = categorical_colors(len(groups))
    markers = ["o", "s", "^", "D", "P"]
    map_ax.set_facecolor("#F7F7F7")
    for idx, (name, coords) in enumerate(groups.items()):
        lon, lat = coords
        map_ax.scatter(lon, lat, s=20, marker=markers[idx % len(markers)], color=colors[idx], edgecolor="white", linewidth=0.45, label=name, alpha=0.92)
    map_ax.set(xlim=(-180, 180), ylim=(-90, 90), xlabel="Longitude (°)", ylabel="Latitude (°)")
    map_ax.set_xticks(np.arange(-180, 181, 60))
    map_ax.set_yticks(np.arange(-90, 91, 30))
    map_ax.grid(color="#D9D9D9", ls=":", lw=0.5)
    map_ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=min(3, len(groups)))
    if distances:
        cdf_ax = axes[0, 1]
        for idx, (name, values) in enumerate(distances.items()):
            values = np.sort(np.asarray(values, dtype=float))
            y = np.arange(1, len(values) + 1) / max(len(values), 1)
            cdf_ax.plot(values, y, color=colors[idx], label=name, ls=["-", "--", "-."][idx % 3])
        cdf_ax.set(xlabel="Distance", ylabel="Empirical CDF", ylim=(0, 1))
        cdf_ax.legend()
        label_panels(axes, ["a", "b"])
    fig.suptitle(title)
    recipe = FigureRecipe("global_distribution_map", "map", [], {"projection_recommendation": "robinson", "has_cdf": bool(distances)})
    return fig, axes[:, :cols], recipe
