param(
    [string]$Compiler = ""
)
$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
if ([string]::IsNullOrWhiteSpace($Compiler)) {
    python (Join-Path $Root "tools\tests\test_hamle1_chain_ast.py") --source-root $Root
} else {
    python (Join-Path $Root "tools\tests\test_hamle1_chain_ast.py") --source-root $Root --compiler $Compiler
}
