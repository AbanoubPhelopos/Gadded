# OpenSSH ForceCommand. Only the fixed deployment protocol is accepted on stdin.
$ErrorActionPreference = 'Stop'

function Invoke-ReleaseDocker {
    & docker @args
    if ($LASTEXITCODE) { throw "Docker exited with $LASTEXITCODE." }
}

function Get-ReleaseEndpoint {
    $endpoint = Invoke-ReleaseDocker context inspect --format '{{.Endpoints.docker.Host}}'
    if ($endpoint -notlike 'npipe:////./pipe/*') { throw 'A local Windows Docker named pipe is required.' }
    if ((Invoke-ReleaseDocker version --format '{{.Server.Os}}/{{.Server.Arch}}') -ne 'linux/amd64') {
        throw 'The deployment account needs a local Linux amd64 Docker engine.'
    }
    return $endpoint
}

if ($env:SSH_ORIGINAL_COMMAND -ceq 'check-gadded') {
    Get-ReleaseEndpoint | Out-Null
    if (!(Invoke-ReleaseDocker compose up --help | Select-String -Pattern '^\s+--wait-timeout\s')) {
        throw 'Docker Compose with --wait-timeout is required.'
    }
    Write-Output 'gadded-ready'
    return
}
if ($env:SSH_ORIGINAL_COMMAND -cne 'deploy-gadded') { throw 'Expected deploy-gadded.' }
$run = [Console]::ReadLine()
$commit = [Console]::ReadLine()
$api = [Console]::ReadLine()
$frontend = [Console]::ReadLine()
$actor = [Console]::ReadLine()
$token = [Console]::ReadLine()
if ($run -cnotmatch '^[1-9][0-9]{0,17}$' -or $commit -cnotmatch '^[a-f0-9]{40}$' -or
    $api -cnotmatch '^sha256:[a-f0-9]{64}$' -or $frontend -cnotmatch '^sha256:[a-f0-9]{64}$' -or
    $actor -notmatch '^[a-z0-9_-]+(\[bot\])?$' -or !$token) { throw 'Invalid deployment input.' }

$state = Join-Path (Split-Path -Parent $PSScriptRoot) 'state'
$active = Join-Path $state 'active.json'
$passwordFile = Join-Path $state '.env'
$project = 'gadded-preview'
$lock = [IO.File]::Open((Join-Path $state 'deploy.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
try {
    if (Test-Path $active) {
        $previous = Get-Content -Raw $active | ConvertFrom-Json
        if ([long]$run -lt $previous.run) { throw 'Refusing an older workflow run.' }
    }
    $endpoint = Get-ReleaseEndpoint
    if ($env:GADDED_DB_PASSWORD) { throw 'Unexpected database password override.' }
    if (!(Test-Path $passwordFile)) {
        if (Invoke-ReleaseDocker volume ls -q --filter "label=com.docker.compose.project=$project") {
            throw 'Restore the database password file before deploying.'
        }
        $bytes = New-Object byte[] 32
        $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
        try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
        $password = [BitConverter]::ToString($bytes).Replace('-', '')
        New-Item -ItemType File -Path $passwordFile -Value "GADDED_DB_PASSWORD=$password" | Out-Null
    }
    if ((Get-Content -Raw $passwordFile) -cnotmatch '^GADDED_DB_PASSWORD=[0-9A-F]{64}\s*$') {
        throw 'Invalid database password file.'
    }
    $env:GADDED_API_IMAGE = "ghcr.io/abanoubphelopos/gadded-api@$api"
    $env:GADDED_FRONTEND_IMAGE = "ghcr.io/abanoubphelopos/gadded-frontend@$frontend"
    $options = @('compose', '-p', $project, '--env-file', $passwordFile, '-f', "$PSScriptRoot\compose.preview.yaml")
    Invoke-ReleaseDocker @options config --quiet

    # Use only the read token of this job. Leave the user's Docker login untouched.
    $authDir = New-Item -ItemType Directory -Path (Join-Path $state ([guid]::NewGuid().ToString()))
    $config = Join-Path $authDir.FullName 'config.json'
    try {
        $auth = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("${actor}:$token"))
        @{auths = @{'ghcr.io' = @{auth = $auth}}} | ConvertTo-Json -Depth 4 | Set-Content $config -Encoding ASCII
        foreach ($image in $env:GADDED_API_IMAGE, $env:GADDED_FRONTEND_IMAGE) {
            Invoke-ReleaseDocker --host $endpoint --config $authDir.FullName pull $image
        }
    } finally {
        if (Test-Path $config) { Remove-Item -LiteralPath $config }
        [IO.Directory]::Delete($authDir.FullName)
    }
    Invoke-ReleaseDocker @options up -d --no-build --pull missing --wait --wait-timeout 180
    $health = Invoke-RestMethod -Uri 'http://127.0.0.1:8090/api/health' -TimeoutSec 10
    if ($health.status -ne 'ok') { throw 'Local health check failed.' }
    @{run = [long]$run; commit = $commit; api = $api; frontend = $frontend} |
        ConvertTo-Json | Set-Content "$active.new" -Encoding ASCII
    Move-Item -LiteralPath "$active.new" -Destination $active -Force
    Write-Output "Healthy on loopback at $commit."
} finally {
    $lock.Dispose()
}
