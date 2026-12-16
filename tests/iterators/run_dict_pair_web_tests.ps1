[CmdletBinding()]
param([string]$Uxb = (Join-Path $PSScriptRoot '..\..\build\compiler\uxb_x64.new.exe'))

$ErrorActionPreference = 'Stop'
$w2w = (Resolve-Path (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'tools\wabt\bin\wat2wasm.exe')).Path
$node = (Get-Command node).Source
$positive = Join-Path $PSScriptRoot 'dict_each.uxb'
$negative = Join-Path $PSScriptRoot 'dict_each_pair_negative.uxb'
$out = Join-Path $PSScriptRoot ('out\dict_pair_web_' + [Guid]::NewGuid().ToString('N').Substring(0, 8))
$pass = 0; $fail = 0
function Check([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name" }
    else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}
try {
    New-Item -ItemType Directory -Force $out | Out-Null
    $js = Join-Path $out 'js'
    New-Item -ItemType Directory -Force $js | Out-Null
    & $Uxb jsw $positive --js-out (Join-Path $js 'p.js') --out-root $js *> (Join-Path $out 'js.log')
    $jsText = if (Test-Path (Join-Path $js 'p.js')) { (& $node (Join-Path $js 'p.js') 2>&1) -join "`n" } else { '' }
    Check 'DICT pair JS' ($LASTEXITCODE -eq 0 -and $jsText -match '(?m)^a=1\s*$' -and $jsText -match '(?m)^b=2\s*$') $jsText

    $wat = Join-Path $out 'wasm'
    New-Item -ItemType Directory -Force $wat | Out-Null
    & $Uxb wat $positive --emit-wasm --wat-out (Join-Path $wat 'p.wat') --wasm-out (Join-Path $wat 'p.wasm') --wat2wasm $w2w --out-root $wat *> (Join-Path $out 'wasm.log')
    $wasmText = if (Test-Path (Join-Path $wat 'run_wasm.js')) { (& $node (Join-Path $wat 'run_wasm.js') 2>&1) -join "`n" } else { '' }
    Check 'DICT pair WASM' ($LASTEXITCODE -eq 0 -and $wasmText -match '(?m)^a=1\s*$' -and $wasmText -match '(?m)^b=2\s*$') $wasmText

    $old = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    $negText = (& $Uxb run $negative 2>&1) -join "`n"
    $negExit = $LASTEXITCODE
    $ErrorActionPreference = $old
    Check 'DICT pair invalid binding-count negative' ($negExit -ne 0 -and ($negText -match 'binding|variable|DICT|EACH|syntax|semantic')) $negText
}
finally { if (Test-Path $out) { Remove-Item $out -Recurse -Force -ErrorAction SilentlyContinue } }
Write-Output "TOTAL PASS=$pass FAIL=$fail"
if ($fail -ne 0) { exit 1 }
