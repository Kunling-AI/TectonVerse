"""Scientific request routing, range safety and transparent scoring."""

from copy import deepcopy

import numpy as np
import pytest
import xarray as xr

from tectonverse.visual.rendering import SCIENTIFIC_PAPER_STYLE_V03
from tectonverse.workflows.figure_revision_service import parse_revision_request
from tectonverse.workflows.recommendation_transparency import build_recommendation
from tectonverse.workflows.scientific_refinement import (
    DEPENDENCIES, classify_refinement, parse_scientific_refinement,
)
from tectonverse.workflows.scientific_refinement_service import (
    _coherent_clip_warning, _range_override, rollback_scientific_refinement,
)


@pytest.mark.parametrize("user_text,expected", [
    ("标题小一点", "rendering_refinement"),
    ("高温异常再明显一点", "scientific_refinement"),
    ("换一个更暖的配色，范围不要变", "scientific_refinement"),
    ("换成更冷的颜色，同时突出低值", "mixed_refinement"),
    ("海岸线细一点，突出低温异常", "mixed_refinement"),
    ("海岸线细一点，标题改成 Temperature Anomaly at 100 km", "rendering_refinement"),
    ("随便改改", "unsupported"),
])
def test_classification(user_text, expected):
    assert classify_refinement(user_text) == expected


def test_demo_rounds_dependency_matrix():
    requests = [
        ("高温异常再明显一点，但低温异常也要保留。", "focus_refinement"),
        ("换一个更暖一点的配色，范围不要变。", "palette_refinement"),
        ("现在我更想看低温异常。", "focus_refinement"),
        ("改看150 km深度", "data_selection_refinement"),
        ("色阶范围缩小一些", "range_refinement"),
    ]
    for text, kind in requests:
        assert parse_scientific_refinement(text, "temperature")[0] == kind
        assert DEPENDENCIES[kind]
    assert DEPENDENCIES["rendering_refinement"] == ("renderer",)
    assert "anomaly_analyzer" not in DEPENDENCIES["focus_refinement"]
    assert "range_optimizer" not in DEPENDENCIES["palette_refinement"]
    assert "anomaly_analyzer" in DEPENDENCIES["data_selection_refinement"]
    kind, spec = parse_scientific_refinement("换 velocity，时间改成2020-01-01", "temperature",
                                             ("temperature", "velocity"))
    assert kind == "data_selection_refinement"
    assert spec.variable == "velocity" and spec.time == "2020-01-01"


def test_invalid_zero_center_and_rendering_title():
    with pytest.raises(ValueError, match="not a meaningful"):
        parse_scientific_refinement("把0作为色阶中心", "temperature")
    kind, spec = parse_scientific_refinement("把0作为色阶中心", "topography")
    assert kind == "range_refinement" and spec.critical_value == 0
    patch, _, title = parse_revision_request(
        "海岸线细一点，标题改成 Temperature Anomaly at 100 km",
        SCIENTIFIC_PAPER_STYLE_V03, "Old title")
    assert patch["coastline_pen"] and title == "Temperature Anomaly at 100 km"


def test_range_override_and_coherent_clipping():
    shared = {"range_strategy": "scientific", "display_min": 10, "display_max": 90,
              "breakpoints": [10, 50, 90], "color_positions": [0, .5, 1],
              "quantiles": {}, "critical_value": None, "all_anomaly_influence": {}}
    override = _range_override(shared)
    assert override["breakpoints"] == shared["breakpoints"]
    anomaly = {"high_regions": [{"region_id": "H1", "n_cells": 8,
                                  "value_min": 80, "value_max": 100}], "low_regions": []}
    assert _coherent_clip_warning({"display_min": 10, "display_max": 90}, anomaly) == ["H1"]
    assert not _coherent_clip_warning({"display_min": 10, "display_max": 100}, anomaly)


def test_recommendation_uses_existing_scores_and_is_reproducible():
    shared = {"range_strategy": "balanced", "display_min": 1, "display_max": 4,
              "data_min": 1, "data_max": 4, "robust_min": 1.2, "robust_max": 3.8,
              "focus_interval": [3, 4], "breakpoints": [1, 2, 4],
              "color_positions": [0, .3, 1], "all_anomaly_influence": {}}
    candidates = [{"candidate_id": f"Candidate {letter}", "palette_id": name,
                   "palette_name": name, "palette_score": score,
                   "palette_quality_score": 90, "palette_combined_score": score + 2,
                   "palette_diversity_adjusted_score": score + 1,
                   "palette_selection_reason": "matched data", "palette_quality_metrics": {}}
                  for letter, name, score in zip("ABC", ("cns", "viridis", "batlow"), (100, 90, 80))]
    manifest = {"shared_range": shared, "candidates": candidates, "anomaly_result": {}}
    field = xr.DataArray(np.array([[1, 2], [3, 4]]))
    before = deepcopy(manifest)
    first = build_recommendation(manifest, field, "temperature", "high")
    assert first == build_recommendation(manifest, field, "temperature", "high")
    assert manifest == before
    assert first["recommended_candidate"] == "Candidate A"
    assert first["final_score"] == 101
    assert first["color_allocation"][1]["color_fraction"] == .7


def test_scientific_undo_restores_entire_visual_state_and_messages():
    state = {"candidate_manifest": {"candidates": [1]}, "shared_range": {"display_min": 1},
             "selected_candidate_id": "Candidate B", "selected_palette_id": "batlow",
             "current_figure_path": "/tmp/b.png", "rendering_config": {"dpi": 300},
             "revision_history": [{"version": 1}], "analysis_context": {"output_dir": "/tmp/old"},
             "messages": [{"role": "user", "content": "hello"}]}
    previous = {key: deepcopy(state[key]) for key in
                ("candidate_manifest", "shared_range", "selected_candidate_id", "selected_palette_id",
                 "current_figure_path", "rendering_config", "revision_history")}
    previous.update(result={"marker": "before"}, context_output_dir="/tmp/old")
    state["scientific_revision_history"] = [{"previous_state": previous}]
    state.update(selected_candidate_id="Candidate A", selected_palette_id="cns", current_figure_path="/tmp/new.png")
    assert rollback_scientific_refinement(state) == {"marker": "before"}
    for key in ("candidate_manifest", "shared_range", "selected_candidate_id", "selected_palette_id",
                "current_figure_path", "rendering_config", "revision_history"):
        assert state[key] == previous[key]
    assert state["messages"] == [{"role": "user", "content": "hello"}]
