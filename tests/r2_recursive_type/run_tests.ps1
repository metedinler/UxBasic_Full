param(
    [string]$Uxb = '',
    [string]$Compiler = (Join-Path $PSScriptRoot '..\..\build\compiler\uxb_x64.new.exe')
)
if ($Uxb) { $Compiler = $Uxb }
$passed = 0; $failed = 0
function Check([string]$name, [bool]$ok, [string]$detail='') {
    if ($ok) { Write-Host "PASS $name"; $script:passed++ }
    else { Write-Host "FAIL $name $detail"; $script:failed++ }
}
$depthCases = @(
    @{ Depth = 9; Source = 'deep_type_9.uxb'; Expected = 41 },
    @{ Depth = 33; Source = 'deep_type_33.uxb'; Expected = 33 },
    @{ Depth = 65; Source = 'deep_type_65.uxb'; Expected = 65 }
)
foreach ($case in $depthCases) {
    $src = Join-Path $PSScriptRoot $case.Source
    foreach ($target in @('ast','mir','x64')) {
        $text = (& $Compiler run $src --target $target 2>&1 | Out-String)
        $expected = "(?m)^$($case.Expected)\s*$"
        Check "finite TYPE depth $($case.Depth) $target" ($LASTEXITCODE -eq 0 -and $text -match $expected) $text
    }
}
$stringSrc = Join-Path $PSScriptRoot 'deep_type_string_65.uxb'
foreach ($target in @('ast','mir','x64')) {
    $text = (& $Compiler run $stringSrc --target $target 2>&1 | Out-String)
    Check "finite TYPE depth 65 managed STRING copy $target" ($LASTEXITCODE -eq 0 -and $text -match '(?m)^deep-65\s*$') $text
}
$jsonSrc = Join-Path $PSScriptRoot 'json_provider_probe.uxb'
foreach ($target in @('ast','mir','x64')) {
    $text = (& $Compiler run $jsonSrc --target $target 2>&1 | Out-String)
    Check "uxjson provider parse/write $target" ($LASTEXITCODE -eq 0 -and $text -match '(?m)^deep-65\s*$' -and $text -match '(?m)^65\s*$' -and $text -match '\{"name":"deep-65","n":65\}') $text
}
$cleanupSrc = Join-Path $PSScriptRoot 'deep_type_cleanup_65.uxb'
foreach ($target in @('ast','mir','x64')) {
    $text = (& $Compiler run $cleanupSrc --target $target 2>&1 | Out-String)
    Check "finite TYPE depth 65 routine-scope STRING cleanup $target" ($LASTEXITCODE -eq 0 -and $text -match '(?m)^deep\s*$') $text
}
$neg = (& $Compiler run (Join-Path $PSScriptRoot 'negative_recursive_by_value.uxb') --target ast 2>&1 | Out-String)
Check 'direct recursive by-value TYPE rejected' ($LASTEXITCODE -ne 0 -and $neg -match '(?i)recursive|cycle|layout|TYPE') $neg
Write-Host "Toplam: $($passed + $failed) PASS: $passed FAIL: $failed"
if ($failed -ne 0) { exit 1 }
exit 0
