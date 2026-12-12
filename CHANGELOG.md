# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-12-12

### Fixed
- Socket.IO handlers are now registered before the extension is bound, so they
  are attached to every application instance (not only the first one created).

## [1.0.0] - 2026-12-12

### Added
- `PressCounter`: thread-safe counters shared by the GPIO callback thread and
  the web server threads.
- `ButtonMonitor`: GPIO setup isolated from the web layer, started once by the
  application factory and released on exit.
- In-memory `RPi.GPIO` stub so the app runs and is tested on any machine.
- Test suite (pytest) covering counters, routes, Socket.IO events and simulated
  button presses.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `button_pi`.
- Upgraded to Flask 3 and Flask-SocketIO 5; dropped eventlet in favour of the
  threading async mode, served by gunicorn's `gthread` worker.
- Counter updates are pushed directly from the GPIO callback instead of being
  polled by a background thread every second.
- State-changing endpoints (`increment`, `decrement`, `reset`) now require
  `POST`; unknown channels return `404` instead of `500`.
- Front end migrated to Bootstrap 5 and the Socket.IO 4 client.
- Counters can no longer go below zero.
- Secret key read from the `SECRET_KEY` environment variable.

### Removed
- `fake-rpi` dependency and unused pinned packages (numpy, pylint, ...).

## [0.1.0] - 2020-04-26

### Added
- First working version: two push buttons, live counters over WebSocket,
  manual correction of the scores and Fritzing wiring diagram.

[1.0.1]: https://github.com/francoparodi/button_pi/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/francoparodi/button_pi/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/button_pi/releases/tag/v0.1.0
