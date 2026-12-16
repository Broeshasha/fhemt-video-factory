# Run the script pilot (10 scripts) with the Anthropic Message Batches API.
# The key is typed at a hidden prompt, lives only in this PowerShell process, and is removed at the end.
param([string]$Only = "")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python -c "import anthropic, sympy"
if ($LASTEXITCODE -ne 0) { Write-Host "Missing Python packages. Run: python -m pip install anthropic sympy"; exit 1 }
Write-Host "Paste the key with a RIGHT-CLICK in this window (Ctrl+V may paste only one invisible character), then Enter."
$key = $null
for ($try = 1; $try -le 3; $try++) {
    $sec = Read-Host -AsSecureString "Anthropic API key (hidden)"
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
    $k = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr).Trim()
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    if ($k.StartsWith("sk-ant-") -and $k.Length -gt 40) { $key = $k; break }
    Write-Host ("That does not look like a key (received " + $k.Length + " characters; a key starts with sk-ant-). Try again.")
}
$k = $null
if (-not $key) { Write-Host "No valid key - nothing was sent."; exit 1 }
try {
    $env:ANTHROPIC_API_KEY = $key
    $key = $null
    if ($Only) { python scripts/gen_scripts.py submit pilot $Only } else { python scripts/gen_scripts.py submit pilot }
    $ok = ($LASTEXITCODE -eq 0)
} finally {
    Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
}
if (-not $ok) { Write-Host "Batch step failed - nothing to check."; exit 1 }
python scripts/check_scripts.py pilot
