param(
    [switch]$SkipDev
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $ProjectRoot

function Get-PythonCommand {
    $candidates = @(
        @{ Command = "python"; Args = @() },
        @{ Command = "py"; Args = @("-3") }
    )

    foreach ($candidate in $candidates) {
        try {
            $versionText = & $candidate.Command @($candidate.Args + @(
                    "-c",
                    "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')"
                )) 2>$null
            if ($LASTEXITCODE -ne 0 -or -not $versionText) {
                continue
            }

            $parts = $versionText.Trim().Split(".")
            $major = [int]$parts[0]
            $minor = [int]$parts[1]
            if ($major -gt 3 -or ($major -eq 3 -and $minor -ge 10)) {
                return $candidate
            }
        }
        catch {
            continue
        }
    }

    return $null
}

$python = Get-PythonCommand
if (-not $python) {
    Write-Host "Python 3.10+ was not found in PATH." -ForegroundColor Red
    Write-Host "Install Python 3.10+ or use a documented portable Python fallback."
    Write-Host "Do not install Node/npm or Docker for this Streamlit project."
    exit 1
}

$version = & $python.Command @($python.Args + @("--version"))
Write-Host "Detected $version"

if (-not (Test-Path ".venv")) {
    Write-Host "Creating .venv ..."
    & $python.Command @($python.Args + @("-m", "venv", ".venv"))
}
else {
    Write-Host ".venv already exists."
}

$venvPython = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$activate = Join-Path $ProjectRoot ".venv\Scripts\Activate.ps1"

if (Test-Path $activate) {
    try {
        . $activate
    }
    catch {
        Write-Host "Activation was skipped. Continuing with explicit .venv Python."
    }
}

Write-Host "Upgrading pip ..."
& $venvPython -m pip install --upgrade pip

Write-Host "Installing runtime requirements ..."
& $venvPython -m pip install -r requirements.txt

Write-Host "Installing local src package in editable mode ..."
& $venvPython -m pip install -e .

if (-not $SkipDev) {
    Write-Host "Installing development requirements ..."
    & $venvPython -m pip install -r requirements-dev.txt
}

Write-Host ""
Write-Host "Bootstrap complete." -ForegroundColor Green
Write-Host "Next commands:"
Write-Host "  .\.venv\Scripts\python.exe scripts\check_all.py"
Write-Host "  .\.venv\Scripts\python.exe -m streamlit run app.py"
