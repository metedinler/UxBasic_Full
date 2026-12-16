param(
    [string]$Compiler = ""
)
$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $Root
if ($Compiler -ne "") {
    python tools/tests/test_hamle3_mir_x64_chain_patch.py --compiler $Compiler
} else {
    python tools/tests/test_hamle3_mir_x64_chain_patch.py
}
