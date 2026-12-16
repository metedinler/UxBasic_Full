param(
    [string]$Python = 'python'
)
$ErrorActionPreference = 'Continue'
$passed = 0; $failed = 0
function Check([string]$name, [bool]$ok, [string]$detail='') {
    if ($ok) { Write-Host "PASS $name"; $script:passed++ }
    else { Write-Host "FAIL $name $detail"; $script:failed++ }
}
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$source = Join-Path $PSScriptRoot 'derive_json.uxclz'
$outDir = Join-Path $root 'build\r2_uxclazz'
$out = Join-Path $outDir 'derive_json.uxb'
$null = New-Item -ItemType Directory -Force $outDir
$text = (& $Python (Join-Path $root 'tools\uxclazz\uxclazz.py') $source -o $out 2>&1 | Out-String)
Check 'UXClazz DERIVE JSON generator succeeds' ($LASTEXITCODE -eq 0 -and (Test-Path $out)) $text
if (Test-Path $out) {
    $generated = Get-Content $out -Raw
    Check 'DERIVE JSON uses doubled uXBasic quotes' ($generated.Contains('"""Name"":') -and $generated -notmatch '\\\"Name') $generated
    Check 'DERIVE JSON emits ToJson method' ($generated -match 'METHOD ToJson\(\) AS STRING') $generated
    $compiler = Join-Path $root 'build\compiler\uxb_x64.new.exe'
    if (Test-Path $compiler) {
        $compileText = (& $compiler run $out --target ast 2>&1 | Out-String)
        Check 'generated DERIVE JSON source passes compiler AST' ($LASTEXITCODE -eq 0) $compileText
        $runtimeOut = Join-Path $outDir 'derive_json_runtime.uxb'
        $main = @'

MAIN
    DIM item AS DeepRecord
    DIM escaped AS DeepRecord
    item = NEW DeepRecord("hello", 65)
    PRINT item.ToJson()
    escaped = NEW DeepRecord("a""b", 65)
    PRINT escaped.ToJson()
END MAIN
'@
        Set-Content -LiteralPath $runtimeOut -Value ($generated + $main) -Encoding UTF8
        foreach ($target in @('ast','mir','x64')) {
            $runText = (& $compiler run $runtimeOut --target $target 2>&1 | Out-String)
            Check "generated DERIVE JSON runtime $target" ($LASTEXITCODE -eq 0 -and $runText -match '\{"Name":"hello","Count":65\}' -and $runText -match '\{"Name":"a\\\\"b","Count":65\}') $runText
        }
        foreach ($target in @('js','wasm')) {
            $runText = (& $compiler run $runtimeOut --target $target 2>&1 | Out-String)
            Check "generated DERIVE JSON runtime $target" ($LASTEXITCODE -eq 0 -and $runText -match '\{"Name":"hello","Count":65\}' -and $runText -match '\{"Name":"a\\\\"b","Count":65\}') $runText
        }
    }
}
$nestedSource = Join-Path $PSScriptRoot 'nested_derive_json.uxclz'
$nestedOut = Join-Path $outDir 'nested_derive_json.uxb'
$nestedText = (& $Python (Join-Path $root 'tools\uxclazz\uxclazz.py') $nestedSource -o $nestedOut 2>&1 | Out-String)
Check 'nested DERIVE JSON generator succeeds' ($LASTEXITCODE -eq 0 -and (Test-Path $nestedOut)) $nestedText
if (Test-Path $nestedOut) {
    $nestedGenerated = Get-Content $nestedOut -Raw
    Check 'nested DERIVE JSON calls child ToJson' ($nestedGenerated -match 'THIS\.__ChildValue\.ToJson\(\)') $nestedGenerated
    $nestedRuntimeOut = Join-Path $outDir 'nested_derive_json_runtime.uxb'
    $nestedMain = @'

MAIN
    DIM child AS ChildRecord
    DIM parent AS ParentRecord
    child = NEW ChildRecord("nested")
    parent = NEW ParentRecord(child, 65)
    PRINT parent.ToJson()
END MAIN
'@
    Set-Content -LiteralPath $nestedRuntimeOut -Value ($nestedGenerated + $nestedMain) -Encoding UTF8
    foreach ($target in @('ast','mir','x64','js','wasm')) {
        $nestedRun = (& $compiler run $nestedRuntimeOut --target $target 2>&1 | Out-String)
        Check "nested DERIVE JSON runtime $target" ($LASTEXITCODE -eq 0 -and $nestedRun -match '\{"Child":\{"Name":"nested"\},"Count":65\}') $nestedRun
    }
}
$cycleSource = Join-Path $PSScriptRoot 'cyclic_derive_json.uxclz'
$cycleOut = Join-Path $outDir 'cyclic_derive_json.uxb'
$cycleText = (& $Python (Join-Path $root 'tools\uxclazz\uxclazz.py') $cycleSource -o $cycleOut 2>&1 | Out-String)
Check 'cyclic DERIVE JSON rejected at generation' ($LASTEXITCODE -eq 2 -and $cycleText -match '(?i)cycle') $cycleText
$mutualSource = Join-Path $PSScriptRoot 'cyclic_mutual_derive_json.uxclz'
$mutualOut = Join-Path $outDir 'cyclic_mutual_derive_json.uxb'
$mutualText = (& $Python (Join-Path $root 'tools\uxclazz\uxclazz.py') $mutualSource -o $mutualOut 2>&1 | Out-String)
Check 'mutual cyclic DERIVE JSON rejected at generation' ($LASTEXITCODE -eq 2 -and $mutualText -match '(?i)cycle' -and $mutualText -match 'LeftRecord|RightRecord') $mutualText
$unsafeSource = Join-Path $PSScriptRoot 'unsupported_derive_json.uxclz'
$unsafeOut = Join-Path $outDir 'unsupported_derive_json.uxb'
$unsafeText = (& $Python (Join-Path $root 'tools\uxclazz\uxclazz.py') $unsafeSource -o $unsafeOut 2>&1 | Out-String)
Check 'unsupported DERIVE JSON field rejected' ($LASTEXITCODE -eq 2 -and $unsafeText -match '(?i)unsupported type' -and $unsafeText -match 'PTR') $unsafeText
Write-Host "Toplam: $($passed + $failed) PASS: $passed FAIL: $failed"
if ($failed -ne 0) { exit 1 }
exit 0

