"""Build the local cpt-city extension from the reviewed study folder.

Run once after updating the study CSV; runtime never reads Desktop files.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDY = Path.home() / "Desktop" / "TectonVerse_CPT_Study"
OUTPUT = ROOT / "src/tectonverse/visual/palette/data/cpt_city_palettes.json"


def rgb(token: str) -> tuple[int, int, int]:
    if re.fullmatch(r"#[0-9a-fA-F]{6}", token):
        return tuple(int(token[i:i + 2], 16) for i in (1, 3, 5))
    parts = tuple(int(x) for x in token.split("/"))
    if len(parts) != 3 or any(x < 0 or x > 255 for x in parts):
        raise ValueError(f"Unsupported RGB token: {token}")
    return parts


def parse_segments(path: Path) -> list[tuple[float, tuple[int, ...], float, tuple[int, ...]]]:
    segments = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.split()[0] in {"B", "F", "N"}:
            continue
        z0, c0, z1, c1 = line.split()[:4]
        segment = (float(z0), rgb(c0), float(z1), rgb(c1))
        if segment[2] <= segment[0]:
            raise ValueError(f"Non-increasing segment in {path}")
        segments.append(segment)
    if not segments:
        raise ValueError(f"No segments in {path}")
    return segments


def hex_color(color: tuple[int, ...]) -> str:
    return "#%02X%02X%02X" % color


def sample(segments, fraction: float) -> str:
    value = segments[0][0] + fraction * (segments[-1][2] - segments[0][0])
    for z0, c0, z1, c1 in segments:
        if value <= z1 or z1 == segments[-1][2]:
            t = min(1.0, max(0.0, (value - z0) / (z1 - z0)))
            return hex_color(tuple(round(a + t * (b - a)) for a, b in zip(c0, c1)))
    raise AssertionError("Unreachable CPT position")


def build() -> dict:
    records = list(csv.DictReader((STUDY / "selected_palettes.csv").open(encoding="utf-8-sig")))
    palettes = []
    for row in records:
        if row["parse_status"] != "parsed_rgb":
            continue
        segments = parse_segments(Path(row["local_file"]))
        category = row["category"]
        diverging = category.startswith("Diverging")
        discrete = all(c0 == c1 for _, c0, _, c1 in segments)
        name = row["source_member"].rsplit("/", 1)[-1].lower()
        temperature_evidence = bool(re.search(r"temperature|^temp[-_]|^t2m|^sst|^thermal|celsius|fahrenheit", name))
        temperature_difference = "temp_diff" in name
        if temperature_evidence and not temperature_difference:
            tags = ["temperature"]
        elif category.startswith("Topography"):
            tags = ["topography", "bathymetry"]
        elif diverging:
            tags = ["anomaly", "residual", "velocity", "density"]
        else:
            tags = ["general"]
        palette = {
            "palette_id": row["palette_id"],
            "palette_name": row["source_member"].rsplit("/", 1)[-1].removesuffix(".cpt"),
            "source": {"type": "cpt_city", "archive_member": row["source_member"],
                       "author": row["author"], "copyright": row["copyright_note"],
                       "url": row["source_url"], "license_record": row["license_record"]},
            "palette_type": "diverging" if diverging else "sequential",
            "colors": [sample(segments, i / 512) for i in range(513)],
            "suitable_data": ["continuous"],
            "recommended_focus": ["neutral", "high", "low", "both"],
            "scientific_reference": {"variable_scene": category},
            "notes": ["Original CPT fully sampled at 513 positions for rendering; source segments retained.",
                      "Local prototype candidate; scientific semantics and redistribution license need review."],
            "variable_tags": tags,
            "center_policy": "fixed" if diverging else "none",
            "center_value": 0.0 if diverging else None,
            # Diverging CPTs need a separate check that their neutral midpoint
            # truly represents zero; discrete CPTs need exact step rendering.
            "status": "catalogued" if (diverging or (discrete and float(row.get("lightness_monotonicity") or 0) < .78)) else "candidate",
            "cpt_city_category": category,
            "temperature_evidence": "name_explicit" if temperature_evidence and not temperature_difference else "none",
            "cpt_city_discrete": discrete,
            "cpt_segments": [{"z0": z0, "color0": hex_color(c0), "z1": z1,
                              "color1": hex_color(c1)} for z0, c0, z1, c1 in segments],
            "original_z_range": [segments[0][0], segments[-1][2]],
            "review_status": row["review_status"],
        }
        palettes.append(palette)
    return {"schema_version": "cpt-city-study-v1", "source": "cpt-city-cpt-3.7.0.zip",
            "palettes": palettes}


if __name__ == "__main__":
    payload = build()
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {len(payload['palettes'])} CPT records to {OUTPUT}")
