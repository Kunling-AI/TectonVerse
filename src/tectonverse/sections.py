"""Cross-section and 2-D mechanism templates."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import matplotlib.patches as patches
import numpy as np

from .layout import label_panels, publication_subplots
from .palettes import OKABE_ITO, TOL_MUTED
from .specs import FigureRecipe, VariableSpec


def multi_profile_section(
    depth,
    profiles: Mapping[str, np.ndarray],
    *,
    uncertainty: Mapping[str, tuple[np.ndarray, np.ndarray]] | None = None,
    interfaces: Mapping[str, tuple[float, float]] | None = None,
    xlabel: str = "Value",
    depth_unit: str = "km",
):
    """Small-multiple depth profiles with shared axes and interface bands."""

    depth = np.asarray(depth)
    n = len(profiles)
    fig, axes = publication_subplots(1, n, width="double", aspect=0.85, sharey=True)
    styles = ["-", "--", "-.", ":"]
    for idx, ((name, values), ax) in enumerate(zip(profiles.items(), axes.ravel())):
        color = OKABE_ITO[idx % len(OKABE_ITO)]
        values = np.asarray(values)
        ax.plot(values, depth, color=color, ls=styles[idx % len(styles)], label=name)
        if uncertainty and name in uncertainty:
            low, high = uncertainty[name]
            ax.fill_betweenx(depth, low, high, color=color, alpha=0.18, linewidth=0)
        for interface, (top, bottom) in (interfaces or {}).items():
            face = "#B8B8B8" if interface.lower() == "moho" else "#F3E9A6"
            ax.axhspan(top, bottom, color=face, alpha=0.25, zorder=-1)
            ax.text(0.97, 0.5 * (top + bottom), interface, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=7.0)
        ax.set(title=name, xlabel=xlabel)
        ax.grid(axis="y", color="#E3E3E3", ls=":", lw=0.45)
        ax.invert_yaxis()
    axes[0, 0].set_ylabel(f"Depth ({depth_unit})")
    label_panels(axes)
    recipe = FigureRecipe("multi_profile_section", "section", [VariableSpec(xlabel, "sequential")], {"shared_depth": True, "interface_bands": list((interfaces or {}).keys())})
    return fig, axes, recipe


def mechanism_section(
    domains: Sequence[dict],
    *,
    arrows: Sequence[dict] | None = None,
    xlim=(0, 100),
    depth_max=200,
    title="Geological mechanism section",
    vertical_exaggeration: float = 1.0,
):
    """Draw a labeled conceptual section from polygon domains and process arrows."""

    fig, axes = publication_subplots(1, 1, width="double", aspect=0.55)
    ax = axes[0, 0]
    for idx, domain in enumerate(domains):
        polygon = np.asarray(domain["polygon"])
        patch = patches.Polygon(
            polygon,
            closed=True,
            facecolor=domain.get("color", TOL_MUTED[idx % len(TOL_MUTED)]),
            edgecolor=domain.get("edgecolor", "#333333"),
            linewidth=0.8,
            alpha=domain.get("alpha", 0.68),
            hatch=domain.get("hatch"),
        )
        ax.add_patch(patch)
        center = polygon.mean(axis=0)
        ax.text(*center, domain.get("label", f"Domain {idx + 1}"), ha="center", va="center")
    for idx, arrow in enumerate(arrows or []):
        start, end = arrow["start"], arrow["end"]
        ax.annotate(
            arrow.get("label", ""), xy=end, xytext=start,
            arrowprops={"arrowstyle": "->", "lw": 1.8, "color": arrow.get("color", OKABE_ITO[(idx + 1) % len(OKABE_ITO)])},
            color=arrow.get("color", OKABE_ITO[(idx + 1) % len(OKABE_ITO)]), ha="center",
        )
    ax.set(xlim=xlim, ylim=(depth_max, 0), xlabel="Horizontal distance", ylabel="Depth", title=title)
    ax.text(0.99, 0.02, f"VE = {vertical_exaggeration:g}×", transform=ax.transAxes, ha="right", va="bottom", fontsize=7)
    recipe = FigureRecipe("mechanism_section", "section", [], {"vertical_exaggeration": vertical_exaggeration, "domain_count": len(domains)})
    return fig, ax, recipe
