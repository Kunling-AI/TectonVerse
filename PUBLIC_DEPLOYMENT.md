# Public deployment

## Existing deployment

The live application is `https://tectonverse-ai.streamlit.app/`. It currently
uses the dedicated `YiranXu-Eva/tectonverse-streamlit-app` repository. This
organization repository is the complete development/review source. Updating
this repository alone does not switch the existing Cloud app's repository.

## Streamlit Community Cloud

Create an app from a repository you can authorize, use `app.py`, and select
Python 3.12. The root `environment.yml` preserves the deployed GMT 6.5 setup,
PyGMT 0.19 and application dependencies. `packages.txt` supplies Ghostscript.
Do not add a competing `requirements.txt` without checking the platform's
environment precedence. Add `OPENAI_API_KEY` through Advanced settings → Secrets;
optionally set `OPENAI_MODEL`. Do not commit secrets. Restart after changing them.
Run one NOAA and one EarthScope case before sharing the URL.

The server owner's API account pays for visitor requests. Monitor provider
usage and hosting resources; provider budget alerts are not necessarily a hard
stop. Use hosting access restrictions for controlled review. The application
does not implement per-visitor authentication, quotas or billing itself.

## Docker

```bash
docker build -t tectonverse .
docker run --rm -p 8501:8501 -e OPENAI_API_KEY tectonverse
```

Export the key in your host shell first; `-e OPENAI_API_KEY` passes it without
putting its value into the image. The service listens on `PORT` or 8501.
The image build requires network access. The Docker path is provided for
deployment; consult `docs/validation.md` for checks actually executed.

## Presentation website

The presentation site is `https://tectonverse.netlify.app/`. Its source is in
`website/`; its AI launch links point to the Streamlit application. Netlify's
static export does not run Python/GMT. The old random-name Netlify address was
retired when the project was renamed.
