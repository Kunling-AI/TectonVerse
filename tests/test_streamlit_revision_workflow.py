"""Session and rendering revision guards; no GMT session is needed."""

from copy import deepcopy

import pytest

from tectonverse.visual.rendering import SCIENTIFIC_PAPER_STYLE_V03
from tectonverse.workflows.conversation_state import (
    initialize_session_state, select_candidate, rollback_revision,
)
from tectonverse.workflows.figure_revision_schema import validate_rendering_patch
from tectonverse.workflows.figure_revision_service import parse_revision_request
from tectonverse.workflows.streamlit_candidate_controller import (
    manual_color_mapping, summarize_color_range,
)
import numpy as np
import xarray as xr


def _state():
    state = {}
    initialize_session_state(state)
    state["analysis_context"] = {"base_rendering_config": SCIENTIFIC_PAPER_STYLE_V03.to_dict()}
    state["candidate_manifest"] = {"candidates": [
        {"candidate_id": f"Candidate {letter}", "palette_id": palette,
         "figure_path": f"/tmp/{letter}.png"}
        for letter, palette in zip("ABC", ("cns_c03_anchors", "viridis", "batlow"))
    ]}
    return state


def test_session_initialization_is_idempotent_and_messages_persist():
    state = _state()
    state["messages"].append({"role": "user", "content": "字体更小"})
    initialize_session_state(state)
    assert state["messages"] == [{"role": "user", "content": "字体更小"}]


@pytest.mark.parametrize("letter,palette", list(zip("ABC", ("cns_c03_anchors", "viridis", "batlow"))))
def test_candidate_selection(letter, palette):
    state = _state()
    select_candidate(state, f"Candidate {letter}")
    assert state["selected_palette_id"] == palette
    assert state["current_figure_path"] == f"/tmp/{letter}.png"


def test_rendering_only_patch_and_rollback_preserve_science():
    state = _state()
    select_candidate(state, "Candidate B")
    state["anomaly_result"] = {"high_point_count": 16}
    state["shared_range"] = {"breakpoints": [1, 2], "color_positions": [0, 1]}
    original = deepcopy((state["anomaly_result"], state["shared_range"]))
    patch, config, title = parse_revision_request(
        "海岸线更淡，字体更小，输出分辨率更高", SCIENTIFIC_PAPER_STYLE_V03, "Temperature"
    )
    assert set(patch) == {"coastline_pen", "title_font", "label_font", "annotation_font", "dpi"}
    state["revision_history"].append({"version": 1, "patch": patch,
                                      "config": config.to_dict(), "title": title,
                                      "figure_path": "/tmp/revision.png"})
    state["current_figure_path"] = "/tmp/revision.png"
    rollback_revision(state)
    assert state["current_figure_path"] == "/tmp/B.png"
    assert (state["anomaly_result"], state["shared_range"]) == original


@pytest.mark.parametrize("revision_text", ["改成200 km深度", "调整异常阈值", "换成viridis配色"])
def test_scientific_change_requires_new_analysis(revision_text):
    with pytest.raises(ValueError, match="new analysis"):
        parse_revision_request(revision_text, SCIENTIFIC_PAPER_STYLE_V03, "Temperature")


def test_schema_rejects_untrusted_or_unsafe_parameters():
    for patch in ({"display_min": 0}, {"dpi": 999}, {"coastline_pen": "0.2p,red; rm"}):
        with pytest.raises(ValueError):
            validate_rendering_patch(patch, SCIENTIFIC_PAPER_STYLE_V03)


def test_common_revision_phrasings_and_scientific_color_request():
    config = SCIENTIFIC_PAPER_STYLE_V03
    patch, _, _ = parse_revision_request("国界更粗", config, "Temperature")
    assert patch == {"border_pen": "1/0.35p,gray60"}
    patch, _, _ = parse_revision_request("海岸线淡一点，国界粗一点", config, "Temperature")
    assert patch == {"coastline_pen": "0.20p,gray60", "border_pen": "1/0.35p,gray60"}
    with pytest.raises(ValueError, match="new analysis"):
        parse_revision_request("颜色更淡", config, "Temperature")


def test_structured_model_fallback_is_validated():
    class FakeResponses:
        def create(self, **kwargs):
            assert kwargs["text"]["format"]["strict"] is True
            return type("Response", (), {"output_text": '{"intent":"rendering","actions":["border_thicker"],"title":""}'})()

    fake_client = type("Client", (), {"responses": FakeResponses()})()
    patch, _, _ = parse_revision_request(
        "让国境线更加醒目", SCIENTIFIC_PAPER_STYLE_V03, "Temperature",
        client_factory=lambda: fake_client,
    )
    assert patch == {"border_pen": "1/0.35p,gray60"}


def test_manual_range_keeps_interior_anchors_and_reaches_full_palette():
    field = xr.DataArray(np.linspace(0, 100, 25).reshape(5, 5))
    shared = {"breakpoints": [0, 25, 50, 75, 100],
              "color_positions": [0, 0.1, 0.4, 0.8, 1]}
    result = manual_color_mapping(shared, (20, 80), field)
    assert result["breakpoints"] == [20, 25, 50, 75, 80]
    assert result["color_positions"][0] == 0
    assert result["color_positions"][-1] == 1
    assert all(np.diff(result["color_positions"]) > 0)
    with pytest.raises(ValueError):
        manual_color_mapping(shared, (80, 20), field)


def test_before_after_counts_use_unchanged_finite_data():
    field = xr.DataArray(np.array([[0.0, 1.0, 2.0], [3.0, 4.0, np.nan]]))
    before = summarize_color_range(field, (0, 4))
    after = summarize_color_range(field, (1, 3))
    assert before == {"valid_count": 5, "below_min": 0, "above_max": 0, "endpoint_ratio": 0.0}
    assert after == {"valid_count": 5, "below_min": 1, "above_max": 1, "endpoint_ratio": 0.4}
    assert np.isnan(field.values[-1, -1])
