"""CPT study data participates in existing scientific selection and rendering."""

from pathlib import Path

from tectonverse.visual.nonuniform_cpt import build_nonuniform_cpt
from tectonverse.visual.palette.palette_registry import PaletteRegistry
from tectonverse.visual.palette.palette_selector import PaletteSelector
from tectonverse.visual.palette_compatibility import resolve_cpt_palette
from tectonverse.workflows.palette_feedback import record_palette_feedback


def test_cpt_records_keep_source_segments_and_full_samples():
    registry = PaletteRegistry()
    palette = registry.get("cptcity_fc_lajolla")
    assert len(registry) >= 102
    assert len(palette["colors"]) == 513
    assert len(palette["cpt_segments"]) > 2
    assert palette["source"]["archive_member"].endswith("fc/lajolla.cpt")
    assert resolve_cpt_palette(palette).kind == "cpt_city_samples"
    assert registry.get("cptcity_arendal_temperature")["status"] == "catalogued"


def test_temperature_selection_includes_cpt_and_compatible_comparison():
    profile = {"variable_name": "temperature", "data_kind": "continuous",
               "min": 1300, "max": 1600, "crosses_zero": False}
    selected = PaletteSelector().select(profile, "high_temperature_anomaly", top_k=18)
    identifiers = {item["palette_id"] for item in selected}
    assert "cptcity_fc_lajolla" in identifiers
    assert "cptcity_fc_imola" in identifiers
    assert "cptcity_arendal_temperature" not in identifiers


def test_dense_cpt_preserves_shared_breakpoints_and_full_color_path(tmp_path: Path):
    palette = PaletteRegistry().get("cptcity_fc_lajolla")
    output = tmp_path / "dense.cpt"
    build_nonuniform_cpt([1000, 1400, 1800], [0, 0.4, 1], output,
                         palette["colors"], preserve_palette_detail=True)
    lines = [line for line in output.read_text().splitlines()
             if line and not line.startswith("#") and line[0] not in "BFN"]
    assert len(lines) >= 512
    assert any(line.startswith("1400.000000 ") for line in lines)
    assert lines[0].startswith("1000.000000 ")


def test_discrete_cpt_keeps_original_steps_after_scientific_mapping(tmp_path: Path):
    palette = PaletteRegistry().get("cptcity_arendal_temperature")
    output = tmp_path / "discrete.cpt"
    build_nonuniform_cpt([1300, 1400, 1550], [0, .4, 1], output,
                         palette["colors"], source_segments=palette["cpt_segments"])
    lines = [line for line in output.read_text().splitlines() if line and not line.startswith("#")]
    assert len(lines) == len(palette["cpt_segments"]) == 18
    first = lines[0].split()
    assert first[1:4] == first[5:8]  # A discrete bin stays a solid color.
    assert float(first[0]) == 1300


def test_feedback_records_choice_and_reason(tmp_path: Path):
    figure = tmp_path / "candidate_A.png"
    result = {
        "selection": {"variable": "temperature", "actual_depth_km": 100, "focus": "high"},
        "candidate_manifest": {"candidates": [
            {"candidate_id": "Candidate A", "palette_id": "cptcity_cmocean_thermal", "figure_path": str(figure)},
            {"candidate_id": "Candidate B", "palette_id": "cptcity_fc_imola", "figure_path": str(tmp_path / "candidate_B.png")},
        ]},
    }
    entry = record_palette_feedback(result, "Candidate B", 4, "高值区域更易辨认")
    assert entry["palette_id"] == "cptcity_fc_imola"
    assert entry["alternatives"] == ["cptcity_cmocean_thermal", "cptcity_fc_imola"]
    assert (tmp_path / "palette_feedback.json").exists()
