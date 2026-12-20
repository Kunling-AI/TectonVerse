# Implemented scope

| Area | Current status |
|---|---|
| Streamlit input | NetCDF latitude/longitude grids |
| Selection | Variable, available depth/time, focus and supported map coverage |
| Scientific analysis | Quality checks, MAD/IQR extremes, connected high/low regions |
| Palette selection | Registry, compatibility, evidence priors, CIELAB quality, diversity |
| Numeric mapping | Shared range and nonuniform breakpoints, explicit manual adjustment |
| Figures | 2D raster maps, original-grid contours, coastlines and colourbars |
| Interaction | Candidate selection, validated visual revisions, history and rollback |
| Examples | Three NOAA temperature/anomaly fields and two EarthScope velocity fields |
| Library-only readers | CSV; HDF5 and VTK with optional dependencies |
| Not in current AI app | Sections, profiles, scatter, 3D, arbitrary generated code |

Planner vocabulary includes some future plot types. The implemented workflow
accepts map tasks and rejects unsupported types; vocabulary is not a feature claim.
