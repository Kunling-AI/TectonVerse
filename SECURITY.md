# Security and credentials

Never put real API keys in source, issues, screenshots, examples or commits.
Use environment variables or `.streamlit/secrets.toml` locally, and the hosting
provider's secret settings for deployment. Generated output and uploaded data
are excluded from Git by default.

For a suspected vulnerability, use GitHub's private vulnerability reporting
feature if enabled, or contact the repository maintainers through an existing
private channel. Do not post credentials or confidential datasets in a public
issue. Revoke a disclosed key immediately through its provider.

The hosted app uses the server owner's API credentials. Restrict access and
monitor usage when sharing a deployment. This research prototype does not yet
provide built-in per-user billing or durable account isolation; do not submit
confidential data to a public demonstration.

## Known website-tooling advisories

The preserved website toolchain has npm audit findings recorded in
`docs/validation.md`. Do not expose its development server publicly. Static export
verification does not establish that the build/server dependency tree is free of
vulnerabilities. Framework dependency modernization is a separate maintenance task.
