"""Synthetic gallery used for smoke testing and first-run exploration."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from .export import export_publication
from .maps import global_distribution_map, regional_geology_map
from .sections import mechanism_section, multi_profile_section
from .simulation import evolution_evidence_grid, simulation_grid
from .specs import VariableSpec
from .stats import geo_scatter_stats, uncertainty_plot
from .theme import apply_theme
from .threed import conceptual_3d, volume_fusion_view


def _save(fig, recipe, folder: Path, name: str):
    written, report = export_publication(fig, folder / name, formats=("png",), dpi=180, recipe=recipe, strict=False)
    plt.close(fig)
    return written[0], report


def generate_gallery(output="examples_output", seed=42):
    apply_theme()
    out = Path(output)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(seed)
    results = []

    lon = np.linspace(32, 44, 160)
    lat = np.linspace(-6, 8, 140)
    xx, yy = np.meshgrid(lon, lat)
    relief = 900 * np.sin(xx / 2.8) * np.cos(yy / 3.2)
    points = {
        "Volcanoes": (rng.uniform(34, 42, 18), rng.uniform(-3, 6, 18)),
        "Stations": (rng.uniform(33, 43, 24), rng.uniform(-5, 7, 24)),
    }
    fig, _, recipe = regional_geology_map(lon, lat, relief, points=points, variable=VariableSpec("Relief", "sequential", "m"), scale_length=2)
    results.append(_save(fig, recipe, out, "01_regional_geology_map"))

    groups = {
        "Carbonatite": (rng.uniform(-170, 170, 40), rng.uniform(-60, 70, 40)),
        "Sulfide": (rng.uniform(-170, 170, 32), rng.uniform(-60, 70, 32)),
        "Peridotite": (rng.uniform(-170, 170, 28), rng.uniform(-60, 70, 28)),
    }
    distances = {name: rng.gamma(2 + i * 0.3, 120, len(coords[0])) for i, (name, coords) in enumerate(groups.items())}
    fig, _, recipe = global_distribution_map(groups, distances=distances)
    results.append(_save(fig, recipe, out, "02_global_distribution_map"))

    depth = np.linspace(0, 220, 90)
    profiles = {f"Region {c}": 4.2 + 0.003 * depth + 0.08 * np.sin(depth / (18 + i * 2)) + i * 0.04 for i, c in enumerate("ABCDE")}
    uncertainty = {name: (value - 0.035, value + 0.035) for name, value in profiles.items()}
    fig, _, recipe = multi_profile_section(depth, profiles, uncertainty=uncertainty, interfaces={"Moho": (28, 40), "LAB": (120, 155)}, xlabel="Vs (km s⁻¹)")
    results.append(_save(fig, recipe, out, "03_multi_profile_section"))

    domains = [
        {"polygon": [[0, 0], [100, 0], [100, 40], [0, 55]], "label": "Crust", "color": "#D7C6A5"},
        {"polygon": [[0, 55], [100, 40], [100, 145], [0, 125]], "label": "Lithosphere", "color": "#74A9B0"},
        {"polygon": [[0, 125], [100, 145], [100, 200], [0, 200]], "label": "Asthenosphere", "color": "#F06A91", "alpha": 0.45},
        {"polygon": [[62, 90], [92, 92], [94, 142], [68, 134]], "label": "S-rich root", "color": "#0077A8"},
    ]
    arrows = [{"start": (35, 185), "end": (55, 105), "label": "Carbonated melt", "color": "#F28E2B"}]
    fig, _, recipe = mechanism_section(domains, arrows=arrows)
    results.append(_save(fig, recipe, out, "04_mechanism_section"))

    x1 = rng.lognormal(0.3, 0.7, 90)
    x2 = rng.lognormal(0.8, 0.7, 70)
    stat_groups = {
        "Cratonic": (x1, 25 * x1 ** 0.7 * rng.lognormal(0, 0.3, x1.size)),
        "Non-cratonic": (x2, 12 * x2 ** 0.7 * rng.lognormal(0, 0.35, x2.size)),
    }
    fig, _, recipe = geo_scatter_stats(stat_groups, xscale="log", yscale="log", xlabel="Al₂O₃ (wt%)", ylabel="S (ppm)")
    results.append(_save(fig, recipe, out, "05_geo_scatter_stats"))

    x = np.linspace(0, 100, 18)
    truth = 2.2 + 0.035 * x
    y = truth + rng.normal(0, 0.22, x.size)
    models = {"Model A": truth, "Model B": 2.5 + 0.028 * x, "Model C": 1.9 + 0.041 * x}
    fig, _, recipe = uncertainty_plot(x, y, yerr=np.full_like(x, 0.25), models=models, constraint_windows=[(35, 48, "1σ constraint")], xlabel="Crystallization (%)", ylabel="Th (ppm)")
    results.append(_save(fig, recipe, out, "06_uncertainty_plot"))

    grid_x = np.linspace(-2.6, 2.6, 100)
    grid_y = np.linspace(-1.5, 1.5, 60)
    gx, gy = np.meshgrid(grid_x, grid_y)
    times = [0, 1, 2, 3]
    melt = np.stack([np.exp(-((gx - 0.55 * t) ** 2 + gy**2) / (1.4 + 0.2 * t)) for t in times])
    temp = np.stack([1200 + 500 * np.exp(-((gx - 0.35 * t) ** 2 + gy**2) / 1.7) for t in times])
    comp = np.stack([8 + 4 * np.sin(gx - 0.45 * t) * np.exp(-gy**2) for t in times])
    fig, _, recipe = simulation_grid(
        {"Melt fraction": melt, "Temperature": temp, "FeO": comp}, times,
        variable_specs={
            "Melt fraction": VariableSpec("Melt fraction", "sequential", "%", cmap="cividis"),
            "Temperature": VariableSpec("Temperature", "sequential", "°C", cmap="inferno"),
            "FeO": VariableSpec("FeO", "sequential", "wt%", cmap="magma"),
        },
    )
    results.append(_save(fig, recipe, out, "07_simulation_grid"))

    panels = []
    for stage in range(6):
        data = np.sin(gx * (0.5 + stage * 0.08)) * np.cos(gy * 2) + stage * 0.15
        if stage in {2, 5}:
            data = data.copy()
            data[data < -0.5] = np.nan
        panels.append({"data": data, "title": f"Stage {stage + 1}", "variable": VariableSpec("Thickness", "sequential", "km", cmap="cividis")})
    fig, _, recipe = evolution_evidence_grid(panels)
    results.append(_save(fig, recipe, out, "08_evolution_evidence_grid"))

    sx, sy = np.meshgrid(np.linspace(0, 100, 35), np.linspace(0, 70, 28))
    surfaces = [
        {"x": sx, "y": sy, "z": 8 + 4 * np.sin(sx / 18), "label": "Surface", "color": "#F0F0F0"},
        {"x": sx, "y": sy, "z": 65 + 14 * np.sin(sx / 20), "label": "Lithosphere", "color": "#6FA8DC", "alpha": 0.55},
        {"x": sx, "y": sy, "z": 115 + 10 * np.cos(sx / 16), "label": "Hot mantle", "color": "#E76F51", "alpha": 0.55},
    ]
    fig, _, recipe = conceptual_3d(surfaces, vertical_exaggeration=1.3)
    results.append(_save(fig, recipe, out, "09_conceptual_3d"))

    cloud = np.column_stack([rng.normal(0, 3.0, 420), rng.normal(0, 2.1, 420), rng.uniform(1, 18, 420)])
    event_time = np.linspace(0, 30, len(cloud))
    reservoirs = [{"center": (-2, 0, 12), "label": "Reservoir A", "color": "#2A6FBB"}, {"center": (3, 1, 7), "label": "Reservoir B", "color": "#E58B2A"}]
    fig, _, recipe = volume_fusion_view(cloud, event_time, reservoirs=reservoirs, variable=VariableSpec("Event time", "time", "days"))
    results.append(_save(fig, recipe, out, "10_volume_fusion_view"))
    return results

