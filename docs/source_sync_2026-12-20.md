# Source synchronization: 20 December 2026

## Evidence inspected

| Source | Inspection result |
|---|---|
| Organization repository, `1ed18eb1319e933e3e13b93b98944873db8fa1ee` | 38 tracked files; earlier reader/planner/map prototype |
| Current desktop project | Complete scientific modules, Streamlit app, tests, examples and data |
| Public-app repository, `2960e83f23512505dfd5fc76bea3f08ee93e73ba` | 72 files; same current app plus deployment/lazy-reader/gzip fixes |
| Older nested desktop copies and July prototype | Earlier or separate snapshots; not selected over current implementation |
| Presentation website working source | Latest current pages and real-data assets; newer uncommitted changes included |

Of the 38 organization-repository files, 28 matched the desktop snapshot and
10 differed. No organization path was absent from the desktop source. Of the
public application's files, 62 matched the desktop source directly; the two
Python differences were lazy optional imports and gzip Registry support.
The remaining deployment files were inspected separately.

## Integration choices

- Base scientific implementation/tests/data on the current desktop project.
- Preserve the public-app runtime fixes and deployment environment.
- Package JSON/style/notices explicitly; avoid initializing GMT for Registry use.
- Make the API model configurable without changing its existing default.
- Replace one missing-output test dependency with a fixed regression fixture.
- Add API-free case reproduction, installation/reviewer documentation and CI.
- Preserve the latest website source separately, excluding provider-local state.
- Keep synthetic benchmarks labelled separately from real reviewer cases.
- Keep original scientific algorithms and original data values; no new project licence.

The original desktop folders and existing hosted services are not overwritten
by this source consolidation. The organization repository's existing history is
retained; synchronization is a normal commit/merge, not a force-push or reset.
Repository visibility remains unchanged. Private-repository reviewers need access
from the owners, independently of whether the public website can be viewed.
