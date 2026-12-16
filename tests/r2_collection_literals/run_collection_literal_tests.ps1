param([string]$Compiler = (Join-Path $PSScriptRoot '../../bin/uxb.exe'))
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$compiler = (Resolve-Path $Compiler).Path
$cases = @(
  @{ Name='LIST'; File='list_literal_basic.uxb'; Expected=@('3','20','3','20') },
  @{ Name='DICT'; File='dict_literal_basic.uxb'; Expected=@('2','20') },
  @{ Name='SET'; File='set_literal_basic.uxb'; Expected=@('2','-1') },
  @{ Name='ELEMENT_COPY'; File='collection_element_copy.uxb'; Expected=@('10','99') },
  @{ Name='DICT_ELEMENT_COPY'; File='dict_element_copy.uxb'; Expected=@('10','99') },
  @{ Name='NESTED_DICT_LIST'; File='nested_dict_list_read.uxb'; Expected=@('20') },
  @{ Name='TYPED_PARAM_READ'; File='typed_collection_param_read.uxb'; Expected=@('20') },
  @{ Name='TYPED_DICT_PARAM_READ'; File='typed_dict_param_read.uxb'; Expected=@('20') },
  @{ Name='TYPED_COLLECTION_PARAM_MUTATION'; File='typed_collection_param_mutation.uxb'; Expected=@('77','88') }
  @{ Name='ASSIGNMENT_ALIAS'; File='collection_assignment_copy.uxb'; Expected=@('2','2','2','2') }
)
$negative = @('neg_list_literal_missing_bracket.uxb','neg_dict_literal_missing_colon.uxb','neg_set_literal_missing_brace.uxb','neg_dict_literal_duplicate_key.uxb','neg_collection_clone_unsupported.uxb')
$pass = 0; $fail = 0
foreach($c in $cases) {
  $src = Join-Path $PSScriptRoot $c.File
  foreach($engine in @('AST','MIR')) {
    $lines = @(& $compiler run $src '--interpreter-backend' $engine 2>&1)
    $code = $LASTEXITCODE
    $actual = @($lines | Where-Object { $_ -notmatch '^INFO:' -and $_.Trim() -ne '' -and $_ -notmatch '^\[ERROR\]' } | ForEach-Object { $_.ToString().Trim() })
    if($code -eq 0 -and (@($actual) -join '|') -eq (@($c.Expected) -join '|')) { $pass++; Write-Host "PASS $($c.Name) $engine" } else { $fail++; Write-Host "FAIL $($c.Name) $engine expected=$($c.Expected -join ',') actual=$($actual -join ',')" }
  }
  $js = Join-Path $root ("build/r2_collection_" + $c.Name.ToLowerInvariant() + '.js')
  $lines = @(& $compiler jsw (Join-Path $PSScriptRoot $c.File) '--out' $js 2>&1)
  if($LASTEXITCODE -eq 0) {
    $run = @(& node $js 2>&1)
    $actual = @($run | Where-Object { $_.Trim() -ne '' -and $_ -notmatch '^INFO:' } | ForEach-Object { $_.ToString().Trim() })
    if($LASTEXITCODE -eq 0 -and (@($actual) -join '|') -eq (@($c.Expected) -join '|')) { $pass++; Write-Host "PASS $($c.Name) JS" } else { $fail++; Write-Host "FAIL $($c.Name) JS" }
  } else { $fail++; Write-Host "FAIL $($c.Name) JS compile" }
}
foreach($file in $negative) {
  $lines = @(& $compiler run (Join-Path $PSScriptRoot $file) '--interpreter-backend' AST 2>&1)
  if($LASTEXITCODE -ne 0) { $pass++; Write-Host "PASS NEG $file" } else { $fail++; Write-Host "FAIL NEG $file accepted" }
}
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if($fail -ne 0) { exit 1 }
