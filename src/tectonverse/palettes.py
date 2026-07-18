"""Scientific palette recommendation and validation."""

from __future__ import annotations

import warnings
from dataclasses import dataclass

import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np

from .specs import VariableSpec

OKABE_ITO = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#F0E442", "#000000"]
TOL_MUTED = ["#332288", "#88CCEE", "#44AA99", "#117733", "#999933", "#DDCC77", "#CC6677", "#882255", "#AA4499", "#DDDDDD"]
BLUE_ORANGE = ["#145DA0", "#E69F00"]
GRAY_ACCENT = ["#111111", "#5F6368", "#B8B8B8", "#5E3C99"]
COLD_WARM = ["#2C6DB2", "#F2F2F2", "#D9822B"]
FORBIDDEN_CMAPS = {"jet", "rainbow", "gist_rainbow", "nipy_spectral"}


@dataclass(frozen=True)
class StyleRecommendation:
    cmap: str | mcolors.Colormap | list[str]
    norm: mcolors.Normalize | None
    redundant_encoding: str
    explanation: str


def _resolve_limits(data, spec: VariableSpec) -> tuple[float, float]:
    values = np.asarray(data, dtype=float)
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return (0.0, 1.0)
    lo = float(np.nanmin(finite)) if spec.vmin is None else float(spec.vmin)
    hi = float(np.nanmax(finite)) if spec.vmax is None else float(spec.vmax)
    if lo == hi:
        hi = lo + 1.0
    return lo, hi


def validate_cmap(cmap: str | mcolors.Colormap, *, strict: bool = True):
    name = cmap if isinstance(cmap, str) else cmap.name
    if name.lower() in FORBIDDEN_CMAPS:
        message = f"色带 {name!r} 默认禁用：明度不单调且容易产生虚假边界。"
        if strict:
            raise ValueError(message)
        warnings.warn(message, UserWarning, stacklevel=2)
    return cmap


def categorical_colors(n: int, palette: str = "okabe_ito") -> list[str]:
    base = OKABE_ITO if palette == "okabe_ito" else TOL_MUTED
    if n <= len(base):
        return base[:n]
    cmap = plt.get_cmap("tab20")
    return [mcolors.to_hex(cmap(i / max(n - 1, 1))) for i in range(n)]


def recommend_style(spec: VariableSpec, data=None, *, strict: bool = True) -> StyleRecommendation:
    """Choose a palette, normalization and redundant channel from scientific metadata."""

    if spec.kind == "categorical":
        return StyleRecommendation(
            categorical_colors(8), None, "shape+outline",
            "名义类别使用离散色，并以形状/轮廓提供非颜色冗余。",
        )

    if data is None:
        data = np.array([0.0, 1.0])
    lo, hi = _resolve_limits(data, spec)
    cmap_name = spec.cmap

    if spec.kind == "signed":
        center = 0.0 if spec.center is None else float(spec.center)
        if not lo < center < hi:
            span = max(abs(lo - center), abs(hi - center), 1e-12)
            lo, hi = center - span, center + span
        cmap = mcolors.LinearSegmentedColormap.from_list("tectonverse_vik", COLD_WARM)
        norm = mcolors.TwoSlopeNorm(vmin=lo, vcenter=center, vmax=hi)
        return StyleRecommendation(cmap, norm, "zero-contour+sign", "正负量使用中心值明确的分歧色。")

    if cmap_name is None:
        cmap_name = {
            "time": "cividis",
            "depth": "cividis",
            "uncertainty": "Greys",
            "vector": "Greys",
        }.get(spec.kind, "viridis")
        lowered = f"{spec.name} {spec.domain or ''}".lower()
        if any(word in lowered for word in ("temperature", "温度", "heat", "thermal")):
            cmap_name = "inferno"
        elif any(word in lowered for word in ("concentration", "thickness", "melt", "浓度", "厚度", "熔体")):
            cmap_name = "magma"

    validate_cmap(cmap_name, strict=strict)
    norm = mcolors.Normalize(vmin=lo, vmax=hi)
    redundant = "contours+numeric ticks" if spec.kind != "uncertainty" else "errorbar+hatch"
    return StyleRecommendation(cmap_name, norm, redundant, "非负或有序量使用感知均匀顺序色。")
