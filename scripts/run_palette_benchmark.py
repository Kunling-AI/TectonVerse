"""Create reproducible map scenarios and compare old/new palette pools."""

from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "outputs" / "palette_benchmark"
OUTPUT.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("GMT_USERDIR", str(OUTPUT / ".gmt"))
os.environ.setdefault("MPLCONFIGDIR", str(OUTPUT / ".matplotlib"))
Path(os.environ["GMT_USERDIR"]).mkdir(parents=True, exist_ok=True)
Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

import numpy as np  # noqa: E402
import xarray as xr  # noqa: E402
from tectonverse.visual.candidate_generator import generate_palette_candidates  # noqa: E402
from tectonverse.visual.palette.palette_registry import PaletteRegistry  # noqa: E402
from tectonverse.visual.palette.palette_selector import PaletteSelector  # noqa: E402
from tectonverse.visual.rendering import SCIENTIFIC_PAPER_STYLE_V03  # noqa: E402
from tectonverse.workflows.palette_decision_trace import build_palette_decision_trace  # noqa: E402


def build_scenarios() -> list[dict]:
    with xr.open_dataset(ROOT / "sample_data" / "sample.nc") as source:
        temperature = source["temperature"].sel(depth=100, method="nearest").load()
        velocity = source["velocity"].sel(depth=100, method="nearest").load()
    latitude = temperature.latitude.values
    longitude = temperature.longitude.values
    lon_grid, lat_grid = np.meshgrid(longitude, latitude)

    anomaly = (temperature - float(temperature.mean())).rename("temperature_anomaly")
    anomaly.attrs = {"units": "K", "long_name": "Temperature departure from the map mean"}
    topography_values = (
        1800 * np.exp(-((lon_grid - 116) / 5) ** 2 - ((lat_grid - 38) / 5) ** 2)
        + 1100 * np.exp(-((lon_grid - 124) / 3.5) ** 2 - ((lat_grid - 44) / 4) ** 2)
        - 1400 * np.exp(-((lon_grid - 106) / 5) ** 2 - ((lat_grid - 28) / 4) ** 2)
        - 150
    )
    topography = xr.DataArray(topography_values, coords={"latitude": latitude, "longitude": longitude},
                              dims=("latitude", "longitude"), name="topography",
                              attrs={"units": "m", "long_name": "Demonstration topography relative to sea level"})
    scenarios = [
        {"id": "absolute_temperature", "name": "绝对温度 · 100 km", "variable": "temperature",
         "depth_km": 100, "focus": "high_temperature_anomaly", "field": temperature},
        {"id": "velocity", "name": "地震波速度 · 100 km", "variable": "velocity",
         "depth_km": 100, "focus": "high_values", "field": velocity},
        {"id": "signed_anomaly", "name": "正负温度异常 · 100 km", "variable": "temperature_anomaly",
         "depth_km": 100, "focus": "both_anomalies", "field": anomaly},
        {"id": "topography", "name": "合成地形型高程 · 地表", "variable": "topography",
         "depth_km": 0, "focus": "none", "field": topography},
    ]
    for scenario in scenarios:
        path = ROOT / "sample_data" / f"benchmark_{scenario['id']}.nc"
        scenario["field"].expand_dims(depth=[scenario["depth_km"]]).to_dataset().to_netcdf(path)
        scenario["data_path"] = str(path)
    return scenarios


def run() -> dict:
    base_registry = PaletteRegistry(palettes_path=ROOT / "src/tectonverse/visual/palette/data/palettes.json")
    report = {"schema_version": "1", "comparison": "Original 35-palette registry versus cpt-city extension",
              "scenarios": []}
    for scenario in build_scenarios():
        entry = {key: scenario[key] for key in ("id", "name", "variable", "depth_km", "focus", "data_path")}
        field = scenario["field"]
        for label, registry in (("baseline", base_registry), ("extended", PaletteRegistry())):
            manifest = generate_palette_candidates(
                field, variable_name=scenario["variable"], unit=field.attrs.get("units"),
                focus=scenario["focus"], output_dir=OUTPUT / scenario["id"] / label,
                registry=registry, selector=PaletteSelector(registry), top_k=3,
                rendering_config=SCIENTIFIC_PAPER_STYLE_V03,
                figure_title=f"{scenario['variable'].replace('_', ' ').title()} at {scenario['depth_km']:g} km",
                colorbar_label=f"{scenario['variable']} ({field.attrs.get('units')})",
            )
            entry[label] = {
                "candidate_ids": [item["palette_id"] for item in manifest["candidates"]],
                "figure_paths": [item["figure_path"] for item in manifest["candidates"]],
                "palette_types": [registry.get(item["palette_id"])["palette_type"] for item in manifest["candidates"]],
                "shared_range": manifest["shared_range"],
                "rendering_quality": manifest["rendering_quality"],
                "decision_trace": build_palette_decision_trace(manifest, registry),
            }
        old, new = entry["baseline"], entry["extended"]
        entry["fair_comparison"] = {
            "same_mapping": old["shared_range"] == new["shared_range"],
            "same_rendering": old["rendering_quality"] == new["rendering_quality"],
        }
        if not all(entry["fair_comparison"].values()):
            raise AssertionError(f"Benchmark comparison is not controlled for {scenario['id']}")
        report["scenarios"].append(entry)
        print(scenario["id"], entry["baseline"]["candidate_ids"], "→", entry["extended"]["candidate_ids"], flush=True)
    (OUTPUT / "benchmark_summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    run()
