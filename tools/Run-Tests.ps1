param(
    [ValidateSet('prod', 'buggy')][string]$Environment = 'prod',
    [ValidateSet('chromium', 'firefox', 'webkit')][string]$Browser = 'chromium',
    [ValidateRange(1, 4)][int]$Workers = 2,
    [switch]$Smoke,
    [switch]$Headed
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
$example = if ($Environment -eq 'buggy') { '.env.buggy.example' } else { '.env.example' }
foreach ($line in Get-Content -LiteralPath $example -Encoding utf8) {
    if ($line.Trim() -and -not $line.TrimStart().StartsWith('#') -and $line.Contains('=')) {
        $key, $value = $line.Split('=', 2)
        [Environment]::SetEnvironmentVariable($key.Trim(), $value.Trim(), 'Process')
    }
}
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python)) { $python = 'python' }
New-Item -ItemType Directory -Force reports | Out-Null
$pytestArgs = @('-m', 'pytest', '--browser', $Browser, '-n', "$Workers",
    '--tracing', 'retain-on-failure', '--screenshot', 'only-on-failure',
    "--output=test-results/$Environment-$Browser", "--html=reports/$Environment-$Browser.html",
    '--self-contained-html', "--junitxml=reports/$Environment-$Browser.xml", '-v')
if ($Smoke) { $pytestArgs += @('-m', 'smoke') }
if ($Headed) { $pytestArgs += '--headed' }
& $python @pytestArgs
exit $LASTEXITCODE
