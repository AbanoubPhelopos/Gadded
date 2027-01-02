# First GitHub release to Windows IIS

## Goal and boundaries

Deploy only in response to a successful GitHub Actions run. Preserve the shared engine, existing development environment and other IIS sites. No release polling, scheduled tasks, RDP secrets, image archives or server-side builds.

## Changes

- Before sending credentials, Actions must receive a fixed readiness response from the restricted SSH account. The read-only command checks local Docker and Compose access without starting containers or changing IIS.

- [GitHub Actions](../../../.github/workflows/windows-release.yml) builds the two application images, runs the [rehearsal](../../../deploy/windows/rehearse.mjs) and publishes the tested images to GitHub Container Registry. GitHub Releases record version milestones. The deployment job passes immutable image references directly to the Windows host.
- The [server guide](../../../docs/windows-preview.md) covers initial setup and event delivery. A trusted local script pulls only Gadded images and runs Compose. PostgreSQL and private files persist in project volumes.

## Acceptance

Live acceptance requires a successful Actions run, pinned images, authenticated delivery, verified HTTPS, and a saved assessment reopened after an upgrade. Check that unrelated IIS sites still respond. Confirm backup recovery before storing real data. Record redacted evidence in [progress](../../progress-tracker.md).

[Plans](../README.md) | [Context index](../../README.md)
