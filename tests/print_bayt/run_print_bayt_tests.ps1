<#
.SYNOPSIS
S-776: PRINT'in ham bayt sozlesmesi. print_bayt.uxb AST, MIR, native x64, JS ve WASM'de kosulur; stdout BAYT olarak okunur (CR silinmez) ve expected\print_bayt.<platform>.hex ile karsilastirilir. Kural: metnin icindeki baytlar oldugu gibi, PRINT'in kendi satir sonu platform satir sonu (Windows CRLF).
#>
param(
    [string]$Uxb = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe'),
    [string]$Motorlar = 'ast,mir,x64,js,wasm'
)
$ErrorActionPreference = 'Continue'
$Uxb = (Resolve-Path $Uxb).Path
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$src = Join-Path $PSScriptRoot 'print_bayt.uxb'
$platform = if ($IsWindows) { 'windows' } else { 'unix' }
$expected = ((Get-Content (Join-Path $PSScriptRoot "expected\print_bayt.$platform.hex") -Raw) -replace '\s+', ' ').Trim()
$node = (Get-Command node -ErrorAction SilentlyContinue).Source
$wat2wasm = Join-Path $root 'tools\wabt\bin\wat2wasm.exe'
$work = Join-Path ([IO.Path]::GetTempPath()) ('uxb_print_bayt_' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null

function Get-StdoutHex([string]$exe, [string[]]$argList, [string]$cwd) {
    $psi = [Diagnostics.ProcessStartInfo]::new($exe)
    foreach ($a in $argList) { $psi.ArgumentList.Add($a) }
    $psi.WorkingDirectory = $cwd
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.UseShellExecute = $false
    $p = [Diagnostics.Process]::Start($psi)
    $ms = [IO.MemoryStream]::new()
    $errTask = $p.StandardError.ReadToEndAsync()
    $p.StandardOutput.BaseStream.CopyTo($ms)
    $p.WaitForExit()
    $null = $errTask.Result
    return [pscustomobject]@{ rc = $p.ExitCode; hex = (($ms.ToArray() | ForEach-Object { '{0:X2}' -f $_ }) -join ' ') }
}

$pass = 0; $fail = 0
try {
    foreach ($m in @($Motorlar -split ',' | ForEach-Object { $_.Trim().ToLowerInvariant() } | Where-Object { $_ })) {
        $r = $null
        switch ($m) {
            'ast' { $r = Get-StdoutHex $Uxb @('run', $src, '-q', '--run-id', 'print_bayt') $root }
            'mir' { $r = Get-StdoutHex $Uxb @('run', $src, '-e', 'mir', '-q', '--run-id', 'print_bayt') $root }
            'x64' {
                $exe = Join-Path $work 'x64\print_bayt.exe'
                & $Uxb bld $src -o $exe -q --run-id print_bayt 2>&1 | Out-Null
                if (Test-Path $exe) { $r = Get-StdoutHex $exe @() (Split-Path $exe) }
            }
            'js' {
                $js = Join-Path $work 'p.js'
                & $Uxb jsw $src --js-out $js -q 2>&1 | Out-Null
                if ($node -and (Test-Path $js)) { $r = Get-StdoutHex $node @($js) $work }
            }
            'wasm' {
                $wd = Join-Path $work 'wasm'
                & $Uxb wat $src --emit-wasm --wasm-out (Join-Path $wd 'p.wasm') --wat-out (Join-Path $wd 'p.wat') "--wat2wasm=$wat2wasm" -q 2>&1 | Out-Null
                if ($node -and (Test-Path (Join-Path $wd 'run_wasm.js'))) { $r = Get-StdoutHex $node @('run_wasm.js') $wd }
            }
        }
        if ($null -eq $r) { $fail++; "FAIL $m (derlenemedi/kosulamadi)"; continue }
        if ($r.rc -eq 0 -and $r.hex -eq $expected) { $pass++; "PASS $m" }
        else { $fail++; "FAIL $m (rc=$($r.rc))"; "  beklenen: $expected"; "  gelen   : $($r.hex)" }
    }
}
finally {
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
"Toplam: {0}   PASS: {1}   FAIL: {2}" -f ($pass + $fail), $pass, $fail
if ($fail -gt 0) { exit 1 }
