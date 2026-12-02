# Run the version 2 notebook (about 25 minutes) with visible progress for every cell.
$root = Split-Path -Parent $PSScriptRoot
$scratch = Join-Path $env:TEMP "v2run_du_trial"
& (Join-Path $root ".venv\Scripts\python.exe") (Join-Path $PSScriptRoot "run_v2.py") $scratch
