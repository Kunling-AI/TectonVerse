from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import matplotlib.pyplot as plt
import numpy as np

import tectonverse


class PaletteTests(unittest.TestCase):
    def test_signed_data_uses_centered_norm(self):
        spec = tectonverse.VariableSpec("Velocity anomaly", "signed", center=0)
        style = tectonverse.recommend_style(spec, np.array([-2.0, 0.0, 3.0]))
        self.assertEqual(style.norm.vcenter, 0)
        self.assertAlmostEqual(style.norm(0), 0.5)

    def test_forbidden_palette_is_rejected(self):
        with self.assertRaises(ValueError):
            tectonverse.validate_cmap("jet")

    def test_categorical_palette_count(self):
        self.assertEqual(len(tectonverse.categorical_colors(5)), 5)


class RoutingTests(unittest.TestCase):
    def test_projection_recommendations(self):
        self.assertEqual(tectonverse.choose_projection(-180, 180, -90, 90), "robinson")
        self.assertEqual(tectonverse.choose_projection(10, 15, 45, 50), "utm")
        self.assertEqual(tectonverse.choose_projection(-40, 40, 70, 88), "polar_stereographic")

    def test_database_has_five_categories_and_ten_templates(self):
        database = tectonverse.load_design_database()
        self.assertEqual(len(database["categories"]), 5)
        self.assertEqual(len(database["templates"]), 10)
        self.assertEqual(len(database["variable_rules"]), 12)


class FigureTests(unittest.TestCase):
    def tearDown(self):
        plt.close("all")

    def test_smart_signed_field_passes_blocking_checks(self):
        data = np.linspace(-1, 1, 100).reshape(10, 10)
        fig, _, recipe = tectonverse.smart_plot(data, variable=tectonverse.VariableSpec("Residual", "signed"))
        report = tectonverse.audit_figure(fig, recipe=recipe)
        self.assertTrue(report.passed)

    def test_publication_export_writes_provenance(self):
        fig, ax = plt.subplots()
        ax.plot([0, 1], [0, 1])
        recipe = tectonverse.FigureRecipe("test", "stats")
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / "figure"
            written, report = tectonverse.export_publication(fig, base, formats=("png",), recipe=recipe)
            self.assertTrue(written[0].exists())
            self.assertTrue(base.with_suffix(".provenance.json").exists())
            self.assertGreaterEqual(report.score, 0)


if __name__ == "__main__":
    unittest.main()
