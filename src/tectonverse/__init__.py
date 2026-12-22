from tectonverse.data.reader import read
from tectonverse.data.core import TectonData

__all__ = [
    "read",
    "TectonData",
    "plot_map",
]


def __getattr__(name):
    if name == "plot_map":
        from .visual.map import plot_map
        return plot_map
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
