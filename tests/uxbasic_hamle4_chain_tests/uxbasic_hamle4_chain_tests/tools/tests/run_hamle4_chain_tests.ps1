param(
    [string]$UxbExe = "",
    [string]$Root = (Get-Location).Path,
    [switch]$RequireCompiler
)

# Hamle-4 zincirli nesne/metot regresyon testi
# Ornek:
#   .\tools\tests\run_hamle4_chain_tests.ps1
#   .\tools\tests\run_hamle4_chain_tests.ps1 -UxbExe .\bin\uxb.exe -RequireCompiler

$runner = Join-Path $Root "tools\tests\hamle4_chain_runner.py"
if (-not (Test-Path $runner)) {
    Write-Error "Runner bulunamadi: $runner"
    exit 2
}

$argsList = @($runner, "--root", $Root)
if ($UxbExe -ne "") {
    $argsList += @("--uxb", $UxbExe)
}
if ($RequireCompiler) {
    $argsList += "--require-compiler"
}

python @argsList
exit $LASTEXITCODE
