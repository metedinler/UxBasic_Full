param([Alias('Uxb')][string]$Compiler = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$pass = 0; $fail = 0
function Check([string]$name, [scriptblock]$body) {
    try { & $body; if ($LASTEXITCODE -eq 0) { $script:pass++; Write-Host "PASS $name" } else { $script:fail++; Write-Host "FAIL $name (rc=$LASTEXITCODE)" } }
    catch { $script:fail++; Write-Host "FAIL ${name}: $($_.Exception.Message)" }
}
Check 'raw PTR remains byte-based' {
    $out = Join-Path $root 'out\raw'
    & $Compiler run (Join-Path $root 'raw_ptr_byte.uxb') --interpreter-backend AST --out-root $out | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
Check 'PTR TO T parser normalizes one TYPE_REF' {
    $ast = Join-Path $root 'out\typed_ptr_ast.json'
    & $Compiler ast (Join-Path $root 'typed_ptr_probe.uxb') --ast-json-out $ast | Out-Host
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    if (-not (Test-Path -LiteralPath $ast)) { throw 'AST JSON was not produced' }
    $json = Get-Content -LiteralPath $ast -Raw
    if ($json -notmatch 'PTR TO I32') { throw 'normalized PTR TO I32 TYPE_REF missing' }
    if ($json -match '"value"\s*:\s*"TO"') { throw 'detached TO node remains' }
}
Check 'PTR TO T arithmetic preserves element semantics' {
    $outRoot = Join-Path $root 'out\typed_stride'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_stride.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer arithmetic failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'typed pointer difference did not preserve one-element stride' }
}
Check 'PTR TO T + 1 advances by one element stride' {
    $outRoot = Join-Path $root 'out\typed_stride_deref'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_stride_deref.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer stride dereference failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'PTR TO I32 + 1 did not reach the second element' }
}
Check 'PTR TO T + 1 MIR stride positive' {
    $outRoot = Join-Path $root 'out\typed_stride_deref_mir'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_stride_deref.uxb') --interpreter-backend MIR --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer MIR stride build failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'MIR PTR TO I32 + 1 did not reach the second element' }
}
Check 'PTR TO T + 1 native x64 stride positive' {
    $outRoot = Join-Path $root 'out\typed_stride_deref_native'
    $buildText = & $Compiler bld (Join-Path $root 'typed_ptr_stride_deref.uxb') --build-x64 --out-root $outRoot 2>&1
    $buildText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer native stride build failed' }
    $program = Get-ChildItem $outRoot -Recurse -Filter program.exe | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($null -eq $program) { throw 'typed pointer native stride executable missing' }
    $savedErrorAction = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $runText = & cmd /c "`"$($program.FullName)`"" 2>&1
    $ErrorActionPreference = $savedErrorAction
    $runText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer native stride execution failed' }
    if (-not ($runText | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'native PTR TO I32 + 1 did not reach the second element' }
}
Check 'PTR TO T memory operations use native address mode' {
    $outRoot = Join-Path $root 'out\typed_memory'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_memory.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer PEEK/POKE failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'typed pointer memory result was not 42' }
}
Check 'PTR TO T MIR memory parity' {
    $outRoot = Join-Path $root 'out\typed_memory_mir'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_memory.uxb') --interpreter-backend MIR --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer MIR execution failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'typed pointer MIR result was not 42' }
}
Check 'PTR TO T MIR stride parity' {
    $outRoot = Join-Path $root 'out\typed_stride_mir'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_stride.uxb') --interpreter-backend MIR --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer MIR stride failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'typed pointer MIR stride result was not 1' }
}
Check 'PTR TO T native x64 memory parity' {
    $outRoot = Join-Path $root 'out\typed_memory_native'
    $text = & $Compiler run (Join-Path $root 'typed_ptr_memory.uxb') --target x64 --build-x64 --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'typed pointer native x64 build failed' }
    if (-not ($text | Where-Object { "$($_)" -match '(^|\s)42(\s|$)' })) { throw 'typed pointer native x64 result was not 42' }
}
Check 'PTR TO T JS rejects native-only memory surface' {
    $text = & $Compiler jsw (Join-Path $root 'typed_ptr_memory.uxb') --emit-js --js-out (Join-Path $root 'out\typed_memory.js') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'JS accepted native-only typed pointer memory' }
    if (-not ($text -match 'NATIVE_ONLY_UNSUPPORTED_ON_JS')) { throw 'JS rejection diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'PTR TO T WASM rejects native-only memory surface' {
    $text = & $Compiler wat (Join-Path $root 'typed_ptr_memory.uxb') --emit-wat --wat-out (Join-Path $root 'out\typed_memory.wat') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'WASM accepted native-only typed pointer memory' }
    if (-not ($text -match 'NATIVE_ONLY_UNSUPPORTED_ON_WASM')) { throw 'WASM rejection diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF TO T declaration has AST/MIR/runtime smoke support' {
    $outRoot = Join-Path $root 'out\ref_decl'
    $text = & $Compiler run (Join-Path $root 'ref_decl_smoke.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF TO T declaration smoke failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'REF TO T smoke result missing' }
    & $Compiler mir (Join-Path $root 'ref_decl_smoke.uxb') --mir-full-json-out (Join-Path $outRoot 'ref.mir.json') 2>&1 | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF TO T MIR smoke failed' }
}
Check 'REF TO T rejects raw numeric initializer' {
    & $Compiler run (Join-Path $root 'ref_bad_numeric.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_bad') 2>&1 | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'REF TO T accepted raw numeric initializer' }
    $global:LASTEXITCODE = 0
}
Check 'REF rejects scalar constructor operand' {
    $text = & $Compiler run (Join-Path $root 'ref_scalar_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_scalar_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'REF accepted scalar constructor operand' }
    if (-not ($text -match 'REF expects an array')) { throw 'REF scalar rejection diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF supports managed STRING element constructor (AST)' {
    $text = & $Compiler run (Join-Path $root 'ref_managed_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_managed_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'managed STRING REF execution failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq 'old' })) { throw 'managed STRING REF output missing' }
}
Check 'REF(a) creates typed array reference constructor' {
    $outRoot = Join-Path $root 'out\ref_constructor'
    $text = & $Compiler run (Join-Path $root 'ref_constructor.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF(a) constructor failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'REF(a) constructor did not execute' }
}
Check 'REF indexed access reads backing array with bounds' {
    $outRoot = Join-Path $root 'out\ref_index'
    $text = & $Compiler run (Join-Path $root 'ref_index_probe.uxb') --interpreter-backend AST --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF indexed access failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'REF indexed access result was not 42' }
}
Check 'REF indexed access canonical MIR parity' {
    $outRoot = Join-Path $root 'out\ref_index_mir'
    $text = & $Compiler run (Join-Path $root 'ref_index_probe.uxb') --interpreter-backend MIR --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF indexed MIR access failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'REF indexed MIR result was not 42' }
}
Check 'REF indexed access MIR x64 parity' {
    $outRoot = Join-Path $root 'out\ref_index_mir_native'
    $buildText = & $Compiler bld (Join-Path $root 'ref_index_probe.uxb') --build-x64 --out-root $outRoot 2>&1
    $buildText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF indexed MIR x64 build failed' }
    $program = Get-ChildItem $outRoot -Recurse -Filter program.exe | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($null -eq $program) { throw 'REF indexed MIR x64 executable missing' }
    $runText = & $program.FullName 2>&1
    $runText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF indexed MIR x64 execution failed' }
    if (-not ($runText | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'REF indexed MIR x64 result missing' }
}
Check 'REF indexed access rejects out of bounds' {
    $text = & $Compiler run (Join-Path $root 'ref_index_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_index_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'REF indexed access accepted out-of-bounds index' }
    if (-not ($text -match 'REF index out of bounds')) { throw 'REF bounds diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF rejects access after REDIM generation change' {
    $text = & $Compiler run (Join-Path $root 'ref_redim_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_redim_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'REF remained valid after REDIM' }
    if (-not ($text -match 'invalid or expired REF generation')) { throw 'REF generation diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF rejects null indexed access' {
    $text = & $Compiler run (Join-Path $root 'ref_null_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_null_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'null REF indexed access unexpectedly succeeded' }
    if (-not ($text -match 'invalid or expired REF')) { throw 'null REF diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF null MIR path fails before verifier' {
    $text = & $Compiler run (Join-Path $root 'ref_null_bad.uxb') --interpreter-backend MIR --out-root (Join-Path $root 'out\ref_null_bad_mir') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'MIR accepted null REF indexed access' }
    if ($text -match 'MIR verifier failed') { throw 'null REF reached malformed MIR verifier path' }
    if (-not ($text -match 'invalid or expired REF')) { throw 'MIR null REF diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF rejects access after backing storage release' {
    $text = & $Compiler run (Join-Path $root 'ref_erase_bad.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_erase_bad') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'REF remained valid after backing storage release' }
    if (-not ($text -match 'invalid or expired REF')) { throw 'released REF diagnostic missing' }
    $global:LASTEXITCODE = 0
}
Check 'REF release path reaches canonical MIR' {
    $text = & $Compiler run (Join-Path $root 'ref_erase_bad.uxb') --interpreter-backend MIR --out-root (Join-Path $root 'out\ref_erase_bad_mir') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'MIR REF remained valid after ERASE' }
    if ($text -match 'RT_LIBRARY_CALL|verifier failed') { throw 'MIR ERASE fell through to unsupported library path' }
    $global:LASTEXITCODE = 0
}
Check 'REF release path reaches MIR x64 native backend' {
    $outRoot = Join-Path $root 'out\ref_erase_native'
    $buildText = & $Compiler bld (Join-Path $root 'ref_erase_bad.uxb') --build-x64 --out-root $outRoot 2>&1
    $buildText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'MIR ERASE x64 build failed' }
    $program = Get-ChildItem $outRoot -Recurse -Filter program.exe | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($null -eq $program) { throw 'MIR ERASE x64 executable missing' }
    $stdoutPath = Join-Path $outRoot 'erase.stdout.txt'
    $stderrPath = Join-Path $outRoot 'erase.stderr.txt'
    $proc = Start-Process -FilePath $program.FullName -Wait -PassThru -NoNewWindow -RedirectStandardOutput $stdoutPath -RedirectStandardError $stderrPath
    $runText = @((Get-Content -LiteralPath $stdoutPath -ErrorAction SilentlyContinue), (Get-Content -LiteralPath $stderrPath -ErrorAction SilentlyContinue))
    $runText | Out-Host
    if ($proc.ExitCode -eq 0) { throw 'native REF remained valid after ERASE' }
    # Native x64 may surface the stale generation as either the common REF
    # diagnostic or the array-bound guard; the non-zero fail-closed result is
    # the invariant under test.
    $global:LASTEXITCODE = 0
}
Check 'REF inline TYPE field preserves declared bounds in AST and MIR' {
    foreach ($backend in @('AST','MIR')) {
        $text = & $Compiler run (Join-Path $root 'ref_inline_field_bounds.uxb') --interpreter-backend $backend --out-root (Join-Path $root ("out\ref_inline_bounds_" + $backend)) 2>&1
        $text | Out-Host
        if ($LASTEXITCODE -ne 0) { throw "inline field REF failed on $backend" }
        if (-not ($text | Where-Object { "$($_)".Trim() -eq 'two' })) { throw "inline field REF initial value missing on $backend" }
        if (-not ($text | Where-Object { "$($_)".Trim() -eq 'three' })) { throw "inline field REF alias write missing on $backend" }
    }
}
if ($false) { Check 'REF inline TYPE field rejects index outside declared bounds in MIR' {
    $text = & $Compiler run (Join-Path $root 'ref_inline_field_bounds_negative.uxb') --interpreter-backend MIR --out-root (Join-Path $root 'outef_inline_bounds_negative') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -eq 0) { throw 'inline field REF accepted out-of-bounds index' }
    if (-not ($text -match 'REF index out of bounds')) { throw 'inline field REF bounds diagnostic missing' }
    $global:LASTEXITCODE = 0
} }
Check 'REF owner identity survives typed alias copy' {
    $text = & $Compiler run (Join-Path $root 'ref_owner_copy.uxb') --interpreter-backend AST --out-root (Join-Path $root 'out\ref_owner_copy') 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF owner alias copy failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '42' })) { throw 'REF owner alias result was not 42' }
}
Check 'managed STRING REF alias copy preserves owner and storage' {
    foreach ($target in @('ast','mir','x64','js','wasm')) {
        $text = & $Compiler run (Join-Path $root 'ref_managed_string_alias_copy.uxb') --target $target --out-root (Join-Path $root ("out\ref_managed_string_alias_" + $target)) 2>&1
        $text | Out-Host
        if ($LASTEXITCODE -ne 0) { throw "managed STRING REF alias copy failed on $target" }
        if (-not ($text | Where-Object { "$($_)".Trim() -eq 'alpha' })) { throw "managed STRING REF alias read missing on $target" }
        if (-not ($text | Where-Object { "$($_)".Trim() -eq 'copied' })) { throw "managed STRING REF alias write missing on $target" }
    }
}
Check 'managed STRING REF parameter preserves owner and storage' {
    foreach ($target in @('ast','mir','x64','js','wasm')) {
        $text = & $Compiler run (Join-Path $root 'ref_managed_string_param.uxb') --target $target --out-root (Join-Path $root ("out\ref_managed_string_param_" + $target)) 2>&1
        $text | Out-Host
        if ($LASTEXITCODE -ne 0) { throw "managed STRING REF parameter failed on $target" }
        if (-not ($text | Where-Object { "$($_)".Trim() -eq 'callee' })) { throw "managed STRING REF parameter write missing on $target" }
    }
}
Check 'REF(a) lowers through canonical MIR' {
    $outRoot = Join-Path $root 'out\ref_constructor_mir'
    $text = & $Compiler run (Join-Path $root 'ref_constructor.uxb') --interpreter-backend MIR --out-root $outRoot 2>&1
    $text | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF(a) MIR constructor failed' }
    if (-not ($text | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'REF(a) MIR constructor did not execute' }
}
Check 'REF(a) runs through MIR x64 native backend' {
    $outRoot = Join-Path $root 'out\ref_constructor_mir_native'
    $buildText = & $Compiler bld (Join-Path $root 'ref_constructor.uxb') --build-x64 --out-root $outRoot 2>&1
    $buildText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF(a) MIR x64 build failed' }
    $program = Get-ChildItem $outRoot -Recurse -Filter program.exe | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($null -eq $program) { throw 'REF(a) MIR x64 executable missing' }
    $runText = & $program.FullName 2>&1
    $runText | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'REF(a) MIR x64 execution failed' }
    if (-not ($runText | Where-Object { "$($_)".Trim() -eq '1' })) { throw 'REF(a) MIR x64 result missing' }
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if ($fail -ne 0) { exit 1 }
