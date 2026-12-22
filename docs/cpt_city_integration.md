# cpt-city palette integration (local prototype)

The runtime registry loads `src/tectonverse/visual/palette/data/cpt_city_palettes.json`
alongside the existing CNS registry. It does not depend on the Desktop study
folder at app startup. The source study is in
`~/Desktop/TectonVerse_CPT_Study/` and can be rebuilt with
`python scripts/build_cpt_city_registry.py` when that folder is present.

The extension contains 67 RGB CPTs. Each record retains all original numeric
segments and 513 full-range color samples. The original z interval is recorded
for provenance only; the existing Range Optimizer sets the actual data range.
Rendering expands the sampled palette across the shared scientific breakpoints.

39 CPTs have `status=candidate` and can pass through the existing
PaletteSelector, quality control, and diversity reranker. The remaining 28
are `catalogued`: strongly non-monotonic discrete maps are held back, and diverging maps
need a verified neutral/reference center. Discrete CPTs now render with their
original step boundaries mapped into the shared scientific range. The unparsed `gmt_topo` source stays
in the Desktop study only. All source licenses and scientific semantics still
need human review before redistribution or permanent recommendation.

For continuous temperature data, a 0.8 prior favors CPTs with explicit temperature
evidence in their source filenames and a 0.2 prior keeps compatible general sequential palettes in the
pool. These are ranking weights, not probabilities. Only `cmocean/thermal` currently
passes the quality gate among the name-evidenced temperature sources in this study;
the other named sources remain catalogued or are rejected by quality control.
With three visible candidates, the workflow presents qualified name-evidenced CPTs
and a general comparison when available. All candidates share the same
range, anomaly analysis, projection, and rendering configuration.

To run the Streamlit demo from the project root in the configured environment:

```sh
streamlit run app.py
```

Upload a NetCDF file or use the default sample and ask for a 100 km
temperature map. The candidate manifest records the selected palette IDs,
quality checks, and the category-prior policy. The user can still select A/B/C
and continue rendering-only revisions.
The figure cards show source provenance and evidence. An optional evaluation form
stores the chosen candidate, clarity rating, and reason in that run's
`palette_feedback.json` for later human review and weighting research.
