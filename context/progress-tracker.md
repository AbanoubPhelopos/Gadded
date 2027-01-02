# Project status

## 2027-01-02 | Windows release candidate

- Added a read-only [SSH check](../deploy/windows/deploy.ps1) before registry credentials are sent and expanded the [host setup guide](../docs/windows-preview.md). Local Windows PowerShell returned `gadded-ready` with Docker and rejected an unrelated command. Workflow YAML, Bash syntax, Compose configuration, bootstrap dry run and context checks passed. These checks did not exercise a real SSH connection or GitHub runner. Confirm the remote engine, network route and reboot behavior before rollout.

- The [release plan](plans/active/2027-01-02-first-release.md) now uses [GitHub Actions](../.github/workflows/windows-release.yml), GHCR and a restricted SSH command for each successful main update. The [setup guide and diagram](../docs/windows-preview.md) cover one-time IIS configuration. This replaces the scheduled updater and archive delivery.
- The initial Docker suite passed 137 tests and skipped three live provider tests. The revised Compose rehearsal used local application images from `31a6109a0096` and pinned PostgreSQL. CSV, secure cookie, isolation, restart, PDF and 28 bilingual render checks passed. Removed the disposable project.
- Simulated the [receiver](../deploy/windows/deploy.ps1) with valid input, an older run, a bad digest and a failed pull. The IIS bootstrap ran in dry-run mode only. Live GitHub Actions, GHCR access, SSH connectivity, the deployment account's Docker access and public HTTPS remain unverified. No publication, server change or cloud spending occurred.

## 2027-01-02 | Pre-push review

- Updated [Git exclusions](../.gitignore) and both Docker build contexts ([API](../.dockerignore), [frontend](../frontend/.dockerignore)) to exclude local settings, environment files, key material, databases and logs. Git keeps environment templates available for review.

## 2027-01-01 | Context migration

The team is preparing Gadded for the Huawei ICT Competition. The repository contains a working application design and local test suites. No live cloud verification is recorded.

- Completed the [context migration](plans/completed/2027-01-01-context.md). The offline check passed for 83 Markdown files and 15 feature guides. Four checker tests passed. Application behavior was outside this documentation change.
- [Contributor instructions](../AGENTS.md) now require English documentation, prioritize built-ins and maintained libraries, and direct readers to code for contract definitions.
- The web app supports accounts, CSV uploads, saved runs, comparison, optional AI and PDF downloads. See the [feature map](features/README.md).
- The local demo recording uses simulated company search and explanation scenes. The cloud design is labelled as undeployed. Replace those scenes only after a verified run.
- Open items include the approved entry form, instructor details, account, region, service availability and access. See the [backlog](plans/backlog.md).
- The [previous log](archive/superseded/progress-tracker.md) records earlier competitions, migrations and test results. Those results apply to their original revisions.

[Context index](README.md)
