"""Numerical simulation and evolution templates."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import matplotlib.colors as mcolors
import numpy as np

from .layout import label_panels, publication_subplots
from .palettes import recommend_style
from .specs import FigureRecipe, VariableSpec


def simulation_grid(
    fields: Mapping[str, np.ndarray],
    times: Sequence,
    *,
    variable_specs: Mapping[str, VariableSpec] | None = None,
    extent=None,
):
    """Rows are variables, columns are time; color ranges are fixed per row."""

    rows = len(fields)
    cols = len(times)
    fig, axes = publication_subplots(rows, cols, width="double", aspect=1.08)
    specs = variable_specs or {}
    variables = []
    for row, (name, stack) in enumerate(fields.items()):
        stack = np.asarray(stack)
        if stack.shape[0] != cols:
            raise ValueError(f"{name!r} 的首维必须等于时间步数 {cols}")
        spec = specs.get(name, VariableSpec(name, "sequential"))
        variables.append(spec)
        style = recommend_style(spec, stack)
        last = None
        for col in range(cols):
            ax = axes[row, col]
            last = ax.imshow(stack[col], origin="lower", extent=extent, cmap=style.cmap, norm=style.norm, aspect="auto", rasterized=True)
            if row == 0:
                ax.set_title(f"t = {times[col]}")
            if col == 0:
                ax.set_ylabel(name)
            ax.set_xticks([])
            ax.set_yticks([])
        cb = fig.colorbar(last, ax=axes[row, :].tolist(), pad=0.008, shrink=0.82)
        cb.set_label(f"{name} ({spec.units})" if spec.units else name)
    label_panels(axes)
    recipe = FigureRecipe("simulation_grid", "simulation", variables, {"fixed_range_per_variable": True, "timesteps": list(map(str, times))})
    return fig, axes, recipe


def evolution_evidence_grid(
    panels: Sequence[dict],
    *,
    ncols=3,
    title="Evolution evidence chain",
):
    """Ordered multi-scale evidence panels with explicit zero/mask handling."""

    nrows = int(np.ceil(len(panels) / ncols))
    fig, axes = publication_subplots(nrows, ncols, width="double", aspect=0.8)
    variables = []
    for idx, ax in enumerate(axes.ravel()):
        if idx >= len(panels):
            ax.set_visible(False)
            continue
        panel = panels[idx]
        data = np.ma.masked_invalid(np.asarray(panel["data"], dtype=float))
        spec = panel.get("variable", VariableSpec(panel.get("title", f"Stage {idx + 1}"), "sequential"))
        variables.append(spec)
        style = recommend_style(spec, data)
        cmap = style.cmap
        if isinstance(cmap, str):
            cmap = __import__("matplotlib.pyplot", fromlist=["get_cmap"]).get_cmap(cmap).copy()
        elif isinstance(cmap, mcolors.Colormap):
            cmap = cmap.copy()
        cmap.set_bad("#D9D9D9")
        image = ax.imshow(data, origin="lower", cmap=cmap, norm=style.norm, aspect="auto")
        ax.set_title(panel.get("title", f"Stage {idx + 1}"))
        ax.set_xticks([])
        ax.set_yticks([])
        fig.colorbar(image, ax=ax, pad=0.02, shrink=0.72)
    label_panels(axes)
    fig.suptitle(title)
    recipe = FigureRecipe("evolution_evidence_grid", "simulation", variables, {"panel_order": "left-to-right, top-to-bottom", "masked_color": "#D9D9D9"})
    return fig, axes, recipe
