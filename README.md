# TimeLedger

<p align="center"><img src="assets/banner.svg" alt="TimeLedger animated banner" width="100%"></p>

**A local SQLite time tracker for projects, start/stop sessions and per-project totals.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Small projects often lose track of where time went. TimeLedger records explicit sessions on the machine where you run it and turns them into simple totals.

## Features

- Start one named project session at a time and reject accidental overlapping timers.
- Stop the active session and preserve UTC timestamps in SQLite.
- Show current status and totals grouped by project.
- Use an alternate database path for separate workspaces.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py start website\npython3 main.py status\npython3 main.py stop\npython3 main.py report
```

## Example

```text\n$ python3 main.py start docs\nStarted docs at 2026-12-02T10:00:00+00:00\n$ python3 main.py stop\nStopped after 00:42:18\n```

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — automated test workflow

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Notes

The timer does not run as a background service. It stores session start/end timestamps, so a terminal can be closed without losing the active session.

## Contributing

Please include a small, non-sensitive test fixture for parser or calculation changes.

## License

MIT. See [LICENSE](LICENSE).
