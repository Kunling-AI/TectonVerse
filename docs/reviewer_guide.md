# Reviewer guide

## Minimal reproduction, without a language-model account

1. Install the development environment described in `installation.md`.
2. Run `python -m pytest -q`.
3. Run `python scripts/run_real_examples.py --case all` from the repository root.
4. Inspect the three PNGs and `candidate_manifest.json` in each output directory.
5. Use `reproduction_summary.json` to check the data checksum, slice, environment,
   palette IDs and unchanged shared mapping.

The reproduction script uses fixed catalogue requests and calls the same
`generate_palette_candidates` backend as the application. It intentionally
bypasses natural-language interpretation so scientific output can be inspected
without an API call. It records current outputs rather than promising identical
results across unpinned future dependency versions.

## Interactive review

Open `https://tectonverse-ai.streamlit.app/` or run `python -m streamlit run app.py`.
Choose Temperature or Seismic velocity and a real example. Confirm the variable,
depth/time and scientific focus, then generate and compare A/B/C. Read the
decision trace: identified field, compatibility exclusions, candidate reasons
and limitations. Select a candidate and try a visual revision, then roll it back.
Inspect the range comparison separately: numerical-range changes are scientific
mapping adjustments and must be recorded, not treated as typography changes.

## Scientific checks

- Candidate maps must share the same original field, anomaly analysis, display
  limits, breakpoints, colour positions, region, projection and layout.
- Positive absolute fields and signed departures have different semantics;
  use balanced focus when a centred zero reference is required.
- Statistical high/low regions depend on the selected domain. A local crop changes
  its statistical background; compare it as a separate analysis.
- NOAA anomalies are the supplied climatological departures. They are not the
  same object as the tool's MAD-based statistical extremes.
- Seismic contours can cross coastlines because the subsurface field is not
  confined to surface land. White uncovered model regions are not valid estimates.

## Evidence and current boundaries

The source distribution contains complete tests and five small NetCDF excerpts,
not the authors' private uploads or entire output history. No API credentials
are embedded. The five cases demonstrate software behaviour across field types;
they are not an expert aesthetic study, a planner accuracy benchmark or a claim
of new geophysical discoveries. See `validation.md`, `cpt_city_integration.md`
and `THIRD_PARTY_NOTICES.md` for interpretation and resource provenance.
