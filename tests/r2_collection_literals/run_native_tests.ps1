param([string]$Compiler = '.\bin\uxb.exe')
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$workspace = Resolve-Path (Join-Path $root '..\..')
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
  $runId = 'r2_collection_' + $c.Name.ToLowerInvariant() + '_native'
  $exe = Join-Path $workspace ("build\{0}\exe\x64_build\program.exe" -f $runId)
  if(Test-Path $exe) { Remove-Item $exe -Force }
  & $Compiler bld (Join-Path $root $c.File) --quiet --run-id $runId 2>&1 | Out-Null
  $code = $LASTEXITCODE
  if($code -eq 0 -and (Test-Path $exe)) {
    $text = ((& $exe 2>&1 | Out-String) -replace "`r`n", "`n")
    if($LASTEXITCODE -eq 0 -and $text -match [regex]::Escape($c.Expected)) { $pass++; Write-Host "PASS native $($c.Name)" }
    else { $fail++; Write-Host "FAIL native $($c.Name) output=$($text.Trim())" }
  } else { $fail++; Write-Host "FAIL native $($c.Name) build=$code" }
}
Write-Host "Toplam: $($pass + $fail) PASS: $pass FAIL: $fail"
if($fail -ne 0) { exit 1 }
