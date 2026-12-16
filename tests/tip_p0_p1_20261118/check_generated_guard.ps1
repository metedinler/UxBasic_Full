param([string]$OutDirectory='build/tip_generated_guard_20261118')
$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out=[IO.Path]::GetFullPath((Join-Path $root $OutDirectory))
$allowed=[IO.Path]::GetFullPath((Join-Path $root 'build'))+[IO.Path]::DirectorySeparatorChar
if (!$out.StartsWith($allowed,[StringComparison]::OrdinalIgnoreCase) -or (Test-Path -LiteralPath $out)) { throw 'Use a new output directory below build/' }
New-Item -ItemType Directory -Path $out | Out-Null
$production=Join-Path $root 'compiler/scripts/build_uxb_main_64.ps1'
$tokens=$null; $parseErrors=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile($production,[ref]$tokens,[ref]$parseErrors)
if ($parseErrors.Count) { throw ($parseErrors | Out-String) }
$definition=@($ast.FindAll({param($node) $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $node.Name -eq 'Assert-UxbGeneratedRuntimeSource'},$true))
if ($definition.Count -ne 1) { throw 'Exactly one production guard definition required' }
# Load only the exact production guard definition. Do not run the build script.
. ([scriptblock]::Create($definition[0].Extent.Text))
$checks=[Collections.Generic.List[object]]::new()
function Check-Guard([string]$Name,[string]$Source,[string]$Embedded,[string]$ExpectedError='') {
    $message=''
    try { Assert-UxbGeneratedRuntimeSource $Source $Embedded }
    catch { $message=$_.Exception.Message }
    $passed=if($ExpectedError){$message.Contains($ExpectedError)}else{$message -eq ''}
    $checks.Add([ordered]@{name=$Name;passed=$passed;actual=$message;expectedError=$ExpectedError})
}
Check-Guard 'production_js' (Join-Path $root 'runtime/js/common/ux_runtime_core.js') (Join-Path $root 'src/codegen/js/runtime/js_runtime_embedded_generated.fbs')
Check-Guard 'production_wasm_values' (Join-Path $root 'runtime/wasm/ux_value_runtime.js') (Join-Path $root 'src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs')
Check-Guard 'production_wasm_strings' (Join-Path $root 'runtime/wasm/ux_string_runtime.wat') (Join-Path $root 'src/codegen/wasm/runtime/wasm_string_runtime_generated.fbs')
$source=Join-Path $out 'quoted.js'; $embedded=Join-Path $out 'quoted.fbs'
$sourceText='const sample = "quote\\path";'
$embeddedText='    s &= "const sample = ""quote\\path"";" & Chr(10)'
$utf8=[Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($source,$sourceText+[char]10,$utf8)
[IO.File]::WriteAllText($embedded,$embeddedText+[char]13+[char]10,$utf8)
Check-Guard 'quoted_backslashes_crlf' $source $embedded
[IO.File]::WriteAllText($source,$sourceText+[char]10+'// source changed'+[char]10,$utf8)
Check-Guard 'stale_is_rejected' $source $embedded 'generated-runtime: source/embedded mismatch'
[IO.File]::WriteAllText($embedded,'    s &= arbitraryRuntimeExpression'+[char]10,$utf8)
Check-Guard 'dynamic_literal_is_rejected' $source $embedded 'generated-runtime: unsupported generated literal'
Check-Guard 'missing_is_rejected' (Join-Path $out 'absent.js') $embedded 'generated-runtime: source or embedded file missing'
$failed=@($checks | Where-Object {!$_.passed})
$report=[ordered]@{schema='uxb.generated-runtime-guard.v1';buildStarted=$false;productionSha256=(Get-FileHash -LiteralPath $production -Algorithm SHA256).Hash.ToLowerInvariant();total=$checks.Count;passed=$checks.Count-$failed.Count;checks=$checks}
$report | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $out 'summary.json') -Encoding UTF8
Write-Host ('GENERATED_GUARD '+($checks.Count-$failed.Count)+'/'+$checks.Count)
if ($failed.Count) { $failed | ConvertTo-Json -Depth 4; exit 1 }
exit 0
