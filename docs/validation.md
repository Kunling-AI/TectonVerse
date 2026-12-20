# Validation for the source-consolidation snapshot

Date: 20 December 2026. These are executed local checks, not proposed benchmarks.

## Results

| Check | Observed result |
|---|---|
| Complete Python regression suite | 73 passed; no API key or live model call required |
| Real-data reproduction | 5 cases, 15 candidate PNGs generated |
| Original field integrity | xarray identity check passed for every case |
| Candidate numeric mapping | Same display limits, breakpoints and colour positions per case |
| Candidate rendering | Same non-palette rendering signature per case |
| Streamlit startup | Initial page rendered without exceptions through AppTest |
| Python distributions | Source archive and wheel built successfully |
| Installed wheel, outside checkout | Loaded 102 Registry entries and 513 thermal samples without importing GMT |
| Source archive contents | Included app, scripts, tests and the five reviewer NetCDF files |
| Website source build | Clean npm dependency installation succeeded after retry; build and export generated 18 static pages |
| Website rendered-page regression | 5 tests passed, including public AI links and implemented-only tutorials |
| Credential-pattern check | No matching real-key patterns or secret configuration files in selected source |

The previously failing velocity trace test depended on an ignored historical
output. It now uses a fixed checked-in fixture. Additional checks cover explicit
model configuration and use of the Registry without the optional native renderer.
This is software verification, not a claim of expert preference or scientific discovery.

## Environment actually used

Python 3.12.14; GMT 6.7.0; PyGMT 0.19.0; Ghostscript 10.04.0;
NumPy 2.5.3; xarray 2026.7.0; pandas 3.0.6; netCDF4 1.7.4;
Streamlit 1.65.0; openai 3.26.0; cmcrameri 1.10; pytest 9.1.1.

The local NetCDF test emitted one NumPy/extension-size compatibility warning;
reads, tests and all case renders completed. A clean conda environment is
recommended rather than mixing binary packages from different installations.
The deployed GMT 6.5 environment is retained separately, not claimed as the
environment tested in this local run. Docker was not built during this check.

## Case records

See [`validation/real_cases.json`](validation/real_cases.json) for source URLs,
SHA-256 values, selected variables/layers, focus, software versions and the
actual palette IDs from this run. Figures are regenerated under ignored
`outputs/real_examples/`; the website retains its existing illustrative renders.
Selections depend on the stated scientific focus. Do not substitute earlier
saved selections when reporting this new run.

## Continuous checks

The GitHub Actions configuration runs the suite and packaging checks from a
fresh development environment. Its run status must be read on GitHub; the local
results above do not imply a remote workflow has already passed. Language-model
accuracy, usability, aesthetic preference and throughput require separate studies.

## Website dependency maintenance

The existing website toolchain was preserved rather than upgraded across framework
versions during a source synchronization. `npm audit` on the refreshed lockfile
reported 37 advisories (3 critical, 16 high, 17 moderate, 1 low), including
development/build dependencies such as Vite. This is a known maintenance item,
not a passing security audit. Keep build/development servers private and patch
the toolchain with separate regression checks before using it as a server-hosted
application. The currently published Netlify presentation is a static export.
The separate `npm audit --omit=dev` check reported zero production-dependency
advisories for this lockfile. That narrower result does not clear the full build tree.
