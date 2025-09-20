param(
    [string]$venvName = ".venv"
)

Write-Host "Creating virtual environment in $venvName"
python -m venv $venvName
Write-Host "Activating virtual environment"
& "$venvName\Scripts\Activate.ps1"
Write-Host "Installing requirements (if requirements.txt exists)"
if (Test-Path "requirements.txt") {
    python -m pip install -r requirements.txt
}
