[CmdletBinding()]
param([string]$Uxb = ".\bin\uxb.exe")
<#
.SYNOPSIS
S-771 tek hata katalogu (i18n/hata_katalogu.csv) ve iki dilli ileti gosterimi testleri.
Olumlu: kaynaktaki her kodun katalog kaydi var; gomulu kodlar dosyada da var; TR/EN iletileri katalogdan,
ayrinti korunarak; --error-language-file ustune yuklenir; `uxb info` katalogu gosterir.
Olumsuz: bozuk katalog satiri yok sayilir; katalog dosyasi yokken gomulu yedek calisir; denetleyici bozuk katalogu reddeder;
taninmayan ileti "Isletim hatasi" diye ortulmez.
#>
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
if (-not [IO.Path]::IsPathRooted($Uxb)) { $Uxb = (Resolve-Path (Join-Path $repo $Uxb)).Path }
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$OutputEncoding = [Text.UTF8Encoding]::new($false)
$work = Join-Path ([IO.Path]::GetTempPath()) ("uxb_hata_katalogu_" + [Guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $work | Out-Null
$pass = 0; $fail = 0
function Sonuc([string]$ad, [bool]$ok, [string]$not = '') {
    if ($ok) { $script:pass++; Write-Host "PASS $ad" -ForegroundColor Green } else { $script:fail++; Write-Host "FAIL $ad  $not" -ForegroundColor Red }
}
function Invoke-Uxb([string[]]$argv) {
    $o = (& $Uxb @argv --out-root (Join-Path $work 'o') 2>&1 | Out-String)
    return [pscustomobject]@{ Exit = $LASTEXITCODE; Text = ($o -replace "`r", '') }
}
try {
    Set-Location $work
    [IO.File]::WriteAllText("$work\const.uxb", "CONST A = 3`nA = 4`nPRINT A`n")
    [IO.File]::WriteAllText("$work\tanimsiz.uxb", "PRINT tanimsizdegisken`n")

    # 1) kaynak <-> katalog
    $py = & python (Join-Path $repo 'tools\maintenance\uxb_hata_kodlari.py') --denetle 2>&1 | Out-String
    Sonuc 'katalog_kaynak_kapsami' ($LASTEXITCODE -eq 0) $py.Trim()

    # 2) gomulu kodlar dosyada da var (dosya tek kaynak; gomulu yalniz yedek)
    $fbs = Get-Content (Join-Path $repo 'src\common\error_system_adim45.fbs') -Raw
    $gomulu = [regex]::Matches($fbs, 'UXBErr45CatalogAdd "([^"]+)"') | ForEach-Object { $_.Groups[1].Value }
    $csvKod = Get-Content (Join-Path $repo 'i18n\hata_katalogu.csv') -Encoding utf8 | Where-Object { $_ -and $_ -notmatch '^\s*#' -and $_ -notmatch '^kod;' } | ForEach-Object { ($_ -split ';')[0].Trim() }
    $eksik = @($gomulu | Where-Object { $csvKod -notcontains $_ })
    Sonuc 'gomulu_kodlar_dosyada' ($gomulu.Count -gt 20 -and $eksik.Count -eq 0) ("eksik: " + ($eksik -join ','))

    # 3) TR: kodlu ileti katalogdan + ayrinti
    $r = Invoke-Uxb @('run', 'const.uxb', '--language', 'tr')
    Sonuc 'tr_kodlu_ileti' ($r.Exit -ne 0 -and $r.Text -match 'CONST değerine atama yapılamaz' -and $r.Text -match 'cannot assign to CONST a' -and $r.Text -notmatch 'Isletim hatasi') $r.Text
    # 4) EN: ileti degismez
    $r = Invoke-Uxb @('run', 'const.uxb', '--language', 'en')
    Sonuc 'en_kodlu_ileti' ($r.Exit -ne 0 -and $r.Text -match 'UXB_CONST_ASSIGNMENT: cannot assign to CONST a') $r.Text
    # 5) olumsuz: taninmayan (kodsuz) ileti ortulmez
    $r = Invoke-Uxb @('run', 'tanimsiz.uxb', '--language', 'tr')
    Sonuc 'tr_taninmayan_ileti_ortulmez' ($r.Exit -ne 0 -and $r.Text -match 'unknown symbol: tanimsizdegisken' -and $r.Text -notmatch 'Isletim hatasi') $r.Text
    # 6) kullanici katalogu ustune yuklenir; bozuk satir yok sayilir
    [IO.File]::WriteAllText("$work\ozel.csv", "kod;sinif;en;tr`nBOZUK_SATIR;yalniz uc alan`nUXB_CONST_ASSIGNMENT;Semantic;Custom constant message;Özel sabit iletisi`n", [Text.UTF8Encoding]::new($false))
    $r = Invoke-Uxb @('run', 'const.uxb', '--language', 'tr', '--error-language-file', "$work\ozel.csv")
    Sonuc 'kullanici_katalogu_ustune' ($r.Text -match 'Özel sabit iletisi: cannot assign to CONST a') $r.Text
    $r = Invoke-Uxb @('run', 'const.uxb', '--language', 'en', '--error-language-file', "$work\ozel.csv")
    Sonuc 'kullanici_katalogu_en_ham_ileti' ($r.Text -match 'UXB_CONST_ASSIGNMENT: cannot assign to CONST a') $r.Text
    # 7) olumsuz: katalog dosyasi yok -> gomulu yedek (UXB_HOME bos klasor)
    $bos = Join-Path $work 'bos_home'; New-Item -ItemType Directory -Force $bos | Out-Null
    $eski = $env:UXB_HOME; $env:UXB_HOME = $bos
    try { $r = Invoke-Uxb @('run', 'const.uxb', '--language', 'tr') } finally { $env:UXB_HOME = $eski }
    Sonuc 'dosya_yokken_gomulu_yedek' ($r.Exit -ne 0 -and $r.Text -match 'CONST degerine atama yapilamaz' -and $r.Text -match 'cannot assign to CONST a') $r.Text
    # 8) info katalogu gosterir
    $r = Invoke-Uxb @('info')
    Sonuc 'info_katalog_satiri' ($r.Text -match 'hata katalogu\s*:\s*\S*hata_katalogu\.csv \((\d+) kod\)' -and [int]$Matches[1] -ge 150) (($r.Text -split "`n" | Where-Object { $_ -match 'hata katalogu' }) -join ' ')
    # 9) olumsuz: denetleyici bozuk katalogu reddeder (yinelenen kod, eksik ceviri)
    [IO.File]::WriteAllText("$work\bozuk.csv", "kod;sinif;en;tr`nE.0001;General;A;B`nE.0001;General;A;B`nE.0010;CLI;Only english;`n", [Text.UTF8Encoding]::new($false))
    $py = & python (Join-Path $repo 'tools\maintenance\uxb_hata_kodlari.py') --katalog "$work\bozuk.csv" --denetle 2>&1 | Out-String
    Sonuc 'denetleyici_bozuk_katalogu_reddeder' ($LASTEXITCODE -eq 1 -and $py -match 'yineleniyor' -and $py -match 'en/tr bos') $py.Trim()
}
finally {
    Set-Location $repo
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
"Toplam: $($pass+$fail)   PASS: $pass   FAIL: $fail"
if ($fail -eq 0) { exit 0 } else { exit 1 }
