"""Publication export with QA and provenance."""

from __future__ import annotations

import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
import numpy as np

from .qa import audit_figure
from .specs import FigureRecipe


def export_publication(
    fig,
    output,
    *,
    formats=("pdf", "svg", "png"),
    dpi=300,
    recipe: FigureRecipe | None = None,
    strict=True,
    transparent=False,
):
    """Export vector/raster files and a reproducibility sidecar."""

    base = Path(output)
    base.parent.mkdir(parents=True, exist_ok=True)
    report = audit_figure(fig, recipe=recipe, target_dpi=dpi)
    if strict and not report.passed:
        messages = "; ".join(item.message for item in report.issues if item.severity == "block")
        raise ValueError(f"导出被 CNS 阻断规则停止: {messages}")
    written = []
    for fmt in formats:
        fmt = fmt.lower().lstrip(".")
        target = base.with_suffix(f".{fmt}")
        save_kwargs = {"bbox_inches": "tight", "transparent": transparent}
        if fmt in {"png", "jpg", "jpeg", "tif", "tiff"}:
            save_kwargs["dpi"] = dpi
        fig.savefig(target, **save_kwargs)
        written.append(target)
    provenance = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "recipe": recipe.as_dict() if recipe else None,
        "audit": report.as_dict(),
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "matplotlib": matplotlib.__version__,
        },
        "outputs": [str(item) for item in written],
    }
    sidecar = base.with_suffix(".provenance.json")
    sidecar.write_text(json.dumps(provenance, ensure_ascii=False, indent=2), encoding="utf-8")
    return written, report

