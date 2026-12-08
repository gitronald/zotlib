---
id: 12
slug: pyproject-urls
status: retired
branch: null
created: 2026-06-08T11:57:41-07:00
concluded: 2026-12-08T03:09:15-08:00
pr: null
---

# Add a project.urls section to pyproject.toml for the pip homepage

## Plan

`pyproject.toml` has no `[project.urls]` table, so the PyPI/pip project page shows no
homepage or source link. Add a `[project.urls]` section pointing at the repository (and
optionally homepage/issues) so the package page links back to the source.

Carried over from `TODO.md` during the `.planners/` migration (was a `(no plan)` item).

## Log

- **2026-12-08T03:10:09-08:00** — Retired. The `[project.urls]` table, with the repository link, shipped with the template tooling in PR 28, released in v0.4.10. Homepage and issues links were optional and are not added.
