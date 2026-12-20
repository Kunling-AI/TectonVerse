from __future__ import annotations

import json
from pathlib import Path

from tectonverse.visual.candidate_generator import (
    _assert_fair_range,
)
from tectonverse.visual.nonuniform_cpt import (
    build_nonuniform_cpt,
)
from tectonverse.visual.palette_compatibility import (
    resolve_cpt_palette,
)
from tectonverse.visual.palette import (
    PaletteDiversityReranker,
    PaletteQualityEvaluator,
    PaletteRegistry,
    PaletteSelector,
)


def test_custom_hex_palette_builds_cpt(
    tmp_path,
):
    output = tmp_path / "custom.cpt"
    result = build_nonuniform_cpt(
        breakpoints=[0.0, 5.0, 10.0],
        color_positions=[0.0, 0.5, 1.0],
        output_path=output,
        palette=[
            "#000000",
            "#FF0000",
            "#FFFFFF",
        ],
    )

    assert result == str(output)
    text = output.read_text(
        encoding="utf-8"
    )
    assert "# COLOR_MODEL = RGB" in text
    assert "0.000000 0 0 0" in text
    assert "F 255 255 255" in text


def test_palette_compatibility_falls_back_to_hex():
    resolved = resolve_cpt_palette(
        {
            "palette_id": "custom_test",
            "palette_name": "Custom test",
            "colors": [
                "#000000",
                "#FFFFFF",
            ],
        }
    )

    assert resolved.kind == "custom_hex"
    assert resolved.value == [
        "#000000",
        "#FFFFFF",
    ]


def test_palette_compatibility_accepts_matplotlib_name():
    resolved = resolve_cpt_palette(
        {
            "palette_id": "inferno",
            "palette_name": "inferno",
            "backend_names": {
                "matplotlib": "inferno",
            },
            "colors": [
                "#000004",
                "#FCFFA4",
            ],
        }
    )

    assert resolved.kind == "matplotlib_name"
    assert resolved.value == "inferno"


def test_fair_range_accepts_identical_candidates():
    shared = {
        "range_strategy": "shared",
        "display_min": 0.0,
        "display_max": 10.0,
        "breakpoints": [0.0, 5.0, 10.0],
        "color_positions": [0.0, 0.5, 1.0],
    }
    candidates = [
        {
            "candidate_id": "Candidate A",
            **json.loads(
                json.dumps(shared)
            ),
        },
        {
            "candidate_id": "Candidate B",
            **json.loads(
                json.dumps(shared)
            ),
        },
    ]

    _assert_fair_range(candidates)


def test_generated_manifest_uses_one_shared_range():
    manifest_path = (
        Path(__file__).resolve().parents[1]
        / "outputs"
        / "palette_candidates_v02"
        / "candidate_manifest.json"
    )

    if not manifest_path.exists():
        return

    manifest = json.loads(
        manifest_path.read_text(
            encoding="utf-8"
        )
    )
    shared = manifest["shared_range"]

    for candidate in manifest["candidates"]:
        assert candidate["range_strategy"] == shared["range_strategy"]
        assert candidate["display_min"] == shared["display_min"]
        assert candidate["display_max"] == shared["display_max"]
        assert candidate["breakpoints"] == shared["breakpoints"]
        assert candidate["color_positions"] == shared["color_positions"]


def test_quality_evaluator_rejects_nonmonotonic_sequential_palette():
    result = PaletteQualityEvaluator().evaluate(
        {
            "palette_id": "zigzag",
            "palette_type": "sequential",
            "colors": [
                "#111111",
                "#EEEEEE",
                "#222222",
                "#FFFFFF",
            ],
        },
        focus="high_temperature_anomaly",
    )

    assert result.blocking_issues
    assert any("non-monotonic" in issue for issue in result.blocking_issues)


def test_temperature_shortlist_is_quality_controlled_and_diverse():
    registry = PaletteRegistry()
    selector = PaletteSelector(registry)
    profile = {
        "variable_name": "temperature",
        "variable_type": "continuous",
        "data_kind": "continuous",
        "continuous": True,
        "categorical": False,
        "crosses_zero": False,
        "min": 1169.0,
        "max": 1834.0,
    }
    anomaly_summary = {
        "has_high_anomaly": True,
        "has_low_anomaly": True,
        "high_spatially_coherent": True,
        "low_spatially_coherent": True,
    }
    pool = selector.select(
        profile,
        "high_temperature_anomaly",
        anomaly_summary,
        top_k=12,
    )
    records = {
        candidate["palette_id"]: registry.get(candidate["palette_id"])
        for candidate in pool
    }
    selected, report = PaletteDiversityReranker().rerank(
        pool,
        palette_records=records,
        focus="high_temperature_anomaly",
        top_k=3,
    )

    selected_ids = [candidate["palette_id"] for candidate in selected]
    assert len(selected_ids) == 3
    assert not {"inferno", "magma"}.issubset(selected_ids)
    assert all(candidate["quality_score"] >= 55.0 for candidate in selected)
    assert all(
        candidate["max_similarity_to_selected"] <= report["similarity_threshold"]
        for candidate in selected[1:]
    )

