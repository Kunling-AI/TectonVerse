"""Multi-scenario data and feedback aggregation remain reproducible."""

import json
from pathlib import Path

import numpy as np
import xarray as xr

from tectonverse.visual.palette.palette_registry import PaletteRegistry
from tectonverse.visual.palette.palette_selector import PaletteSelector
from tectonverse.visual.range_optimizer import optimize_color_range
from tectonverse.workflows.palette_decision_trace import build_palette_decision_trace
from tectonverse.workflows.palette_evaluation import (
    collect_palette_feedback, record_benchmark_feedback, summarize_benchmark_feedback,
    summarize_palette_feedback,
)


ROOT = Path(__file__).resolve().parents[1]


def test_benchmark_scenarios_cover_temperature_velocity_signed_anomaly_and_topography():
    paths = [ROOT / "sample_data" / f"benchmark_{scenario}.nc" for scenario in
             ("absolute_temperature", "velocity", "signed_anomaly", "topography")]
    for path in paths:
        assert path.exists()
        with xr.open_dataset(path) as dataset:
            assert "depth" in dataset.coords
            assert set(("latitude", "longitude")).issubset(dataset.coords)
    with xr.open_dataset(paths[1]) as dataset:
        assert dataset["velocity"].attrs["units"] == "km/s"
        assert float(dataset["velocity"].min()) > 0
    with xr.open_dataset(paths[2]) as dataset:
        values = dataset["temperature_anomaly"].values
        assert np.nanmin(values) < 0 < np.nanmax(values)
    with xr.open_dataset(paths[3]) as dataset:
        values = dataset["topography"].values
        assert np.nanmin(values) < 0 < np.nanmax(values)


def test_velocity_decision_trace_is_grounded_in_manifest():
    path = ROOT / "tests/fixtures/velocity_candidate_manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    trace = build_palette_decision_trace(manifest)
    assert trace["variable"] == "velocity"
    assert trace["data_kind"] == "continuous"
    assert trace["expected_palette_type"] == "sequential"
    assert trace["catalogued_count"] > 0
    assert trace["selector_pool_size"] == manifest["palette_quality_control"]["candidate_pool_size"]
    assert [item["palette_id"] for item in trace["candidates"]] == [
        item["palette_id"] for item in manifest["candidates"]
    ]
    assert all("sequential" in item["reason_summary"] for item in trace["candidates"])


def test_signed_anomaly_candidates_are_diverging():
    registry = PaletteRegistry()
    profile = {"variable_name": "temperature_anomaly", "data_kind": "continuous",
               "min": -120, "max": 120, "crosses_zero": True}
    selected = PaletteSelector(registry).select(profile, "both_anomalies", top_k=8)
    assert selected
    assert all(registry.get(item["palette_id"])["palette_type"] == "diverging"
               for item in selected)


def test_skewed_signed_field_maps_scientific_zero_to_palette_midpoint():
    values = np.array([-8.0, -4.0, -2.0, -1.0, 0.0, 1.0, 3.0, 9.0, 15.0])
    mapping = optimize_color_range(values, variable_name="temperature_anomaly", focus="both_anomalies")
    assert mapping["critical_value"] == 0.0
    assert np.interp(0.0, mapping["breakpoints"], mapping["color_positions"]) == 0.5


def test_feedback_summary_groups_votes_without_leaking_between_runs(tmp_path):
    for run, entries in (("a", [{"variable": "temperature", "palette_id": "thermal", "rating": 5,
                                "reason": "clear"}]),
                         ("b", [{"variable": "temperature", "palette_id": "thermal", "rating": 3,
                                "reason": "moderate"}])):
        path = tmp_path / run / "palette_feedback.json"
        path.parent.mkdir()
        path.write_text(json.dumps(entries), encoding="utf-8")
    summary = summarize_palette_feedback(collect_palette_feedback(tmp_path))
    assert summary[0]["Selections"] == 2
    assert summary[0]["Average clarity"] == 4.0


def test_benchmark_feedback_records_scores_and_preference(tmp_path):
    benchmark = {"scenarios": [{"id": "temperature", "variable": "temperature",
                                "baseline": {"candidate_ids": ["old"]},
                                "extended": {"candidate_ids": ["new"]}}]}
    record_benchmark_feedback(benchmark, "temperature", 3, 5, "extended", "clearer hot spot", tmp_path)
    record_benchmark_feedback(benchmark, "temperature", 4, 4, "tie", "similar", tmp_path)
    summary = summarize_benchmark_feedback(tmp_path)
    assert summary == [{"Scenario": "temperature", "Reviews": 2, "Original mean": 3.5,
                        "Extended mean": 4.5, "Prefer original": 0, "Prefer extended": 1,
                        "Tie": 1}]


def test_benchmark_feedback_rejects_invalid_rating_and_unknown_scenario(tmp_path):
    benchmark = {"scenarios": [{"id": "temperature", "variable": "temperature",
                                "baseline": {"candidate_ids": ["old"]},
                                "extended": {"candidate_ids": ["new"]}}]}
    import pytest
    with pytest.raises(ValueError, match="ratings"):
        record_benchmark_feedback(benchmark, "temperature", 0, 4, "extended", "", tmp_path)
    with pytest.raises(ValueError, match="scenario"):
        record_benchmark_feedback(benchmark, "unknown", 3, 4, "extended", "", tmp_path)
