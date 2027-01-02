# Gadded on IIS with event-driven deployment

Every push or merge to `main` starts the [GitHub Actions workflow](../.github/workflows/windows-release.yml). The workflow runs tests, rehearses a restart and publishes the tested frontend and API images to GitHub Container Registry (GHCR). A separate job sends their exact SHA-256 digests over SSH. Windows pulls the images, runs Compose and checks loopback health. GitHub then checks the public HTTPS endpoint.

![The deployment and browser request paths](windows-iis.png)

[Full-size diagram](windows-iis.png) · [Editable Arc source](windows-iis.arc.json)

Deployment runs on every successful main build, including commits with an unchanged application version. A new [backend version](../backend/pyproject.toml) also creates a GitHub Release after deployment. The server never checks for a newer release. GitHub queues deployments and Windows rejects older run numbers. No deployment ZIP, registry password, scheduled task or RDP password is required.

## 1. Inspect the host once

Run these read-only checks in Windows PowerShell on the IIS machine. RDP proves access to Windows. SSH reachability from a GitHub runner is a separate network requirement.

~~~powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version
Get-WindowsCapability -Online -Name OpenSSH.Server* | Select-Object Name, State
Get-Service sshd,docker,com.docker.service -ErrorAction SilentlyContinue | Select-Object Name,Status,StartType
Get-Command docker.exe
docker version --format '{{.Server.Os}}/{{.Server.Arch}}'
docker context inspect --format '{{.Endpoints.docker.Host}}'
docker compose version
Get-NetTCPConnection -LocalPort 8090 -State Listen -ErrorAction SilentlyContinue
Import-Module WebAdministration
Get-WebBinding -HostHeader gadded.from-masr.com
Test-Path D:\Gadded\tools\deploy.ps1
~~~

Stop here until you know what runs the Linux engine. [Docker Desktop does not support Windows Server](https://docs.docker.com/desktop/setup/install/windows-install/). An engine in a Linux VM may work for existing sites but a TCP or SSH Docker context does not satisfy this receiver. Do not switch the shared engine. If Gadded already has a binding or installation, inspect it and skip bootstrap. Identify the existing volumes and credentials before taking over an existing deployment.

The deployment needs a local Linux amd64 engine available through a Windows named pipe, Docker Compose v2 with `--wait`, an unused loopback port 8090, IIS URL Rewrite and ARR proxying. Verify Docker is accessible under the deployment identity after reboot. A Docker engine that runs only in another user's desktop session may be unavailable. A Windows-only container engine cannot run these images.

The site needs DNS pointing to the server and a trusted certificate with a private key in Local Computer > Personal covering the chosen domain. The default hostname is `gadded.from-masr.com`. Only the IIS HTTPS binding serves browser traffic. Nginx routes `/api/` internally. Registration is open to anyone who can reach the site.

## 2. Establish the deployment identity

Use a dedicated local standard user named `gadded-deploy` and a separate Ed25519 key exclusively for this deployment. Give the account access to the intended Docker engine. Docker access is highly privileged. Keep the account out of Administrators, protect the server-side scripts from writes by that account and test engine access under this identity. Do not reuse an administrator login or an RDP key.

If SSH is absent, the Windows OpenSSH Server feature is required. Review the [Microsoft installation guidance](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse) and existing firewall rules first. Installing OpenSSH can create an inbound firewall rule. Use an approved restricted network path from GitHub Actions to the SSH listener. Avoid unrestricted inbound access. A private-only host needs a private networking route from the runner before deployment can succeed.

Generate the deployment key on a trusted administration machine with `ssh-keygen -t ed25519 -f gadded-iis`. For this noninteractive job use a dedicated key without a passphrase. Keep the private file outside the repository. Put the public key in the standard user's `.ssh\authorized_keys` following [Microsoft's key guide](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement). Only that user and administrators should control the key file.

Before installing SSH, confirm the network route. [GitHub advises against allowing every hosted runner IP range](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#ip-addresses). A private address alone will not work from the current hosted job. Resolve the route before opening a listener. Keep inbound access blocked at the perimeter during configuration.

In elevated Windows PowerShell, run only the lines for missing components. Leave a new SSH service stopped until restrictions are ready. Store the unique account password in a password manager. Use the engine's supported access controls and verify which other containers that access covers. Anyone able to control this engine could affect Sehetna.

~~~powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
New-LocalUser -Name gadded-deploy -Password (Read-Host 'New local password' -AsSecureString)
~~~

If the new server has no configuration, copy `$env:WINDIR\System32\OpenSSH\sshd_config_default` to `$env:ProgramData\ssh\sshd_config` and generate missing host keys with `ssh-keygen.exe -A`. Preserve existing keys and configuration. For a new standard user, initialize the profile once with `runas.exe /profile /user:.\gadded-deploy cmd.exe`. Install the public key only after configuring the restrictions below.

## 3. Bootstrap the site once

From an administrator-reviewed checkout, use elevated Windows PowerShell 5.1 at the repository root. The dry run previews the destination. The second command creates the separate IIS site and app pool, HTTPS binding, private state directory and trusted host scripts.

~~~powershell
.\deploy\windows\bootstrap.ps1 -WhatIf
.\deploy\windows\bootstrap.ps1
~~~

The [bootstrap](../deploy/windows/bootstrap.ps1) defaults to `D:\Gadded`. On a different host, pass `-InstallRoot C:\Gadded -Domain solar.example.org -DeployUser gadded-deploy` instead. Use a new top-level folder. One installation per host is supported. The bootstrap refuses collisions and leaves existing sites and global ARR settings alone. Future app deployments reuse the binding and [IIS rule](../deploy/windows/web.config).

## 4. Restrict SSH to the deployment command

For a **new listener dedicated to Gadded**, set `AllowUsers gadded-deploy` and `PasswordAuthentication no` in the global section before the first Match. Do not apply those global changes to an existing shared SSH service. Review all accounts reachable through any proposed firewall change first.

Use a per-user block in `%ProgramData%\ssh\sshd_config` for the dedicated account. Match the actual installation path. Review existing Match rules before enabling it. The [receiver](../deploy/windows/deploy.ps1) accepts the read-only `check-gadded` command and reads deployment data from standard input for `deploy-gadded`. An earlier installation needs the reviewed receiver updated by an administrator before enabling this workflow.

~~~text
Match User gadded-deploy
    AuthenticationMethods publickey
    AllowTcpForwarding no
    AllowAgentForwarding no
    PermitTTY no
    ForceCommand powershell.exe -NoProfile -NonInteractive -File D:\Gadded\tools\deploy.ps1
~~~

Validate with `sshd.exe -t` before applying the change. Reload the service during an approved window with RDP recovery available. Confirm that this identity cannot open an interactive shell. See [Windows OpenSSH configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration). Read the host's **public** key from the trusted server session using `Get-Content "$env:ProgramData\ssh\ssh_host_ed25519_key.pub"`.

For a new service, use `Set-Service sshd -StartupType Automatic` and `Start-Service sshd` after validation. For an existing service, back up the configuration before editing and use `Restart-Service sshd` in the maintenance window. Compare the result of `ssh-keygen -lf "$env:ProgramData\ssh\ssh_host_ed25519_key.pub"` over RDP with the first connection prompt. Stop on any mismatch.

From the trusted machine in the private key directory, replace the example SSH name and port. Run the second command only after the first succeeds.

~~~powershell
ssh -T -o IdentitiesOnly=yes -o HostKeyAlgorithms=ssh-ed25519 -i .\gadded-iis -p 22 gadded-deploy@ssh.example.org check-gadded
ssh -T -o IdentitiesOnly=yes -i .\gadded-iis -p 22 gadded-deploy@ssh.example.org whoami
~~~

Expect `gadded-ready` then a rejection with a nonzero exit code. If a username appears, disable deployment access and correct the Match rule. If Docker fails, check the account's PATH, context, named pipe permissions and Compose plugin. Never remove ForceCommand to make the check pass. Repeat after the next approved reboot before any interactive login. A shared host reboot requires coordination with Sehetna.

## 5. Connect GitHub once

In the public source repository, create an [environment](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) named `iis` restricted to the main branch. Protect main and require trusted review of workflow changes. Only the deployment job receives SSH credentials. The hosted runner needs outbound access to the server. No self-hosted runner is installed on IIS.

| Environment setting | Type | Value |
| --- | --- | --- |
| `IIS_HOST` | Variable | Reachable SSH hostname or IPv4 address, without a scheme or port |
| `IIS_SSH_PORT` | Optional variable | Defaults to 22 |
| `IIS_USER` | Optional variable | Defaults to `gadded-deploy` |
| `IIS_DOMAIN` | Optional variable | Defaults to `gadded.from-masr.com`. Match the IIS hostname. |
| `IIS_SSH_KEY` | Secret | Dedicated private deployment key including its line breaks |
| `IIS_HOST_KEY` | Secret | Server public host key, starting with `ssh-ed25519`. The workflow supplies the host alias. |

Allow the repository to write its own [GHCR packages](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) and create GitHub Releases. Existing packages must grant this repository Actions access. Review package visibility and billing limits before publishing. The deploy job sends a short-lived package-read token through encrypted standard input. Windows removes the temporary Docker login configuration after pulling the images.

New packages [default to private](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry). Keep both packages linked to this repository. Check package Actions permissions on a denied pull. The SSH check must return `gadded-ready` before Actions transmits the token.

## Verification and recovery

Watch [Actions](https://github.com/AbanoubPhelopos/Gadded/actions/workflows/windows-release.yml) after a main update. A successful deployment has a healthy loopback response and a public HTTPS response. On the default host, these read-only checks show the running commit and services.

~~~powershell
Get-Content D:\Gadded\state\active.json
docker ps --filter 'label=com.docker.compose.project=gadded-preview'
Invoke-RestMethod http://127.0.0.1:8090/api/health
Invoke-RestMethod https://gadded.from-masr.com/api/health
~~~

Match the commit and both digests in `active.json` against the Actions run. This file records local success only. Check the frontend and Sehetna separately. Save a disposable assessment and PDF, then reopen both after the next main update with unchanged version. Expect a second deployment and no duplicate release.

A failed pull leaves the existing containers running. A failed startup or external health check can leave the new containers in place and cause downtime. Check the failed job before retrying. Rerun failed jobs for a transient network issue. A revert on main produces a fresh tested deployment if the schema remains compatible. There is no automatic database rollback. Before schema changes, pause Gadded writes, capture a PostgreSQL dump and matching files volume backup, and protect `state\.env` separately. Test restoration into isolated volumes with a separate project and port before using real data. Verify login, reopening and PDF download there. Never run a shared Docker prune or remove production volumes. The host scripts and IIS configuration remain administrator-managed.

The [workflow](../.github/workflows/windows-release.yml) and receiver target `AbanoubPhelopos/Gadded`. A fork deploying its own images must change the repository guard, GHCR names in both files and GitHub environment settings together. The [status page](../context/progress-tracker.md) records the limits of local verification.
