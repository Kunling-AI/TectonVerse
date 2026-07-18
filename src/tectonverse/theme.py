"""CNS-oriented Matplotlib theme helpers."""

from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator

import matplotlib as mpl

CNS_RC = {
    "figure.dpi": 120,
    "savefig.dpi": 300,
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "axes.linewidth": 0.65,
    "axes.edgecolor": "#333333",
    "axes.facecolor": "#FFFFFF",
    "axes.grid": False,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 3.0,
    "ytick.major.size": 3.0,
    "legend.fontsize": 7.5,
    "legend.frameon": False,
    "lines.linewidth": 1.15,
    "lines.markersize": 4.5,
    "patch.linewidth": 0.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
}


@contextmanager
def cns_style(overrides: dict | None = None) -> Iterator[None]:
    """Temporarily apply the publication theme."""

    config = dict(CNS_RC)
    if overrides:
        config.update(overrides)
    with mpl.rc_context(config):
        yield


def apply_theme(overrides: dict | None = None) -> None:
    """Apply the publication theme globally."""

    mpl.rcParams.update(CNS_RC)
    if overrides:
        mpl.rcParams.update(overrides)
