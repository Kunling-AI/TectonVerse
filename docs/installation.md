# Installation

## Recommended development environment

Python 3.12, GMT, coastline datasets and Ghostscript are installed together:

```bash
conda env create -f environment-dev.yml
conda activate tectonverse-dev
python -m pytest -q
python scripts/run_real_examples.py --case noaa_sst
python -m streamlit run app.py
```

`environment-dev.yml` targets GMT 6.7 and Python 3.12 for local development and CI.
The separate `environment.yml` preserves the public deployment's GMT 6.5 setup.
See `docs/validation.md` for the environment actually tested in this synchronization.
Conda resolves remaining packages at installation time; these files are not
cross-platform lockfiles. Save `conda list --explicit` for your own study.

## Existing Python/GMT installation

Install GMT and Ghostscript through your operating system or conda-forge first.
Then install the editable application:

```bash
python -m pip install -e ".[app]"
```

Add `.[legacy-io]` for HDF5/VTK readers, `.[palette-import]` for workbook import,
or `.[dev]` for tests and build tools. A base installation includes the numeric
and colour-analysis dependencies. Installing PyGMT through pip does not install
the native GMT library. Verify your installation with `python -c 'import pygmt; pygmt.show_versions()'`.

## AI credentials

Export `OPENAI_API_KEY` in the same shell that launches the app. Optionally export
`OPENAI_MODEL` to a model available to your account. The prototype retains its
existing default; availability is account/provider-dependent. No key is needed
for `scripts/run_real_examples.py` or automated tests. Local `.env` files are
not automatically read. Streamlit Cloud credentials belong in its Secrets UI.

## Files and directories

Launch Streamlit from the repository root, where `app.py` and `sample_data/` live.
The backend wheel includes the Registry JSON and notices, while reviewer NetCDF
files and the Streamlit entry point are supplied in the source checkout.
Generated output needs a writable directory. GMT may fetch missing coastline
resources on first use; install `gshhg-gmt` and `dcw-gmt` in advance for offline use.
