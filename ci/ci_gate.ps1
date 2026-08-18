$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root
$ErrorActionPreference = "Stop"

python .\benchmark_runner.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: phase 1" }

python .\phase2_gate_runner_enforced.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: phase 2" }

python .\run_manifest_runner.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: manifest" }

python .\phase3_reproducibility_runner.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: phase 3" }

python .\phase4_governance_runner.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: phase 4" }

python .\phase5_final_runner.py
if ($LASTEXITCODE -ne 0) { throw "CI gate failed: phase 5" }

Write-Host "CI gate PASS"
