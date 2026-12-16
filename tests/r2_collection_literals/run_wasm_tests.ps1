param([string]$Compiler = '.\bin\uxb.exe')
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$wabt = Resolve-Path (Join-Path $root '..\..\tools\wabt\bin\wat2wasm.exe')
$cases = @(
  @{ Name='LIST'; File='list_literal_basic.uxb'; Expected='3' },
  @{ Name='DICT'; File='dict_literal_basic.uxb'; Expected='2' },
  @{ Name='SET'; File='set_literal_basic.uxb'; Expected='2' }
  @{ Name='ELEMENT_COPY'; File='collection_element_copy.uxb'; Expected='10' }
  @{ Name='DICT_ELEMENT_COPY'; File='dict_element_copy.uxb'; Expected='10' }
  @{ Name='NESTED_DICT_LIST'; File='nested_dict_list_read.uxb'; Expected='20' }
  @{ Name='TYPED_PARAM_READ'; File='typed_collection_param_read.uxb'; Expected='20' }
  @{ Name='TYPED_DICT_PARAM_READ'; File='typed_dict_param_read.uxb'; Expected='20' }
  @{ Name='TYPED_COLLECTION_PARAM_MUTATION'; File='typed_collection_param_mutation.uxb'; Expected="77`n88" }
  @{ Name='ASSIGNMENT_ALIAS'; File='collection_assignment_copy.uxb'; Expected="2`n2`n2`n2" }
)
$pass = 0; $fail = 0
foreach($c in $cases) {
  $dir = Join-Path ([IO.Path]::GetTempPath()) ('uxb_r2_collection_' + [guid]::NewGuid().ToString('N'))
  New-Item -ItemType Directory -Path $dir | Out-Null
  try {
    & $Compiler wat (Join-Path $root $c.File) --emit-wasm --wat-out (Join-Path $dir 'program.wat') --wasm-out (Join-Path $dir 'program.wasm') --wat2wasm $wabt --out-root $dir 2>&1 | Out-Null
    $code = $LASTEXITCODE; $runner = Join-Path $dir 'run_wasm.js'
    if($code -eq 0 -and (Test-Path $runner)) {
      $text = ((& node $runner 2>&1 | Out-String) -replace "`r`n", "`n")
      if($LASTEXITCODE -eq 0 -and $text -match [regex]::Escape($c.Expected)) { $pass++; Write-Host "PASS WASM $($c.Name)" }
      else { $fail++; Write-Host "FAIL WASM $($c.Name) output=$($text.Trim())" }
    } else { $fail++; Write-Host "FAIL WASM $($c.Name) build=$code" }
  } finally { Remove-Item -LiteralPath $dir -Recurse -Force -ErrorAction SilentlyContinue }
}
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if($fail -ne 0) { exit 1 }
