from __future__ import annotations

import numpy as np
import xarray as xr

from tectonverse.workflows.map_coverage import select_map_coverage


def _grid(values):
    return xr.DataArray(
        values,
        coords={
            "latitude": np.arange(values.shape[0], dtype=float),
            "longitude": np.arange(values.shape[1], dtype=float),
        },
        dims=("latitude", "longitude"),
        attrs={"units": "km/s"},
    )


def test_full_extent_reports_missing_edges_without_changing_data():
    values = np.arange(48, dtype=float).reshape(6, 8)
    values[0, 6:] = np.nan
    values[-1, :2] = np.nan
    source = _grid(values)
    original = source.copy(deep=True)

    selected, report = select_map_coverage(source, "full")

    xr.testing.assert_identical(selected, original)
    xr.testing.assert_identical(source, original)
    assert report["edge_missing"] is True
    assert report["source_missing_count"] == 4
    assert report["applied"] is False
    assert report["scientific_values_filled"] is False


def test_complete_coverage_crops_without_filling_values():
    values = np.arange(48, dtype=float).reshape(6, 8)
    values[0, 6:] = np.nan
    values[-1, :2] = np.nan
    source = _grid(values)
    original = source.copy(deep=True)

    selected, report = select_map_coverage(source, "complete_coverage")

    xr.testing.assert_identical(source, original)
    assert report["applied"] is True
    assert report["plot_region"] == [0.0, 7.0, 1.0, 4.0]
    assert report["applied_index_bounds"] == [1, 4, 0, 7]
    assert np.isfinite(selected.values).all()
    np.testing.assert_array_equal(selected.values, original.values[1:5, :])
    assert report["retained_valid_fraction"] < 1


def test_complete_coverage_leaves_fully_valid_grid_alone():
    source = _grid(np.arange(20, dtype=float).reshape(4, 5))
    selected, report = select_map_coverage(source, "complete_coverage")
    xr.testing.assert_identical(selected, source)
    assert report["applied"] is False
    assert report["source_missing_fraction"] == 0
