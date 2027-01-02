[CmdletBinding(SupportsShouldProcess)]
param(
    [ValidatePattern('^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+$')]
    [string]$Domain = 'gadded.from-masr.com',
    [ValidatePattern('^[A-Za-z]:\\[A-Za-z0-9_-]+$')]
    [string]$InstallRoot = 'D:\Gadded',
    [ValidatePattern('^[a-zA-Z0-9_-]+$')]
    [string]$DeployUser = 'gadded-deploy'
)

$ErrorActionPreference = 'Stop'
$site = 'GaddedPreview'
$homeDir = $InstallRoot
$tools = "$homeDir\tools"
$web = "$homeDir\site"
if (!$PSCmdlet.ShouldProcess($domain, "Install $site under $homeDir for $DeployUser")) { return }
Import-Module WebAdministration
$deploySid = (Get-LocalUser -Name $DeployUser -ErrorAction Stop).SID.Value
if ((Test-Path $homeDir) -or (Test-Path "IIS:\Sites\$site") -or (Test-Path "IIS:\AppPools\$site") -or
    (Get-WebBinding -HostHeader $domain) -or (Get-ScheduledTask -TaskName 'Gadded preview update' -ErrorAction SilentlyContinue)) {
    throw 'Existing host configuration detected. Refusing to replace it.'
}
if ((docker version --format '{{.Server.Os}}/{{.Server.Arch}}') -ne 'linux/amd64') { throw 'Linux amd64 Docker is required.' }
if (Get-NetTCPConnection -LocalPort 8090 -State Listen -ErrorAction SilentlyContinue) { throw 'Port 8090 is in use.' }
if (!(Get-WebGlobalModule -Name RewriteModule) -or
    !(Get-WebConfigurationProperty -PSPath 'MACHINE/WEBROOT/APPHOST' -Filter 'system.webServer/proxy' -Name enabled).Value) {
    throw 'The shared IIS proxy must already support URL Rewrite and ARR.'
}
[Net.Dns]::GetHostAddresses($domain) | Out-Null
$certificate = Get-ChildItem Cert:\LocalMachine\My -SSLServerAuthentication |
    Where-Object { $_.HasPrivateKey -and (Test-Certificate -Cert $_ -Policy SSL -DNSName $domain -ErrorAction SilentlyContinue) } |
    Sort-Object NotAfter -Descending | Select-Object -First 1
if (!$certificate) { throw "No trusted server certificate covers $domain." }

New-Item -ItemType Directory -Path $homeDir | Out-Null
$sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
icacls.exe $homeDir /inheritance:r /grant:r "*${sid}:(OI)(CI)F" '*S-1-5-18:(OI)(CI)F' '*S-1-5-32-544:(OI)(CI)F' | Out-Null
if ($LASTEXITCODE) { throw 'Could not restrict the deployment directory.' }
New-Item -ItemType Directory -Path $tools, $web | Out-Null
foreach ($name in 'deploy.ps1', 'compose.preview.yaml') {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination $tools
}
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'web.config') -Destination $web
$state = New-Item -ItemType Directory -Path "$homeDir\state"
icacls.exe $tools /grant "*${deploySid}:(OI)(CI)RX" | Out-Null
if ($LASTEXITCODE) { throw 'Could not grant read access to deployment scripts.' }
icacls.exe $state.FullName /grant "*${deploySid}:(OI)(CI)M" | Out-Null
if ($LASTEXITCODE) { throw 'Could not grant access to deployment state.' }
New-WebAppPool -Name $site | Out-Null
icacls.exe $web /grant "IIS AppPool\${site}:(OI)(CI)RX" | Out-Null
if ($LASTEXITCODE) { throw 'Could not grant access to the Gadded site folder.' }
New-Website -Name $site -ApplicationPool $site -PhysicalPath $web -HostHeader $domain -Port 443 -Ssl -SslFlags 1 | Out-Null
Set-WebConfigurationProperty -PSPath 'MACHINE/WEBROOT/APPHOST' -Location $site -Filter 'system.webServer/security/authentication/anonymousAuthentication' -Name userName -Value ''
(Get-WebBinding -Name $site -Protocol https -Port 443 -HostHeader $domain).AddSslCertificate($certificate.Thumbprint, 'My')
Write-Output "IIS configured for $Domain. Deployment command path: $tools\deploy.ps1"
