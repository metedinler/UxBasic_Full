param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$scratch = Join-Path $root 'out'
New-Item -ItemType Directory -Force -Path $scratch | Out-Null
$pass = 0; $fail = 0
function Check([string]$name, [scriptblock]$body) {
    try { & $body; if ($LASTEXITCODE -eq 0) { $script:pass++; Write-Host "PASS $name" } else { $script:fail++; Write-Host "FAIL $name (rc=$LASTEXITCODE)" } }
    catch { $script:fail++; Write-Host "FAIL ${name}: $($_.Exception.Message)" }
}
Check 'LIST OF I32 native execution' {
    $out = Join-Path $scratch 'list'
    & $Compiler bld (Join-Path $root 'list_of_i32.uxb') -o (Join-Path $out 'list.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'program.exe not produced' }
    & $exe.FullName | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'DICT OF STRING,F64 native execution' {
    $out = Join-Path $scratch 'dict'
    & $Compiler bld (Join-Path $root 'dict_of_string_f64.uxb') -o (Join-Path $out 'dict.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'program.exe not produced' }
    & $exe.FullName | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'DICTSET/DICTHAS typed key/value execution' {
    $out = Join-Path $scratch 'dict_set'
    & $Compiler bld (Join-Path $root 'dict_set_has.uxb') -o (Join-Path $out 'dict_set.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'dict_set program.exe not produced' }
    & $exe.FullName | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'nested LIST OF DICT native execution' {
    $out = Join-Path $scratch 'nested'
    & $Compiler bld (Join-Path $root 'nested_list_dict.uxb') -o (Join-Path $out 'nested.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'nested program.exe not produced' }
    & $exe.FullName | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'SET OF STRING native execution' {
    $out = Join-Path $scratch 'set'
    & $Compiler bld (Join-Path $root 'set_of_string.uxb') -o (Join-Path $out 'set.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'set program.exe not produced' }
    & $exe.FullName | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'remaining LIST/DICT/SET provider operations native execution' {
    $out = Join-Path $scratch 'provider_remaining'
    & $Compiler bld (Join-Path $root 'provider_remaining.uxb') -o (Join-Path $out 'provider.exe') --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $exe = Get-ChildItem $out -Filter program.exe -Recurse | Select-Object -First 1
    if (-not $exe) { throw 'provider_remaining program.exe not produced' }
    $lines = @(& $exe.FullName | ForEach-Object { $_.ToString().Trim() })
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $expected = @('10','30','1','0','7','1','0','-1','0','0','0')
    if (($lines -join "`n") -ne ($expected -join "`n")) { throw "provider output mismatch: $($lines -join '|')" }
}
Check 'malformed DICT OF rejected' {
    & $Compiler ast (Join-Path $root 'neg_missing_dict_value.uxb') --out-root (Join-Path $scratch 'negative') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'malformed declaration was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'LIST OF I32 rejects STRING element' {
    & $Compiler bld (Join-Path $root 'neg_list_element_type.uxb') -o (Join-Path $scratch 'negative_element.exe') --out-root (Join-Path $scratch 'negative_element') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'wrong LIST element type was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'SET OF STRING rejects numeric element' {
    & $Compiler bld (Join-Path $root 'neg_set_element_type.uxb') -o (Join-Path $scratch 'negative_set.exe') --out-root (Join-Path $scratch 'negative_set') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'wrong SET element type was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'DICTSET rejects numeric key' {
    & $Compiler bld (Join-Path $root 'neg_dict_key_type.uxb') -o (Join-Path $scratch 'negative_dict_key.exe') --out-root (Join-Path $scratch 'negative_dict_key') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'wrong DICT key type was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'DICTSET rejects STRING value for F64' {
    & $Compiler bld (Join-Path $root 'neg_dict_value_type.uxb') -o (Join-Path $scratch 'negative_dict_value.exe') --out-root (Join-Path $scratch 'negative_dict_value') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'wrong DICT value type was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'LISTGET rejects non-integer index' {
    & $Compiler sem (Join-Path $root 'neg_list_index_type.uxb') --out-root (Join-Path $scratch 'negative_list_index') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'non-integer LIST index was accepted' }
    $global:LASTEXITCODE = 0
}
Check 'LIST operation rejects DICT collection' {
    & $Compiler sem (Join-Path $root 'neg_collection_family.uxb') --out-root (Join-Path $scratch 'negative_family') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'LIST operation accepted DICT collection' }
    $global:LASTEXITCODE = 0
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if ($fail -ne 0) { exit 1 }
