"""Generate three fair palette candidates for the smooth temperature demo."""

from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = (
    PROJECT_ROOT
    / "outputs"
    / "palette_candidates_v02"
)
OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

# Configure a project-local GMT user directory before xarray discovers the
# optional PyGMT backend.
GMT_USERDIR = OUTPUT_DIR / ".gmt"
GMT_USERDIR.mkdir(
    parents=True,
    exist_ok=True,
)
os.environ.setdefault(
    "GMT_USERDIR",
    str(GMT_USERDIR),
)
MPLCONFIGDIR = (
    OUTPUT_DIR
    / ".matplotlib"
)
MPLCONFIGDIR.mkdir(
    parents=True,
    exist_ok=True,
)
os.environ.setdefault(
    "MPLCONFIGDIR",
    str(MPLCONFIGDIR),
)

import xarray as xr  # noqa: E402

from tectonverse.visual.candidate_generator import (  # noqa: E402
    generate_palette_candidates,
)


DATA_PATH = Path(__file__).resolve().parents[1] / "sample_data/benchmark_absolute_temperature.nc"
VARIABLE = "temperature"
DEPTH = 100.0
FOCUS = "high_temperature_anomaly"


def _detect_depth_name(data):
    for candidate in (
        "depth",
        "depth_km",
        "z",
    ):
        if candidate in data.coords:
            return candidate
    raise ValueError(
        "Depth coordinate not found. "
        f"Available: {list(data.coords)}"
    )


def main():
    dataset = xr.open_dataset(
        DATA_PATH
    )

    try:
        if VARIABLE not in dataset.data_vars:
            raise ValueError(
                f"Variable '{VARIABLE}' not found."
            )

        data = dataset[VARIABLE]
        depth_name = _detect_depth_name(
            data
        )
        grid = data.sel(
            {
                depth_name: DEPTH,
            },
            method="nearest",
        ).load()
        actual_depth = float(
            grid[depth_name].values
        )
    finally:
        dataset.close()

    result = generate_palette_candidates(
        data=grid,
        variable_name=VARIABLE,
        variable_type="continuous",
        unit="K",
        focus=FOCUS,
        output_dir=OUTPUT_DIR,
        top_k=3,
        min_anomaly_region_cells=4,
        style="cns_like",
    )

    anomaly = result[
        "anomaly_summary"
    ]
    shared_range = result[
        "shared_range"
    ]

    print()
    print("Detected anomaly regions")
    print(
        "  high:",
        anomaly[
            "high_region_count"
        ],
        "coherent:",
        anomaly[
            "coherent_high_region_count"
        ],
    )
    print(
        "  low:",
        anomaly[
            "low_region_count"
        ],
        "coherent:",
        anomaly[
            "coherent_low_region_count"
        ],
    )

    print()
    print("Range strategy")
    print(
        " ",
        shared_range[
            "range_strategy"
        ],
    )
    print(
        "  display:",
        shared_range[
            "display_min"
        ],
        "to",
        shared_range[
            "display_max"
        ],
    )
    print(
        "  breakpoints:",
        shared_range[
            "breakpoints"
        ],
    )
    print(
        "  color_positions:",
        shared_range[
            "color_positions"
        ],
    )

    print()
    print("Top 3 selected palettes")
    for candidate in result[
        "candidates"
    ]:
        print()
        print(candidate["candidate_id"])
        print(
            "  palette:",
            candidate[
                "palette_name"
            ],
            f"({candidate['palette_id']})",
        )
        print(
            "  scientific score:",
            candidate[
                "palette_score"
            ],
        )
        print(
            "  quality score:",
            candidate[
                "palette_quality_score"
            ],
        )
        print(
            "  similarity to earlier candidates:",
            candidate[
                "palette_max_similarity_to_selected"
            ],
        )
        print(
            "  reason:",
            candidate[
                "palette_selection_reason"
            ],
        )
        print(
            "  palette input:",
            candidate[
                "palette_input_type"
            ],
        )
        print(
            "  CPT path:",
            candidate[
                "cpt_path"
            ],
        )
        print(
            "  figure path:",
            candidate[
                "figure_path"
            ],
        )

    print()
    print("Depth:", actual_depth, "km")
    print(
        "Manifest:",
        result[
            "manifest_path"
        ],
    )
    print(
        "Quality report:",
        result[
            "palette_quality_report_path"
        ],
    )
    print(
        "Palette preview:",
        result[
            "palette_preview_path"
        ],
    )


if __name__ == "__main__":
    main()

