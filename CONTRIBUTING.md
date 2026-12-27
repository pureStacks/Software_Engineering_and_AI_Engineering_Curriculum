# Contributing to The Structured Path

Thank you for helping improve The Structured Path. This repository is a
project-driven learning monorepo, so contributions should preserve its
curriculum structure, learning focus, and reviewability.

## Before you contribute

- Read the repository [README](README.md).
- Review the [Code of Conduct](CODE_OF_CONDUCT.md).
- Search existing issues and pull requests before opening a new one.
- Use a GitHub issue for substantial proposals, broken curriculum structure,
  or changes that affect multiple areas.
- Do not include API keys, credentials, private URLs, personal data, or other
  secrets.

## Repository structure

- Numbered phase directories contain the core curriculum.
- Weekly directories use `week-NNN-topic-name` naming.
- `00-programme-management/` contains programme planning and progress records.
- `90-shared-resources/` contains reusable resources.
- `91-assessment-library/` contains assessment materials.
- `92-engineering-playbook/` contains engineering references.
- `93-ai-usage-and-learning-logs/` contains AI usage and learning records.
- `94-project-experimentation/` contains experiments.
- `95-templates/` contains reusable templates.
- `96-notes-and-revision/` contains revision material.
- `elective-mobile-engineering/` is intentionally reserved for future optional
  elective content and should not be populated by general curriculum changes.

Major portfolio applications and professional capstone implementations should
remain in independent repositories.

## Getting started

1. Clone the repository.
2. Use Python 3.10 or newer for maintenance scripts.
3. Run `python scripts/setup/check-prerequisites.py`.
4. Run the repository validators before and after changes.
5. Create a focused branch for your change.

On Windows, use `py` instead of `python` if that is how Python is installed.

## Naming conventions

- Use lowercase kebab-case for directory and file names.
- Use zero-padded week numbers: `week-001`, not `week-1`.
- Keep weekly work in its corresponding weekly directory.
- Use descriptive names that reflect the content.
- Do not rename existing curriculum directories without a documented migration
  reason.

## Content guidelines

### Learning material

- Verify technical claims against official documentation or reliable sources.
- Cite external resources and distinguish them from original explanations.
- Keep examples focused, reproducible, and appropriate for the stated learning
  level.
- Explain assumptions and prerequisites.
- Do not present AI-generated material as verified without review.
- Do not fabricate citations, test results, screenshots, or evidence.

### Code and examples

- Keep examples self-contained when practical.
- Use clear variable names and consistent formatting.
- Include prerequisites and expected output when they are necessary to reproduce
  an example.
- Avoid hard-coded credentials, tokens, hosts, or private endpoints.
- Test code examples in a clean environment when the change introduces runnable
  code.

### Documentation

- Use Markdown headings in a logical hierarchy.
- Keep one top-level heading per document.
- Use relative links for repository-local resources.
- Use fenced code blocks with language identifiers.
- Keep line lengths readable; Markdown lint rules are authoritative.
- Update directly related navigation or index files when paths change.

## Commit conventions

Use a concise imperative subject with a conventional type prefix:

```text
docs: add week 006 programming notes
feat: add repository validation script
fix: correct broken phase navigation link
test: add weekly folder validation tests
refactor: reorganize shared resources
chore: update markdown lint configuration
```

Keep commits focused. Separate unrelated documentation, structure, and automation
changes when practical.

## Branching

- Create a short-lived branch from the current default branch.
- Use a descriptive name such as `docs/week-006-notes` or
  `fix/broken-phase-link`.
- Rebase or merge the latest default branch only when required by repository
  maintainers.
- Do not commit generated or local environment files.

## Pull requests

Use the pull request template and include:

- A concise summary of the change.
- The affected phase, week, or repository-wide area.
- The reason for the change.
- Relevant technical references.
- Validation commands and their results.
- Evidence for behavior that is not obvious from the diff.

Keep pull requests focused. Explain any necessary deviation from the existing
structure or conventions.

## Validation

Run the checks relevant to your change:

```bash
python scripts/validation/validate-repository.py
python scripts/validation/validate-phase-folders.py
python scripts/validation/validate-week-folders.py
python scripts/validation/check-broken-links.py
python scripts/validation/check-empty-placeholders.py
```

For Markdown changes, also run the repository Markdown lint command:

```bash
npx markdownlint-cli2 "**/*.md"
```

Do not claim a check passed unless it was run successfully. If a check is not
applicable, explain why in the pull request.

## Reporting issues

When reporting a problem:

- Use the appropriate issue template.
- Include the affected path, phase, week, or workflow.
- Describe the expected and observed behavior.
- Add reproducible steps, error messages, or screenshots where useful.
- Remove secrets and private data before submitting.

For a code of conduct report, follow the reporting guidance in
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Review process

Maintainers review changes for:

- Accuracy and technical reliability.
- Consistency with the curriculum structure.
- Markdown and repository validation results.
- Appropriate citations and attribution.
- Security, privacy, and secret handling.
- Scope and absence of unrelated changes.

Address review feedback directly and keep the pull request updated. A
maintainer may request revisions or a smaller scope before merging.

## Code of conduct

All participants must follow the
[Code of Conduct](CODE_OF_CONDUCT.md). Unacceptable behavior may be reported
using the process described there.
