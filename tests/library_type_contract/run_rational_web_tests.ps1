param([Alias('Uxb')][string]$Compiler = 'bin/uxb.exe')
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$compilerPath = (Resolve-Path (Join-Path $root $Compiler)).Path
$node = (Get-Command node -ErrorAction Stop).Source
$outDir = Join-Path $root 'tmp/rational_web'
[void](New-Item -ItemType Directory -Force $outDir)
$results = @()
foreach ($case in @(
    @{name='positive'; source='rational_mir_ops_value.uxb'; expected="2/1`n24/1`n3/2"; nodeCode=0},
    @{name='zero_den'; source='rational_constructor_zero_den.uxb'; expected='RATIONAL.FROM_PAIR divide by zero'; nodeCode=1}
)) {
    $js = Join-Path $outDir ($case.name + '.js')
    $gen = @(& $compilerPath jsw (Join-Path $PSScriptRoot $case.source) --out $js 2>&1 | ForEach-Object { "$_" })
    $genCode = $LASTEXITCODE
    $nodeOut = @(& $node $js 2>&1 | ForEach-Object { "$_" })
    $nodeCode = $LASTEXITCODE
    $clean = (($nodeOut | Where-Object { $_ -notmatch '^INFO:' -and $_.Trim() -ne '' }) -join "`n").Trim()
    $ok = if ($case.nodeCode -eq 0) { $genCode -eq 0 -and $nodeCode -eq 0 -and $clean -eq $case.expected } else { $genCode -eq 0 -and $nodeCode -eq $case.nodeCode -and $clean.Contains($case.expected) }
    $results += [pscustomobject]@{name=$case.name; passed=$ok; generator_exit=$genCode; node_exit=$nodeCode; output=$clean}
}
foreach ($r in $results) { $status = if($r.passed){'PASS'}else{'FAIL'}; Write-Host (('{0} {1}' -f $status, $r.name)); if(-not $r.passed){Write-Host $r.output} }
$failed = @($results | Where-Object {-not $_.passed}).Count
Write-Host "Toplam: $($results.Count) PASS: $($results.Count-$failed) FAIL: $failed"
if ($failed -gt 0) { exit 1 }
