# TectonVerse presentation website

Live site: https://tectonverse.netlify.app/

This directory preserves the current presentation-site source separately from
the Python/GMT app. It contains the overview, real-data figure atlas, colour-map
explanations, framework, implemented NetCDF tutorials and method descriptions.
The Open AI app buttons target https://tectonverse-ai.streamlit.app/.

The site uses React, TypeScript and the Vinext/Vite toolchain. Its `build` script
produces a worker bundle; `export:netlify` turns the listed routes into static
HTML for Netlify. Read `docs/validation.md` in the parent repository for the build
verification actually performed during synchronization.

```bash
cd website
npm ci
npm run build
npm run export:netlify
```

Set Netlify's base directory to `website`, build command to
`npm run build && npm run export:netlify`, and publish directory to `netlify-dist`.
The source excludes generated distributions, provider credentials, Git metadata,
local databases and node_modules. Updating these files does not automatically
change the existing manually deployed Netlify site.

The original preview-only integration and its local hosting configuration were
removed from the build configuration. The npm lockfile was regenerated to match
the current application dependencies. This source snapshot preserves the
existing website toolchain; it is not a dependency-security certification.
Consult the parent `SECURITY.md` and `docs/validation.md` for known findings.
