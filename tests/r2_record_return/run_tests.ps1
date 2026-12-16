param([string]$Compiler = (Join-Path $PSScriptRoot '..\..\build\compiler\uxb_x64.new.exe'))
$ErrorActionPreference = 'Stop'
$positive = Join-Path $PSScriptRoot 'dim_initializer.uxb'
$negative = Join-Path $PSScriptRoot 'negative_conditional.uxb'
$negativeByRef = Join-Path $PSScriptRoot 'negative_byref_temporary.uxb'
$nestedTypeArray = Join-Path $PSScriptRoot 'nested_type_array_field.uxb'
$nestedType2D = Join-Path $PSScriptRoot 'nested_type_2d_field.uxb'
$nestedArrayDefault = Join-Path $PSScriptRoot 'negative_nested_array_field.uxb'
$pass = 0; $fail = 0
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $positive --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^3 4$') { $pass++; Write-Host "PASS DIM record initializer $engine" } else { $fail++; Write-Host "FAIL DIM record initializer $engine`n$out" }
}
$out = (& $Compiler run $negative --interpreter-backend MIR 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0 -and $out -match 'S-227|record|type|semantic') { $pass++; Write-Host 'PASS incompatible record assignment rejects' } else { $fail++; Write-Host "FAIL incompatible record assignment`n$out" }
$out = (& $Compiler run $negativeByRef --interpreter-backend MIR 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0 -and $out -match 'S-227|BYREF|adreslenebilir|semantic') { $pass++; Write-Host 'PASS BYREF temporary record rejects' } else { $fail++; Write-Host "FAIL BYREF temporary record`n$out" }
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $nestedTypeArray --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^9 12$') { $pass++; Write-Host "PASS nested TYPE array record-return $engine" } else { $fail++; Write-Host "FAIL nested TYPE array record-return $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $nestedTypeArray --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^9 12$') { $pass++; Write-Host "PASS nested TYPE array record-return $target" } else { $fail++; Write-Host "FAIL nested TYPE array record-return $target`n$out" }
}
$out = (& $Compiler run $nestedArrayDefault --interpreter-backend MIR 2>&1) -join "`n"
if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^0$') { $pass++; Write-Host 'PASS nested TYPE array default initialization' } else { $fail++; Write-Host "FAIL nested TYPE array default initialization`n$out" }
$out = (& $Compiler run $nestedType2D --interpreter-backend MIR 2>&1) -join "`n"
if ($LASTEXITCODE -ne 0 -and $out -match 'S-229|çok boyut|multidim|semantic') { $pass++; Write-Host 'PASS nested TYPE multidimensional array remains fail-closed' } else { $fail++; Write-Host "FAIL nested TYPE multidimensional array fail-closed`n$out" }
$conditional = Join-Path $PSScriptRoot 'conditional_field.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $conditional --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^ok$') { $pass++; Write-Host "PASS record-return IF field $engine" } else { $fail++; Write-Host "FAIL record-return IF field $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $conditional --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^ok$') { $pass++; Write-Host "PASS record-return IF field $target" } else { $fail++; Write-Host "FAIL record-return IF field $target`n$out" }
}
$chainCase = Join-Path $PSScriptRoot 'chain_return.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $chainCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^chain 52$') { $pass++; Write-Host "PASS chained record return $engine" } else { $fail++; Write-Host "FAIL chained record return $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $chainCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^chain 52$') { $pass++; Write-Host "PASS chained record return $target" } else { $fail++; Write-Host "FAIL chained record return $target`n$out" }
}
$argumentCase = Join-Path $PSScriptRoot 'argument_nested.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $argumentCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^arg 41$') { $pass++; Write-Host "PASS record-return aggregate argument $engine" } else { $fail++; Write-Host "FAIL record-return aggregate argument $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $argumentCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^arg 41$') { $pass++; Write-Host "PASS record-return aggregate argument $target" } else { $fail++; Write-Host "FAIL record-return aggregate argument $target`n$out" }
}
$repeatCase = Join-Path $PSScriptRoot 'repeat_nested.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $repeatCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^first 1 / second 2$') { $pass++; Write-Host "PASS repeated nested record return $engine" } else { $fail++; Write-Host "FAIL repeated nested record return $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $repeatCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^first 1 / second 2$') { $pass++; Write-Host "PASS repeated nested record return $target" } else { $fail++; Write-Host "FAIL repeated nested record return $target`n$out" }
}
$nestedCase = Join-Path $PSScriptRoot 'nested_string.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $nestedCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^deep 31$') { $pass++; Write-Host "PASS nested STRING record return $engine" } else { $fail++; Write-Host "FAIL nested STRING record return $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $nestedCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^deep 31$') { $pass++; Write-Host "PASS nested STRING record return $target" } else { $fail++; Write-Host "FAIL nested STRING record return $target`n$out" }
}
$finallyThrowCase = Join-Path $PSScriptRoot 'finally_throw_catch.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $finallyThrowCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?s)body\s+caught-finally' -and $out -notmatch '(?m)^bad$') { $pass++; Write-Host "PASS record-return FINALLY THROW/CATCH $engine" } else { $fail++; Write-Host "FAIL record-return FINALLY THROW/CATCH $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $finallyThrowCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?s)body\s+caught-finally' -and $out -notmatch '(?m)^bad$') { $pass++; Write-Host "PASS record-return FINALLY THROW/CATCH $target" } else { $fail++; Write-Host "FAIL record-return FINALLY THROW/CATCH $target`n$out" }
}
$finallyCase = Join-Path $PSScriptRoot 'finally_return.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $finallyCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?s)body\s+finally\s+12') { $pass++; Write-Host "PASS record-return FINALLY $engine" } else { $fail++; Write-Host "FAIL record-return FINALLY $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $finallyCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?s)body\s+finally\s+12') { $pass++; Write-Host "PASS record-return FINALLY $target" } else { $fail++; Write-Host "FAIL record-return FINALLY $target`n$out" }
}
$throwCase = Join-Path $PSScriptRoot 'throw_catch.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $throwCase --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^caught$' -and $out -notmatch '(?m)^bad$') { $pass++; Write-Host "PASS record-return THROW/CATCH $engine" } else { $fail++; Write-Host "FAIL record-return THROW/CATCH $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $throwCase --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^caught$' -and $out -notmatch '(?m)^bad$') { $pass++; Write-Host "PASS record-return THROW/CATCH $target" } else { $fail++; Write-Host "FAIL record-return THROW/CATCH $target`n$out" }
}
$array = Join-Path $PSScriptRoot 'array_element_assign.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $array --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^7 8$') { $pass++; Write-Host "PASS TYPE array element record assignment $engine" } else { $fail++; Write-Host "FAIL TYPE array element record assignment $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $array --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^7 8$') { $pass++; Write-Host "PASS TYPE array element record assignment $target" } else { $fail++; Write-Host "FAIL TYPE array element record assignment $target`n$out" }
}
$arrayField = Join-Path $PSScriptRoot 'nested_array_field.uxb'
foreach ($engine in @('AST','MIR')) {
    $out = (& $Compiler run $arrayField --interpreter-backend $engine 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^6 7 array$') { $pass++; Write-Host "PASS record-return fixed array field $engine" } else { $fail++; Write-Host "FAIL record-return fixed array field $engine`n$out" }
}
foreach ($target in @('JS','WAT')) {
    $out = (& $Compiler run $arrayField --target $target 2>&1) -join "`n"
    if ($LASTEXITCODE -eq 0 -and $out -match '(?m)^6 7 array$') { $pass++; Write-Host "PASS record-return fixed array field $target" } else { $fail++; Write-Host "FAIL record-return fixed array field $target`n$out" }
}
Write-Host "TOTAL PASS=$pass FAIL=$fail"
if ($fail -ne 0) { exit 1 }
