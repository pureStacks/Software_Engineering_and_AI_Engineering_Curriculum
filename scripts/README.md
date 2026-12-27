# Repository Maintenance Scripts

Python standard-library utilities for maintaining The Structured Path learning monorepo.

## Repository assumptions

- The monorepo contains 19 numbered phase directories: `01-...` through `19-...`.
- The core learning monorepo covers Weeks 001–126.
- Phase 20 (Weeks 127–130) is tracked in programme management; its main implementation is in the standalone Capstone III repository.
- The optional React Native/Expo elective is separate from the 19 core phases.
- Weekly directories use names beginning with `week-NNN-`.

## Requirements

- Python 3.10 or newer.
- Git is recommended.
- No third-party Python packages are required.

## Quick start

From the repository root:

```bash
python scripts/setup/check-prerequisites.py
python scripts/validation/validate-repository.py
python scripts/validation/validate-phase-folders.py
python scripts/validation/validate-week-folders.py
python scripts/utilities/generate-repository-tree.py
```

On Windows, use `py` instead of `python` if that is how Python is installed.

## Scripts

### setup/

- `check-prerequisites.py`: report installed tools and versions.
- `setup-environment.py`: create a local `.venv`; does not install packages.

### validation/

- `validate-repository.py`: check required root files and directories.
- `validate-phase-folders.py`: check the 19 phase directories and their week ranges.
- `validate-week-folders.py`: check week numbering and standard weekly README files.
- `check-broken-links.py`: check local Markdown links.
- `check-empty-placeholders.py`: report empty files and common unfinished placeholders.

### automation/

- `generate-week.py`: safely create a weekly folder from a standard template.
- `generate-phase.py`: safely create a phase folder and its weekly folders.
- `update-progress.py`: add or update a weekly progress record.
- `generate-learning-report.py`: generate a Markdown progress report from the CSV log.

### utilities/

- `count-learning-hours.py`: summarize logged learning hours.
- `list-projects.py`: extract project links from the portfolio index.
- `generate-repository-tree.py`: write a text tree of the repository.

## Progress log format

`00-programme-management/progress/weekly-log.csv`

Columns:

`week,phase,status,hours,completed_on,notes`

Allowed statuses: `not-started`, `in-progress`, `completed`, `blocked`.

The progress scripts create this file with a header when it does not exist.

## Safe operation

- Generators refuse to overwrite existing directories or files.
- Progress updates replace only the matching week row in the CSV.
- Repository validation is read-only.
- Review generated content before committing it.
