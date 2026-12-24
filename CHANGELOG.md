# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.3] - 2026-12-24

### Documentation

- The code is the same as in the previous version.
- `AGENTS.md` describes the layout, rules, checks and release of this package.
- Finished and outdated entries are gone from the planning files.

## [3.0.2] - 2026-12-23

### Fixed

- On Windows, FontLab's site-packages folder is found even when `sys.path` spells it with other slashes or letter case.

## [3.0.0]

### Fixed

- `twat ez` runs the same CLI as `twat-ez` instead of printing the version.

### Changed

- Python 3.12 or newer is required.
- All CLI entry points use the shared launcher from `twat>=3.0.0`. Executable
  names and URLs stay text. Use full option names such as `--mode`. Unknown,
  repeated and abbreviated options exit with status 2 before the command runs.
- `--help` prints to stdout without running the command, even after a URL.
  `--verbose` accepts `true` or `false` in any case.

### Removed

- The standalone `py_needs.py` demo that installed Fire and Pydantic, and the
  direct Fire dependency. Use `twat-ez py-needs` for the CLI.
- The tracked agent context file `src/twat_ez/CLAUDE.md`.

### Fixed

- The README no longer documents a `python -m twat_ez.py_needs <command>` CLI that never existed.

- Excluded coding-agent instruction files from wheels and source distributions.

## [2.7.9] - 2026-06-29

### Changed

- `twat_ez.main()` now prints `twat-ez v{version}` directly instead of
  delegating to the Fire CLI dispatcher (fixes `test_main_outputs_version`).

### Added

- MkDocs Material documentation site (`mkdocs.yml` + `docs/`): index page
  with full API narrative and `docs/api.md` for auto-generated API reference.

## [1.7.5] - 2025-02-15

### Added

- Initial release of twat-ez plugin
- Modern Python packaging with PEP 621 compliance
- GitHub Actions workflows for build, test, and release
- Comprehensive test suite setup
- Type hints and runtime type checking
- Pre-commit hooks for code quality
- Ruff configuration for linting and formatting
- MyPy configuration for type checking
- Pytest configuration with benchmarking support
- MIT License
- Basic project documentation

### Features

- Plugin integration with twat
- Development workflow using Hatch
- Support for Python 3.10, 3.11, and 3.12
- Test coverage reporting
- Automated CI/CD pipeline
- Code quality checks and formatting

[1.7.5]: https://github.com/twardoch/twat-ez/releases/tag/v1.7.5
