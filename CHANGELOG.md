# Changelog

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The project version is defined in `core/version.py`.

## [1.0.2] — 2026-11-27

### Fixed

- The topology graph no longer stays empty: removed the WebEngine software-rasterizer flag and pass data to JS as an object instead of a quoted string.
- Fixed a crash during vulnerability analysis: `AttackSurfaceWorker` and `ActionWorker` now use their own signals instead of the built-in `finished()` signal of `QThread`.
- Missing nmap, malformed XML and invalid `portid` no longer crash the app; temporary XML is always cleaned up.
- Scan error messages are localized.

### Added

- Light and dark themes with `Ctrl+D` toggle; the graph follows the active palette.
- Russian and English UI, with language detected from Windows on first run.
- Persistent settings in `%APPDATA%\NetLens\settings.json`.
- Simplified sidebar and a Settings dialog with five tabs.
- Red accent palette.

> Note: the modernization changes shipped in the same 1.0.2 release line, so commit history does not exactly mirror the version number.

## [1.0.1] — 2026-11-13

### Added

- Initial GUI: ARP scanning, nmap integration, topology graph, attack surface and traffic analyzer.
