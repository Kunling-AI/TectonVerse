"""Check that reviewer demos stay grounded in the bundled real-data files."""

from tectonverse.workflows.demo_catalog import REAL_DEMOS


def test_real_demo_catalog_is_complete_and_distinguishes_fields():
    assert len(REAL_DEMOS) == 5
    assert {demo.family for demo in REAL_DEMOS} == {"Temperature", "Seismic velocity"}
    assert len({demo.id for demo in REAL_DEMOS}) == 5
    assert all(demo.path.is_file() and demo.path.stat().st_size > 10_000 for demo in REAL_DEMOS)
    assert all(demo.source_url.startswith("https://") and demo.request for demo in REAL_DEMOS)
    assert {demo.variable for demo in REAL_DEMOS if demo.family == "Temperature"} == {
        "temperature", "temperature_anomaly",
    }
    assert {demo.variable for demo in REAL_DEMOS if demo.family == "Seismic velocity"} == {
        "velocity", "velocity_anomaly",
    }
    assert next(demo for demo in REAL_DEMOS if demo.id == "earthscope_dvs").focus == "both_anomalies"
