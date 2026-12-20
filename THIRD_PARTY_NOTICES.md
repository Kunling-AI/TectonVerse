# Third-party resources and attribution

No new project-wide licence is applied. Source metadata and notices below are
retained for attribution and permission review, not replaced by a project licence.

## Colour resources

The 67 CPT additions come from `cpt-city-cpt-3.7.0.zip`. Each Registry record
retains its `archive_member`, author, source URL, copyright and `license_record`.
Unmodified corresponding upstream COPYING files are bundled under
`src/tectonverse/visual/palette/data/licenses/`. Their archive-relative paths
match the Registry records. These resources have multiple licences; consult
each notice rather than treating the archive as one permissively licensed work.

The initial 35 entries are a mixture of named library references, curated
scientific rules and CNS-figure-informed approximate anchor schemes. They are
not 35 independently digitized original journal colour tables. Their original
workbook and source metadata remain in `palettes.json` and `palette_evidence.json`.
The source workbook is not required at runtime and is not included in this repository.

Named Matplotlib and Scientific colour maps are provided by their installed
libraries. Cmocean and Fabio Crameri sources retain their attribution in the
CPT records and bundled notices. Do not extend a licence from one map to others.

## Real data

NOAA OISST v2.1 supplies the sea-surface temperature and climatological anomaly
fields for 15 June 2023. EarthScope EMC distributes the FWEA18 and ASIA2024
seismic models. The model authors and original scientific sources must also be
cited. See `sample_data/real_examples/README.md` and the NetCDF global attributes.
The bundled files are excerpts with original masks/meaning preserved and no
artificial anomalies inserted. A data citation is distinct from a code licence.

## Figures and website

Maps under `website/public/images/real-data/` are existing TectonVerse renders
of the attributed datasets. Their presence does not relicense the input data.
Other website icons, fonts and framework dependencies retain their upstream
terms. The build uses package-manager dependencies; this source archive excludes
`node_modules`, deployment credentials and provider-specific local state.
