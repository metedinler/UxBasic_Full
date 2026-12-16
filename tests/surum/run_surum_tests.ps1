[CmdletBinding()]
param([string]$Uxb = ".\bin\uxb.exe")
# S-770: surum numarasi tek kaynaktan gelir (YAPAY_ZEKA_KURALLARI.md §6). Denetimler:
#   olumlu: src/common/uxb_version.fbs MAJOR.MINOR.PATCH = UXB_VERSION_TEXT = VERSION.json "surum"
#           = gecmis[] son kaydi = `uxb --version` ("uXBasic <surum>"); gecmis surumleri benzersiz ve artan.
#   olumsuz: denetleyici bozuk bir VERSION.json kopyasini (surum farkli / SemVer disi / azalan gecmis) reddeder.
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
if (-not [IO.Path]::IsPathRooted($Uxb)) { $Uxb = (Resolve-Path (Join-Path $repo $Uxb)).Path }
$pass = 0; $fail = 0
function Sonuc([string]$ad, [bool]$ok, [string]$not = '') {
    if ($ok) { $script:pass++; Write-Host "PASS $ad" -ForegroundColor Green } else { $script:fail++; Write-Host "FAIL $ad $not" -ForegroundColor Red }
}
function Get-SemVer([string]$s) { if ($s -match '^(\d+)\.(\d+)\.(\d+)$') { return [version]"$($Matches[1]).$($Matches[2]).$($Matches[3])" } return $null }
function Test-VersionJson($j, [string]$kaynak) {
    $hatalar = @()
    if (-not (Get-SemVer $j.surum)) { $hatalar += "surum SemVer degil: $($j.surum)" }
    if ($j.surum -ne $kaynak) { $hatalar += "surum ($($j.surum)) kaynakla ($kaynak) ayni degil" }
    $g = @($j.gecmis)
    if ($g.Count -eq 0) { $hatalar += 'gecmis bos' }
    elseif ($g[-1].surum -ne $j.surum) { $hatalar += "gecmis son kaydi ($($g[-1].surum)) surumle ayni degil" }
    $onceki = $null; $gorulen = @{}
    foreach ($k in $g) {
        $v = Get-SemVer $k.surum
        if (-not $v) { $hatalar += "gecmiste SemVer disi: $($k.surum)"; continue }
        if ($gorulen.ContainsKey($k.surum)) { $hatalar += "gecmiste tekrar: $($k.surum)" }
        $gorulen[$k.surum] = 1
        if ($onceki -and $v -le $onceki) { $hatalar += "gecmis artan degil: $($k.surum)" }
        $onceki = $v
        foreach ($alan in 'tarih', 'ajan', 'ozet') { if (-not $k.$alan) { $hatalar += "gecmis $($k.surum) '$alan' bos" } }
    }
    return $hatalar
}

$fbs = Get-Content (Join-Path $repo 'src\common\uxb_version.fbs') -Raw
$maj = [regex]::Match($fbs, 'UXB_VERSION_MAJOR As Integer = (\d+)').Groups[1].Value
$min = [regex]::Match($fbs, 'UXB_VERSION_MINOR As Integer = (\d+)').Groups[1].Value
$pat = [regex]::Match($fbs, 'UXB_VERSION_PATCH As Integer = (\d+)').Groups[1].Value
$txt = [regex]::Match($fbs, 'UXB_VERSION_TEXT As String = "([^"]+)"').Groups[1].Value
Sonuc 'kaynak_ic_tutarlilik' ("$maj.$min.$pat" -eq $txt -and $txt -ne '') "MAJOR.MINOR.PATCH=$maj.$min.$pat TEXT=$txt"

$j = Get-Content (Join-Path $repo 'VERSION.json') -Raw | ConvertFrom-Json
$h = Test-VersionJson $j $txt
Sonuc 'version_json' ($h.Count -eq 0) ($h -join '; ')

$o = (& $Uxb --version 2>&1 | Out-String).Trim()
Sonuc 'uxb_version_ciktisi' ($o -eq "uXBasic $txt" -and $LASTEXITCODE -eq 0) "gelen='$o' rc=$LASTEXITCODE"

# olumsuz: denetleyici bozuk kopyalari reddetmeli
$bozuk1 = $j | ConvertTo-Json -Depth 6 | ConvertFrom-Json; $bozuk1.surum = '9.9.9'
Sonuc 'olumsuz_surum_farkli' ((Test-VersionJson $bozuk1 $txt).Count -gt 0)
$bozuk2 = $j | ConvertTo-Json -Depth 6 | ConvertFrom-Json; $bozuk2.surum = 'v1-beta'
Sonuc 'olumsuz_semver_disi' ((Test-VersionJson $bozuk2 'v1-beta').Count -gt 0)
$bozuk3 = $j | ConvertTo-Json -Depth 6 | ConvertFrom-Json
$bozuk3.gecmis = @(@{ surum = $txt; tarih = 'x'; ajan = 'x'; ozet = 'x' }, @{ surum = '0.0.1'; tarih = 'x'; ajan = 'x'; ozet = 'x' })
$bozuk3.surum = '0.0.1'
Sonuc 'olumsuz_azalan_gecmis' ((Test-VersionJson $bozuk3 '0.0.1').Count -gt 0)

"Toplam: $($pass+$fail)   PASS: $pass   FAIL: $fail"
if ($fail -eq 0) { exit 0 } else { exit 1 }
