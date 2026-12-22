from __future__ import annotations

import json

import numpy as np
import xarray as xr

from tectonverse.visual.candidate_generator import _assert_fair_rendering
from tectonverse.visual.rendering import (
    RenderOptimizer,
    SCIENTIFIC_PAPER_STYLE_V03,
)
from tectonverse.visual.rendering.render_optimizer import _contour_plan, _prepare_display_grid


def _sample_grid():
    return xr.DataArray(
        np.asarray(
            [
                [0.0, 1.0, 2.0],
                [1.0, 2.0, 3.0],
                [2.0, 3.0, 4.0],
            ]
        ),
        coords={
            "latitude": [20.0, 21.0, 22.0],
            "longitude": [100.0, 101.0, 102.0],
        },
        dims=("latitude", "longitude"),
        name="temperature",
        attrs={"unit": "K", "source": "test"},
    )


def test_render_grid_is_separate_and_does_not_mutate_analysis_grid():
    analysis_grid = _sample_grid()
    original = analysis_grid.copy(deep=True)
    result = RenderOptimizer().prepare_render_grid(analysis_grid)

    xr.testing.assert_identical(analysis_grid, original)
    assert result.grid is not analysis_grid
    assert result.analysis_shape == (3, 3)
    assert result.render_shape == (9, 9)
    assert result.grid.attrs["tectonverse_grid_role"] == "render_grid"
    assert result.grid.attrs["tectonverse_rendering_only"] is True


def test_linear_render_grid_does_not_create_new_extrema():
    analysis_grid = _sample_grid()
    result = RenderOptimizer().prepare_render_grid(analysis_grid)

    assert float(result.grid.min()) >= float(analysis_grid.min())
    assert float(result.grid.max()) <= float(analysis_grid.max())


def test_ocean_land_mask_is_filled_only_for_display():
    ocean = _sample_grid()
    ocean.values[0, 0] = np.nan
    ocean.values[1, 0] = np.nan
    ocean.attrs["tectonverse_surface_type"] = "ocean"
    result = RenderOptimizer().prepare_render_grid(ocean)
    original_render = result.grid.copy(deep=True)

    display = _prepare_display_grid(result.grid)

    assert np.isfinite(display.values).all()
    assert np.isnan(ocean.values[0, 0])
    xr.testing.assert_identical(result.grid, original_render)
    np.testing.assert_allclose(
        display.values[np.isfinite(original_render.values)],
        original_render.values[np.isfinite(original_render.values)],
    )
    assert float(display.min()) >= float(ocean.min())
    assert float(display.max()) <= float(ocean.max())


def test_non_ocean_missing_data_is_not_filled():
    grid = _sample_grid()
    grid.values[0, 0] = np.nan
    assert _prepare_display_grid(grid) is grid


def test_render_cpt_marks_actual_breakpoints_without_changing_values(tmp_path):
    source = tmp_path / "source.cpt"
    source.write_text(
        "# COLOR_MODEL = RGB\n"
        "0 0 0 0 2 40 40 40\n"
        "2 40 40 40 7 180 180 180\n"
        "7 180 180 180 10 255 255 255\n"
        "B 0 0 0\nF 255 255 255\nN 128 128 128\n",
        encoding="utf-8",
    )
    output = tmp_path / "render.cpt"
    RenderOptimizer().prepare_colorbar_cpt(source, output)

    segments = [
        line.split()
        for line in output.read_text(encoding="utf-8").splitlines()
        if line and line[0].isdigit()
    ]
    assert [parts[:8] for parts in segments] == [
        ["0", "0", "0", "0", "2", "40", "40", "40"],
        ["2", "40", "40", "40", "7", "180", "180", "180"],
        ["7", "180", "180", "180", "10", "255", "255", "255"],
    ]
    assert [parts[-1] for parts in segments] == ["L", "L", "B"]


def test_detailed_cpt_colorbar_limits_annotation_count(tmp_path):
    source = tmp_path / "detailed.cpt"
    source.write_text("# COLOR_MODEL = RGB\n" + "\n".join(
        f"{index} 0 0 0 {index + 1} 255 255 255" for index in range(100)
    ) + "\n", encoding="utf-8")
    output = tmp_path / "colorbar.cpt"
    RenderOptimizer().prepare_colorbar_cpt(source, output, annotation_values=[0, 25, 50, 75, 100])
    rows = [line.split() for line in output.read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#")]
    assert [row[0] for row in rows if len(row) == 9] == ["0", "25", "50", "75", "99"]
    assert [row[8] for row in rows if len(row) == 9] == ["L", "L", "L", "L", "B"]


def test_rendering_configuration_is_json_serializable():
    optimizer = RenderOptimizer(SCIENTIFIC_PAPER_STYLE_V03)
    result = optimizer.prepare_render_grid(_sample_grid())
    payload = optimizer.configuration_payload(result)

    json.dumps(payload)
    assert payload["responsibility"] == "rendering only"
    assert payload["configuration"]["projection"] == "M13.6c"
    assert payload["configuration"]["colorbar_width"] == "9.6c"
    assert payload["colorbar_semantics"]["equal_size_segments"] is False


def test_contours_use_original_values_and_keep_zero_reference():
    values = np.linspace(-3.7, 5.2, 100).reshape(10, 10)
    values[0, 0] = np.nan
    grid = xr.DataArray(values, attrs={"units": "%"})
    original = grid.copy(deep=True)

    plan = _contour_plan(grid)

    xr.testing.assert_identical(grid, original)
    assert plan is not None
    assert plan["source"] == "original analysis grid"
    assert plan["zero_contour"] is True
    assert plan["units"] == "%"
    assert set(plan["annotated_levels"]).isdisjoint(plan["minor_levels"])
    assert 4 <= len(plan["annotated_levels"] + plan["minor_levels"]) <= 12
    assert all(plan["robust_window"][0] <= level <= plan["robust_window"][1]
               for level in plan["annotated_levels"] + plan["minor_levels"])


def test_contours_skip_constant_or_categorical_fields():
    assert _contour_plan(xr.DataArray(np.ones((10, 10)))) is None
    assert _contour_plan(xr.DataArray(np.tile(np.arange(3), (10, 4)))) is None


def test_contour_and_coastline_styles_are_shared_in_rendering_config():
    config = SCIENTIFIC_PAPER_STYLE_V03.to_dict()
    assert config["contours"] is True
    assert config["contour_target_count"] == 7
    assert "white" in config["coastline_halo_pen"]
    assert "white" in config["border_halo_pen"]

    grid = xr.DataArray(
        np.linspace(-2, 3, 100).reshape(10, 10),
        coords={"latitude": np.linspace(20, 22, 10),
                "longitude": np.linspace(100, 102, 10)},
        dims=("latitude", "longitude"),
        attrs={"units": "K"},
    )
    optimizer = RenderOptimizer(SCIENTIFIC_PAPER_STYLE_V03)
    payload = optimizer.configuration_payload(optimizer.prepare_render_grid(grid), grid)
    assert payload["contours"]["source"] == "original analysis grid"


def test_fair_rendering_accepts_identical_signatures():
    signature = {
        "shared_region": [100.0, 130.0, 20.0, 50.0],
        "configuration": SCIENTIFIC_PAPER_STYLE_V03.to_dict(),
    }
    _assert_fair_rendering(
        [
            {"rendering_signature": json.loads(json.dumps(signature))},
            {"rendering_signature": json.loads(json.dumps(signature))},
            {"rendering_signature": json.loads(json.dumps(signature))},
        ]
    )
