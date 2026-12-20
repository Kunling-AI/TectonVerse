"""Reproduce the five bundled real cases without an LLM/API call.

Run from the repository checkout after installing the application dependencies.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", default="all", choices=[
        "all", "noaa_sst", "noaa_anomaly", "noaa_japan", "earthscope_vsv", "earthscope_dvs",
    ])
    parser.add_argument("--output-dir", type=Path, default=Path("outputs/real_examples"))
    args = parser.parse_args()
    output = args.output_dir.resolve()
    for key, folder in (("GMT_USERDIR", ".gmt"), ("MPLCONFIGDIR", ".matplotlib")):
        location = output / folder
        location.mkdir(parents=True, exist_ok=True)
        os.environ.setdefault(key, str(location))

    import numpy as np
    import xarray as xr
    from tectonverse.visual.candidate_generator import generate_palette_candidates
    from tectonverse.visual.rendering import SCIENTIFIC_PAPER_STYLE_V03
    from tectonverse.workflows.demo_catalog import REAL_DEMOS

    records = []
    for case in REAL_DEMOS:
        if args.case not in ("all", case.id):
            continue
        with xr.open_dataset(case.path) as dataset:
            grid = dataset[case.variable]
            selected = {}
            for name in ("depth", "depth_km", "z"):
                if name in grid.dims:
                    grid = grid.sel({name: case.depth_km}, method="nearest")
                    selected["depth_km"] = float(grid[name])
                    break
            if "time" in grid.dims:
                if grid.sizes["time"] != 1:
                    raise ValueError("Choose an explicit time slice for a multi-time input")
                grid = grid.isel(time=0)
                selected["time"] = str(grid.time.values)
            grid = grid.squeeze(drop=True).load()
        original = grid.copy(deep=True)
        unit = grid.attrs.get("units", grid.attrs.get("unit", ""))
        result = generate_palette_candidates(
            data=grid, variable_name=case.variable, variable_type="continuous",
            unit=unit, focus=case.focus, output_dir=output / case.id, top_k=3,
            rendering_config=SCIENTIFIC_PAPER_STYLE_V03,
            figure_title=case.label.replace("·", "|"),
            colorbar_label=f"{case.variable} ({unit})",
        )
        xr.testing.assert_identical(grid, original)
        candidates = result["candidates"]
        shared = result["shared_range"]
        for candidate in candidates:
            for field in ("display_min", "display_max", "breakpoints", "color_positions"):
                if candidate[field] != shared[field]:
                    raise AssertionError(f"Candidate mapping differs: {field}")
            if candidate["rendering_signature"] != candidates[0]["rendering_signature"]:
                raise AssertionError("Candidate rendering differs")
        if len(candidates) != 3 or not all(Path(c["figure_path"]).is_file() for c in candidates):
            raise AssertionError("Expected three rendered candidates")
        records.append({
            "case": case.id, "source": case.source_url, "file": case.filename,
            "data_sha256": hashlib.sha256(case.path.read_bytes()).hexdigest(),
            "variable": case.variable, "focus": case.focus, "selection": selected,
            "unit": unit, "analysis_shape": list(grid.shape),
            "finite_count": int(np.isfinite(grid.values).sum()),
            "input_unchanged": True, "shared_mapping_verified": True,
            "shared_rendering_verified": True,
            "palette_ids": [c["palette_id"] for c in candidates],
            "manifest": str(Path(result["manifest_path"]).relative_to(output)),
        })
        print(f"{case.id}: " + ", ".join(records[-1]["palette_ids"]), flush=True)

    versions = {name: importlib.metadata.version(name) for name in
                ("tectonverse", "numpy", "xarray", "pygmt", "cmcrameri")}
    payload = {"python": platform.python_version(), "versions": versions, "cases": records}
    (output / "reproduction_summary.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Saved {len(records)} case records to {output}", flush=True)


if __name__ == "__main__":
    main()
