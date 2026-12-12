# Planning Tools

[Русский](README.md) · Codex · 2026.12.13

Decision journal and 12-week planning with expectation reviews and weekly tracking.

## Examples

> `$decision-journal` Compare my course launch expectations with the results in my notes.

Expectations, outcomes and a lesson for next time.

> `$twelve-week-year` Plan six lessons over twelve weeks.

Weekly actions, workload and completion criteria.

## Requirements

Codex · Windows / macOS / Linux

Python 3.11+. If system time zone data is missing use `python -m pip install tzdata`. Set your local zone. Journal default: `~/Documents/Codex/Дневник решений`.

Default time zone: Asia/Yekaterinburg.

## Agent prompt

> Install into Codex from https://github.com/NGerasimoB/planning-tools, branch main: skills/decision-journal → $CODEX_HOME/skills/decision-journal; skills/twelve-week-year → $CODEX_HOME/skills/twelve-week-year. Copy complete folders with resources, exclude .git and preserve local edits. Check dependencies and skill discovery. Report paths and missing components without running a production task.

## Manual setup

1. Download and extract the [ZIP](https://github.com/NGerasimoB/planning-tools/archive/refs/heads/main.zip) or run `git clone --depth 1 https://github.com/NGerasimoB/planning-tools.git`.
2. From the checkout copy one or all folders in full. The usual `$CODEX_HOME` is `~/.codex` or `%USERPROFILE%\.codex` on Windows.

| Source | Installed file |
|---|---|
| [skills/decision-journal](skills/decision-journal/SKILL.md) | `$CODEX_HOME/skills/decision-journal/SKILL.md` |
| [skills/twelve-week-year](skills/twelve-week-year/SKILL.md) | `$CODEX_HOME/skills/twelve-week-year/SKILL.md` |

## Verify, update and uninstall

- Type `$` in a new Codex chat and select an installed skill such as `$decision-journal`. Ask for required inputs without running the task.
- Download the latest version and replace only the chosen folder after saving local edits.
- To uninstall remove only that skill folder from `skills` and start a new chat.

## Version and credits

2026.12.13 · First publication of this Codex package. Prepared by NGerasimoB.

No separate license is specified for this package.
