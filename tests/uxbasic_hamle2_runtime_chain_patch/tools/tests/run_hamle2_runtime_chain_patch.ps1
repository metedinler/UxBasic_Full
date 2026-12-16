param(
    [string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
)
python (Join-Path $PSScriptRoot "test_hamle2_runtime_chain_patch.py") --root $Root
exit $LASTEXITCODE
