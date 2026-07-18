"""Metadata-driven routing for common plotting tasks."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from .layout import publication_subplots
from .palettes import recommend_style
from .specs import FigureRecipe, VariableSpec


def smart_plot(data, *, variable: VariableSpec, plot_kind="field", x=None, y=None, title=None):
    """Create a sensible first figure from data and scientific metadata."""

    values = np.asarray(data)
    style = recommend_style(variable, values)
    fig, axes = publication_subplots(1, 1, width="single", aspect=0.82)
    ax = axes[0, 0]
    if plot_kind == "field" or values.ndim == 2:
        extent = None
        if x is not None and y is not None:
            extent = [np.min(x), np.max(x), np.min(y), np.max(y)]
        image = ax.imshow(values, origin="lower", cmap=style.cmap, norm=style.norm, extent=extent, aspect="auto", rasterized=True)
        if variable.kind == "signed":
            center = 0.0 if variable.center is None else variable.center
            ax.contour(values, levels=[center], colors="#333333", linewidths=0.6, extent=extent)
        cb = fig.colorbar(image, ax=ax, pad=0.02, shrink=0.78)
        cb.set_label(f"{variable.name} ({variable.units})" if variable.units else variable.name)
    elif plot_kind == "line" or values.ndim == 1:
        xx = np.arange(values.size) if x is None else np.asarray(x)
        ax.plot(xx, values, color="#0072B2")
        ax.set_ylabel(f"{variable.name} ({variable.units})" if variable.units else variable.name)
    else:
        raise ValueError(f"不支持的 plot_kind: {plot_kind}")
    ax.set_title(title or variable.name)
    recipe_variable = VariableSpec(**variable.as_dict())
    if recipe_variable.kind == "signed" and recipe_variable.center is None:
        recipe_variable.center = 0.0
    recipe = FigureRecipe("smart_plot", "auto", [recipe_variable], {"plot_kind": plot_kind, "style_explanation": style.explanation, "redundant_encoding": style.redundant_encoding})
    return fig, axes, recipe

