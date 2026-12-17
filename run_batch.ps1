# FULL SCRIPT BATCH: check 2 scripts in the new format, and if both pass, run the whole batch (about 1,190 scripts).
# The key is typed at a hidden prompt, lives only in this PowerShell process, and is removed at the end.
# Safe to start again after a crash or Ctrl+C: it continues where it stopped.
param([string]$Step = "all", [double]$Floor = 25)   # Step: all | check | run.  Floor: stop when this much credit is left
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python -c "import anthropic, sympy"
if ($LASTEXITCODE -ne 0) { Write-Host "Missing Python packages. Run: python -m pip install anthropic sympy"; exit 1 }

Write-Host ""
Write-Host "How much API credit do you have now, in dollars? (Console -> Billing, e.g. 120)"
$credit = $null
for ($try = 1; $try -le 3; $try++) {
    $c = (Read-Host 'Credit in dollars').Trim().Replace(",", ".").TrimStart("$")
    $v = 0.0
    if ([double]::TryParse($c, [Globalization.NumberStyles]::Float, [Globalization.CultureInfo]::InvariantCulture, [ref]$v) -and $v -gt 0) { $credit = $v; break }
    Write-Host "Please type a number, e.g. 120"
}
if (-not $credit) { Write-Host "No credit amount - nothing was sent."; exit 1 }
if ($credit -le ($Floor + 2)) { Write-Host ("The batch stops at " + $Floor + " dollars left, so there is nothing to spend. Nothing was sent."); exit 1 }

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

Write-Host ""
Write-Host "Starting. Keep this window open and the PC plugged in; it can take several hours. You can go to sleep."
Write-Host "Progress: full\run.log  ·  Morning report: C:\kampuslink-content\video_scripts\MORNING_REPORT.md"
try {
    $env:ANTHROPIC_API_KEY = $key
    $env:FHEMT_START_CREDIT = [string]$credit
    $env:FHEMT_FLOOR = [string]$Floor
    $key = $null
    python -u scripts/batch_run.py $Step
} finally {
    Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:FHEMT_START_CREDIT -ErrorAction SilentlyContinue
    Remove-Item Env:FHEMT_FLOOR -ErrorAction SilentlyContinue
}
