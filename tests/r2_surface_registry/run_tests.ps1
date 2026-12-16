$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$registry = Get-Content -Raw (Join-Path $root 'src/surface/uxb_surface_registry.fbs')
$gate = Get-Content -Raw (Join-Path $root 'src/parser/parser/parser_surface_coverage_gate.fbs')
$passed = 0; $failed = 0
function Check([string]$name, [bool]$ok, [string]$detail='') {
    if ($ok) { Write-Host "PASS $name"; $script:passed++ }
    else { Write-Host "FAIL $name $detail"; $script:failed++ }
}
function Region([string]$text, [string]$start, [string]$next) {
    $a = $text.IndexOf($start)
    if ($a -lt 0) { throw "function not found: $start" }
    $b = $text.IndexOf($next, $a + $start.Length)
    if ($b -lt 0) { $b = $text.Length }
    return $text.Substring($a, $b - $a)
}
function CaseNames([string]$text) {
    $all = New-Object System.Collections.Generic.HashSet[string]([StringComparer]::OrdinalIgnoreCase)
    foreach ($line in ($text -split "`r?`n")) {
        if ($line -notmatch '^\s*Case\s+') { continue }
        foreach ($m in [regex]::Matches($line, '"([^"]+)"')) { [void]$all.Add($m.Groups[1].Value.ToUpperInvariant()) }
    }
    return $all
}
$known = CaseNames (Region $registry 'Function UXBSurfaceKnown' 'Function UXBSurfaceGroup')
$group = CaseNames (Region $registry 'Function UXBSurfaceGroup' 'Function UXBSurfaceKind')
$kind = CaseNames (Region $registry 'Function UXBSurfaceKind' 'Function UXBSurfaceKnownCount')
$parser = New-Object System.Collections.Generic.HashSet[string]([StringComparer]::OrdinalIgnoreCase)
foreach ($m in [regex]::Matches($gate, 'Case\s+\d+\s*:\s*Return\s+"([^"]+)"')) { [void]$parser.Add($m.Groups[1].Value.ToUpperInvariant()) }
$missingKnown = @($parser | Where-Object { -not $known.Contains($_) })
$missingGroup = @($parser | Where-Object { -not $group.Contains($_) })
$missingKind = @($parser | Where-Object { -not $kind.Contains($_) })
Check 'parser surfaces are known' ($missingKnown.Count -eq 0) (($missingKnown -join ', '))
Check 'parser surfaces have groups' ($missingGroup.Count -eq 0) (($missingGroup -join ', '))
Check 'parser surfaces have kinds' ($missingKind.Count -eq 0) (($missingKind -join ', '))
Check 'registry count is nonzero' ($known.Count -gt 0) "known=$($known.Count)"
Write-Host "Toplam: $($passed + $failed) PASS: $passed FAIL: $failed"
if ($failed -ne 0) { exit 1 }
