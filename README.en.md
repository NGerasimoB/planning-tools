# Planning Tools

**Decision journal and 12-week planning with expectation reviews and weekly tracking.**

Codex · 2026.12.13 · [Русский](README.md)

[Features](#features) · [Install](#install) · [Commands](#commands) · [FAQ](#faq)

## Standalone repositories

Use these repositories for current versions and individual installation:

| Skill | Purpose |
| :--- | :--- |
| [Decision Journal](https://github.com/NGerasimoB/decision-journal#readme) | Record decisions, predictions and actual outcomes without rewriting the original rationale. |
| [Twelve Week Year](https://github.com/NGerasimoB/twelve-week-year#readme) | Plan a 12-week cycle, balance workload and review weekly results. |

Copies here remain available for existing installations. Install each skill from one source only.

<a name="features"></a>

## What Planning Tools does

```text
$decision-journal Compare my course launch expectations with the results in my notes.
```

Expectations, outcomes and a lesson for next time.

## Why use it

Six drafted lessons can still miss a launch if recording and review were never scheduled. The planner allocates weekly work. The journal captures why you chose that pace and when to reconsider.

## Inside the kit

- `decision-journal`: Records choices, alternatives and predictions before outcomes are known.
- `twelve-week-year`: Schedules work over twelve weeks and tracks execution.

## How it works

1. Record the goal and expectations.
2. Schedule weekly actions.
3. Compare execution with the plan and revisit the decision.

<a name="install"></a>

## Installing from the bundle

To install a subset, keep only the required mappings after checking dependencies.

Paste into Codex:

```text
Install from https://github.com/NGerasimoB/planning-tools, branch main:
skills/decision-journal → $CODEX_HOME/skills/decision-journal
skills/twelve-week-year → $CODEX_HOME/skills/twelve-week-year
Copy the folders with resources, excluding .git.
CODEX_HOME defaults to ~/.codex. Preserve local edits.
Check dependencies and skill discovery. Report missing components.
Do not run production tasks during setup.
```

<details>
<summary><strong>Requirements and dependencies</strong></summary>

Codex · Windows / macOS / Linux

Python 3.11+. If system time zone data is missing use `python -m pip install tzdata`. Set your local zone. Journal default: `~/Documents/Codex/Дневник решений`.

Default time zone: Asia/Yekaterinburg.

</details>

<details>
<summary><strong>Manual installation and setup</strong></summary>

1. Download and extract the [ZIP](https://github.com/NGerasimoB/planning-tools/archive/refs/heads/main.zip) or run `git clone --depth 1 https://github.com/NGerasimoB/planning-tools.git`.
2. From the checkout copy one or all folders in full. The usual `$CODEX_HOME` is `~/.codex` or `%USERPROFILE%\.codex` on Windows.

| Source | Installed file |
|---|---|
| [skills/decision-journal](skills/decision-journal/SKILL.md) | `$CODEX_HOME/skills/decision-journal/SKILL.md` |
| [skills/twelve-week-year](skills/twelve-week-year/SKILL.md) | `$CODEX_HOME/skills/twelve-week-year/SKILL.md` |

</details>

<details>
<summary><strong>Verification, updates and removal</strong></summary>

- Type `$` in a new Codex chat and select an installed skill such as `$decision-journal`. Ask for required inputs without running the task.
- Download the latest version and replace only the chosen folder after saving local edits.
- To uninstall remove only that skill folder from `skills` and start a new chat.

</details>

<a name="commands"></a>

## Commands

| Request | Result |
| :--- | :--- |
| `$twelve-week-year Check week three against my available hours` | Workload conflicts |
| `$decision-journal Record why we postponed launch and when to review it` | Rationale and review date |
| `$twelve-week-year Plan six lessons over twelve weeks.` | Weekly actions, workload and completion criteria. |

<a name="faq"></a>

## FAQ

<details>
<summary><strong>Do I need two logs?</strong></summary>

No. Keep actions in the plan and only decisions worth revisiting in the journal.

</details>

<details>
<summary><strong>How do I distinguish activity from progress?</strong></summary>

Track actions separately from outcomes. Recording a lesson is different from publishing it.

</details>

<details>
<summary><strong>Change history</strong></summary>

2026.12.13 · First publication of this Codex package. Prepared by NGerasimoB.

</details>

<details>
<summary><strong>Technical documentation</strong></summary>

- [decision-journal](skills/decision-journal/SKILL.md)
- [twelve-week-year](skills/twelve-week-year/SKILL.md)
- [records.md](skills/decision-journal/references/records.md)
- [week.md](skills/twelve-week-year/references/week.md)

</details>

<details>
<summary><strong>License and sources</strong></summary>

No separate license is specified for this package.

</details>

---

Package by [NGerasimoB](https://github.com/NGerasimoB) · [More skills](https://github.com/NGerasimoB?tab=repositories)
