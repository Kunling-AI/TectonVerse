"""Projection recommendation independent of optional Cartopy."""

from __future__ import annotations


def choose_projection(lon_min: float, lon_max: float, lat_min: float, lat_max: float) -> str:
    """Recommend a projection name from geographic extent."""

    lon_span = abs(lon_max - lon_min)
    lat_span = abs(lat_max - lat_min)
    center_lat = 0.5 * (lat_min + lat_max)
    if lon_span >= 300 or (lon_span >= 180 and lat_span >= 100):
        return "robinson"
    if abs(center_lat) >= 60:
        return "polar_stereographic"
    if lon_span >= 90:
        return "mollweide"
    if lon_span <= 20 and lat_span <= 20:
        return "utm"
    return "lambert_conformal"

