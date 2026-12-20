# TaskSpec

The planner translates a request into a JSON object. A representative map task:

```json
{
  "plot_type": "map",
  "variable": "velocity",
  "depth_km": 100,
  "focus": "low_values",
  "style": "cns_like",
  "palette_preference": "auto"
}
```

The workflow resolves the requested variable and available depth/time against
the actual dataset. Interface selections can explicitly override parsed choices.
The current application implements maps, even though the planner prompt lists
future plot vocabulary. Display styling does not establish scientific validity.
See `src/tectonverse/ai/planner.py` and `workflows/visualization_workflow.py` for
the executable schema handling. Rendering revisions use the separate allowlist
in `workflows/figure_revision_schema.py`.
