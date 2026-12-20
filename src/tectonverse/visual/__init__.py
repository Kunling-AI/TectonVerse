"""Scientific map rendering and colour tools with optional GMT loading."""

__all__ = ["plot_map"]


def __getattr__(name):
    if name == "plot_map":
        from .map import plot_map
        return plot_map
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
"""TectonVisual: maps, sections, 3D views, and publication-ready figures."""
