
# GitHub Repository Configuration

This directory contains the GitHub-specific configuration for
The Structured Path learning monorepo.

It provides automated quality checks, contribution templates,
issue forms, and dependency update configuration.

## Directory Structure

| Path | Purpose |
|---|---|
| `workflows/` | GitHub Actions automation |
| `ISSUE_TEMPLATE/` | Structured issue submission forms |
| `PULL_REQUEST_TEMPLATE.md` | Pull request submission guidelines |
| `dependabot.yml` | Automated dependency update configuration |

## Automated Workflows

| Workflow | Responsibility |
|---|---|
| `markdown-lint.yml` | Checks Markdown formatting |
| `links-check.yml` | Checks links in Markdown documents |
| `repository-quality.yml` | Validates required repository files |
| `structure-validation.yml` | Validates curriculum phase and week directories |

## Issue Templates

- `bug-report.yml`: Report repository problems.
- `documentation-improvement.yml`: Suggest improvements to learning documentation.
- `learning-resource-request.yml`: Suggest useful learning resources.

## Contribution Process

1. Read the root `CONTRIBUTING.md`.
2. Open an issue when reporting a problem or proposing a substantial change.
3. Create a branch for your changes.
4. Submit a pull request using the repository pull request template.
5. Ensure the automated checks pass.

## Workflow Permissions

GitHub Actions workflows should use the minimum permissions
required to perform their tasks.

The validation workflows are read-only. They do not deploy
applications, publish packages, or modify repository content.

## Maintenance

Update this directory whenever the repository's contribution
process, validation scripts, or automation requirements change.
