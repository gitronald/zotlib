# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.5.0] - 2026-12-30

### Added

- `zotlib --version` and `zotlib -V` print `zotlib <version>` on one plain line and exit, before any other option or command is read.

### Changed

- `zotlib.__version__` is read from the installed package's metadata (`0+unknown` without it), not from a literal in the package.
- PyMuPDF 2 is supported, and a new install gets it. It is a larger download than PyMuPDF 1, since it requires `onnxruntime` and `numpy`.

## [0.4.10] - 2026-12-08

### Changed

- `ZoteroDatabase.get_column_names` raises `ValueError` for a name that is not one of the database's tables, where it passed the name into the query as written.
- The package's public functions carry full type annotations, checked with pyrefly's strict preset.
- The package metadata names an author and links the repository, and the source distribution holds only the package, the README, and this changelog.
- A release is published when its `v*` tag is pushed, where it was published when the release pull request merged.
- The development tooling follows repotemplates 0.21.1: ruff and pyrefly run as pre-commit hooks and in CI ahead of the tests, on Python 3.11 to 3.14. The locked dependencies are brought up to date, `filelock` and `tornado` among them past their published advisories.

### Removed

- The `tomli` fallback in the config loader. It could not run on Python 3.11 or later, which is all the package supports.

## [0.4.9] - 2026-11-06

### Changed

- The locked dependencies and the workflow action pins are brought up to date, past the published advisories open at the time. The package's own code is unchanged.

## [0.4.8] - 2026-10-10

### Changed

- `export-covers` writes each cover and thumbnail through a partial file, so an interrupted run leaves no half-written image behind.

## [0.4.7] - 2026-10-10

### Changed

- `export-covers` skips a cover or thumbnail that is newer than its source PDF, so a rerun renders only what changed. `--force` renders all of them.

Releases before 0.4.7 are recorded in the git history only.
