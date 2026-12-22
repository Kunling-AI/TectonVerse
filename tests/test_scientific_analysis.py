from pathlib import Path
import json

import tectonverse as tecton

from tectonverse.ai.analysis_narrator import (
    _geological_hypotheses,
    _normalize_geological_hypotheses,
    narrate_analysis,
)
from tectonverse.analysis import detect_statistical_extremes, inspect_data_quality


OUTLIER_FIXTURE = Path("sample_data/sample_with_outliers.nc")


def _outlier_field():
    data = tecton.read(str(OUTLIER_FIXTURE))
    field = data.data["temperature"].sel(depth=100).transpose("latitude", "longitude")
    field.load()
    data.data.close()
    return field


def test_quality_detects_synthetic_nan_values():
    quality = inspect_data_quality(_outlier_field())
    assert quality["nan_count"] == 2
    assert quality["valid_value_count"] == quality["total_value_count"] - 2
    assert quality["status"] == "warning"


def test_robust_detector_flags_and_preserves_finite_extremes():
    field = _outlier_field()
    original_high = float(field.max(skipna=True))
    original_low = float(field.min(skipna=True))
    result = detect_statistical_extremes(field)

    assert result["method"] == "MAD-based modified z-score"
    assert result["extreme_high_count"] >= 16
    assert result["extreme_low_count"] >= 16
    assert result["finite_extremes_preserved"] is True
    assert float(field.max(skipna=True)) == original_high
    assert float(field.min(skipna=True)) == original_low
    assert int(result["high_mask"].sum()) == result["extreme_high_count"]
    assert int(result["low_mask"].sum()) == result["extreme_low_count"]


def test_narrator_failure_uses_deterministic_fallback():
    payload = {
        "selection": {
            "actual_depth_km": 100,
            "variable": "temperature",
        },
        "dataset_summary": {
            "variables": ["temperature", "velocity"],
            "metadata": {"title": "Synthetic test"},
        },
        "data_profile": {
            "unit": "K",
            "data_kind": "continuous",
            "min": 1,
            "max": 10,
            "mean": 5,
            "std": 2,
            "crosses_zero": False,
        },
        "data_quality": {
            "total_value_count": 10,
            "valid_value_count": 9,
            "nan_count": 1,
            "inf_count": 0,
        },
        "outlier_analysis": {
            "method": "MAD-based modified z-score",
            "threshold": 3.5,
            "extreme_high_count": 1,
            "extreme_low_count": 0,
        },
        "style_recommendation": {
            "palette_type": "sequential",
            "reason": "Continuous data do not cross zero.",
        },
        "candidates": [
            {
                "name": "batlow",
                "palette_analysis": {
                    "why_suitable": "Sequential semantics fit.",
                    "value_representation": "Low to high progression.",
                    "strengths": ["Readable"],
                    "limitations": ["Less warm emphasis"],
                    "best_use_case": "Publication figures.",
                },
            }
        ],
        "figure_recommendation": {
            "reason": "Highest deterministic score.",
        },
    }

    def broken_client():
        raise RuntimeError("simulated narrator outage")

    narrative = narrate_analysis(payload, client_factory=broken_client)
    assert narrative["source"] == "deterministic_template"
    assert narrative["fallback_reason"] == "RuntimeError"
    assert narrative["dataset_interpretation"]
    assert narrative["recommendation_reason"] == "Highest deterministic score."
    assert narrative["geological_hypotheses"]["high_value"]
    assert narrative["geological_hypotheses"]["low_value"]
    assert narrative["geological_hypotheses"]["tests"]
    assert not any("\u4e00" <= char <= "\u9fff" for char in json.dumps(narrative, ensure_ascii=False))
    assert "不能当作真实地质发现" not in narrative["dataset_interpretation"]
    assert "情景模拟场" not in narrative["dataset_interpretation"]
    assert "合成数据" not in narrative["dataset_interpretation"]


def test_surface_temperature_and_seismic_velocity_use_distinct_explanations():
    ocean = _geological_hypotheses("temperature_anomaly", 0)
    seismic = _geological_hypotheses("velocity_anomaly", 110)
    assert "ocean" in ocean["context"].lower()
    assert "seismic" in seismic["context"].lower()
    assert "mantle" not in ocean["context"].lower()


def test_hypothesis_string_is_kept_as_one_list_item():
    fallback = {
        "context": "100 km context",
        "high_value": ["fallback high"],
        "low_value": ["fallback low"],
        "tests": ["fallback test"],
    }
    normalized = _normalize_geological_hypotheses(
        {
            "context": "thermal context",
            "high_value": "高值区域可能对应局部热结构。",
            "low_value": "低值区域可能对应冷结构。",
            "tests": "需要相邻深度层验证。",
        },
        fallback,
    )

    assert normalized["high_value"] == ["高值区域可能对应局部热结构。"]
    assert normalized["low_value"] == ["低值区域可能对应冷结构。"]
    assert normalized["tests"] == ["需要相邻深度层验证。"]
