<#
.SYNOPSIS
  uXBasic test paketlerinin tek giriş noktası: katalog, hedefli seçim, paralel koşu, önbellek.

.DESCRIPTION
  tests\ altındaki her paket klasörünün koşucusunu (ilk *.ps1) bulur ve tests\test_katalogu.json
  ile tests\TEST_KATALOGU.md'de listeler (-KatalogYenile). Koşuda:
    - seçim: -Paket (joker/virgüllü), -Haric, -Aralik (katalog sıra numarası, ör. 1-20,35)
    - paralel: -Paralel N (varsayılan çekirdek/2); terminalde her paketin başlangıç/bitişi ve
      süresi, ayrıca bir ilerleme satırı görünür
    - önbellek (varsayılan açık): aynı uxb.exe (SHA256) + paket dosyaları (ad, boy, tarih)
      ile daha önce GEÇMİŞ paket yeniden koşulmaz ("ONBELLEK" yazar). -Zorla önbelleği yok sayar.
    - tek rapor: reports\test_sonuclari.jsonl (her koşu satır ekler), reports\test_son_durum.md
      (son durum tablosu), paket günlüğü reports\test_loglari\<paket>.log (üzerine yazılır).
  Koşucuların exe parametresi farklı adlarla yazılmış (-Uxb, -Compiler, -Exe, -UxbExe);
  betik doğru adı kendisi bulur.

.EXAMPLE
  pwsh -NoProfile -File tests\uxb_test.ps1 -KatalogYenile
  pwsh -NoProfile -File tests\uxb_test.ps1 -Liste
  pwsh -NoProfile -File tests\uxb_test.ps1 -Uxb bin\uxb_claude_a12m.exe -Paket 'r2_*,cli_*' -Paralel 4
  pwsh -NoProfile -File tests\uxb_test.ps1 -Uxb bin\uxb.exe -Aralik 1-30 -Haric kv_kapanis
  pwsh -NoProfile -File tests\uxb_test.ps1 -Uxb bin\uxb.exe -Paket kv_kapanis -Zorla
#>
param(
    [string]$Uxb = '',
    [string[]]$Paket = @(),
    [string[]]$Haric = @(),
    [string]$Aralik = '',
    [int]$Paralel = 0,
    [int]$ZamanSiniri = 7200,
    [switch]$Zorla,
    [switch]$Liste,
    [switch]$KatalogYenile
)
$ErrorActionPreference = 'Stop'
$TestsDir = $PSScriptRoot
$UxbHome = (Resolve-Path (Join-Path $TestsDir '..')).Path
$KatalogJson = Join-Path $TestsDir 'test_katalogu.json'
$KatalogMd = Join-Path $TestsDir 'TEST_KATALOGU.md'
$RaporDir = Join-Path $UxbHome 'reports'
$LogDir = Join-Path $RaporDir 'test_loglari'
$SonucJsonl = Join-Path $RaporDir 'test_sonuclari.jsonl'
$SonDurumMd = Join-Path $RaporDir 'test_son_durum.md'

function Split-Liste([string[]]$a) { @($a | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ }) }

function Get-RunnerInfo([System.IO.FileInfo]$ps1) {
    $params = @()
    try { $params = @((Get-Command $ps1.FullName -ErrorAction Stop).Parameters.Keys) } catch { }
    $exeParam = ''
    foreach ($n in 'Uxb', 'Compiler', 'Exe', 'UxbExe', 'CompilerPath', 'UxbPath') { if ($params -contains $n) { $exeParam = $n; break } }
    # Açıklama: .SYNOPSIS ya da ilk yorum satırları
    $txt = Get-Content $ps1.FullName -TotalCount 40 -ErrorAction SilentlyContinue
    $desc = ''
    $syn = ($txt | Select-String -Pattern '^\s*\.SYNOPSIS' | Select-Object -First 1)
    if ($syn) { $desc = ($txt[$syn.LineNumber] -replace '^\s*', '') }
    if (-not $desc) {
        $c = @($txt | Where-Object { $_ -match '^\s*#(?!requires)' -and $_ -notmatch '^\s*#\s*$' } | Select-Object -First 2 | ForEach-Object { ($_ -replace '^\s*#+\s*', '').Trim() })
        $desc = ($c -join ' ')
    }
    if ($desc.Length -gt 160) { $desc = $desc.Substring(0, 157) + '...' }
    return @{ exeParam = $exeParam; desc = $desc }
}

function Build-Katalog {
    $list = @()
    foreach ($d in (Get-ChildItem $TestsDir -Directory | Sort-Object Name)) {
        $ps = @(Get-ChildItem $d.FullName -File -Filter '*.ps1' -ErrorAction SilentlyContinue | Sort-Object { if ($_.Name -like 'run*') { 0 } else { 1 } }, Name)
        $uxbCount = @(Get-ChildItem $d.FullName -File -Include '*.uxb', '*.bas' -Recurse -Depth 2 -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch '\\out\\' }).Count
        $exp = @(Get-ChildItem $d.FullName -File -Recurse -Depth 2 -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '\.(expected|exp|out\.txt|beklenen)' -or $_.Name -match 'beklenen|expected' }).Count
        $entry = [ordered]@{ paket = $d.Name; kosucu = ''; exe_param = ''; aciklama = ''; program_sayisi = $uxbCount; beklenen_dosya = $exp }
        if ($ps.Count -gt 0) {
            $info = Get-RunnerInfo $ps[0]
            $entry.kosucu = "tests/$($d.Name)/$($ps[0].Name)"
            $entry.exe_param = $info.exeParam
            $entry.aciklama = $info.desc
        }
        $list += [pscustomobject]$entry
    }
    $i = 0; foreach ($e in $list) { $i++; $e | Add-Member -NotePropertyName sira -NotePropertyValue $i }
    [ordered]@{ schema = 'uxb.test_catalog.v1'; olusturma = (Get-Date).ToString('yyyy-MM-dd HH:mm'); paketler = $list } |
        ConvertTo-Json -Depth 4 | Set-Content $KatalogJson -Encoding utf8
    $md = @('# uXBasic test kataloğu', '',
        "Üretim: ``pwsh -NoProfile -File tests/uxb_test.ps1 -KatalogYenile`` ($((Get-Date).ToString('yyyy-MM-dd HH:mm'))). Elle düzenlemeyin; açıklama koşucunun ``.SYNOPSIS``/ilk yorum satırından gelir.",
        '', 'Koşu: `pwsh -NoProfile -File tests/uxb_test.ps1 -Uxb <exe> [-Paket ...] [-Haric ...] [-Aralik 1-20] [-Paralel N] [-Zorla]` — sonuçlar `reports/test_son_durum.md`.',
        '', "Toplam $($list.Count) klasör; koşuculu $(@($list | ? kosucu).Count).", '',
        '| # | Paket | Koşucu | exe param | Program | Beklenen dosya | Ne sınar |', '|---|---|---|---|---|---|---|')
    foreach ($e in $list) {
        $k = if ($e.kosucu) { "``$(Split-Path $e.kosucu -Leaf)``" } else { '—' }
        $md += "| $($e.sira) | $($e.paket) | $k | $($e.exe_param) | $($e.program_sayisi) | $($e.beklenen_dosya) | $(($e.aciklama -replace '\|', '/')) |"
    }
    $md | Set-Content $KatalogMd -Encoding utf8
    Write-Output "katalog: $($list.Count) klasor, $(@($list | ? kosucu).Count) kosuculu -> $KatalogJson, $KatalogMd"
}

if ($KatalogYenile -or -not (Test-Path $KatalogJson)) { Build-Katalog; if ($KatalogYenile -and -not $Uxb -and -not $Liste) { exit 0 } }
$kat = (Get-Content $KatalogJson -Raw | ConvertFrom-Json).paketler | Where-Object { $_.kosucu }

# --- seçim ---
$sec = @($kat)
$pk = Split-Liste $Paket
if ($pk.Count) { $sec = @($sec | Where-Object { $n = $_.paket; @($pk | Where-Object { $n -like $_ }).Count -gt 0 }) }
if ($Aralik) {
    $nums = New-Object System.Collections.Generic.HashSet[int]
    foreach ($part in ($Aralik -split ',')) {
        if ($part -match '^\s*(\d+)\s*-\s*(\d+)\s*$') { for ($x = [int]$Matches[1]; $x -le [int]$Matches[2]; $x++) { [void]$nums.Add($x) } }
        elseif ($part -match '^\s*(\d+)\s*$') { [void]$nums.Add([int]$Matches[1]) }
    }
    $sec = @($sec | Where-Object { $nums.Contains([int]$_.sira) })
}
$hr = Split-Liste $Haric
if ($hr.Count) { $sec = @($sec | Where-Object { $n = $_.paket; @($hr | Where-Object { $n -like $_ }).Count -eq 0 }) }

if ($sec.Count -eq 0) { throw 'Seçime uyan test paketi bulunamadı.' }
if ($Liste) {
    $sec | ForEach-Object { "{0,4}  {1,-34} {2,-10} {3}" -f $_.sira, $_.paket, $_.exe_param, $_.aciklama }
    "secilen: $($sec.Count)"; exit 0
}
if (-not $Uxb) { throw '-Uxb <exe> gerekli (ya da -Liste / -KatalogYenile)' }
$UxbFull = (Resolve-Path $Uxb).Path
$exeHash = (Get-FileHash $UxbFull -Algorithm SHA256).Hash
# A wrapper's digest cannot identify the compiler and libraries behind it.
if ([IO.Path]::GetExtension($UxbFull) -in '.sh', '.cmd', '.bat', '.ps1') { $Zorla = $true }
if ($Paralel -le 0) { $Paralel = [Math]::Max(1, [int]([Environment]::ProcessorCount / 2)) }
New-Item -ItemType Directory -Force $LogDir | Out-Null

function Get-PaketImza([string]$paket) {
    $d = Join-Path $TestsDir $paket
    $sb = [System.Text.StringBuilder]::new()
    foreach ($f in (Get-ChildItem $d -File -Recurse -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch '\\(out|_out|cikti|tmp)\\' -and $_.Extension -notin '.log', '.tmp' } | Sort-Object FullName)) {
        [void]$sb.Append($f.FullName.Substring($d.Length)).Append('|').Append($f.Length).Append('|').Append($f.LastWriteTimeUtc.Ticks).Append(';')
    }
    $bytes = [Text.Encoding]::UTF8.GetBytes($sb.ToString())
    return [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))
}

# önbellek: son PASS kayıtları
$onbellek = @{}
if ((Test-Path $SonucJsonl) -and -not $Zorla) {
    foreach ($ln in Get-Content $SonucJsonl) {
        try { $r = $ln | ConvertFrom-Json } catch { continue }
        if ($r.sonuc -eq 'PASS') { $onbellek["$($r.paket)|$($r.exe_sha256)|$($r.paket_imza)"] = $r }
    }
}

$bekleyen = [System.Collections.Generic.Queue[object]]::new()
$sonuclar = @()
foreach ($e in $sec) {
    $imza = Get-PaketImza $e.paket
    $key = "$($e.paket)|$exeHash|$imza"
    if ($onbellek.ContainsKey($key)) {
        $sonuclar += [pscustomobject]@{ paket = $e.paket; sonuc = 'ONBELLEK'; rc = 0; sure_sn = 0; ozet = "onceki PASS: $($onbellek[$key].zaman)"; imza = $imza }
        Write-Output ("[ONBELLEK] {0}" -f $e.paket)
    } else { $bekleyen.Enqueue(@{ e = $e; imza = $imza }) }
}

$toplam = $bekleyen.Count; $biten = 0; $calisan = @{}
$t0 = Get-Date
Write-Output ("{0} paket kosulacak (paralel {1}), {2} onbellekten. exe={3}" -f $toplam, $Paralel, @($sonuclar).Count, $UxbFull)
while ($bekleyen.Count -gt 0 -or $calisan.Count -gt 0) {
    while ($bekleyen.Count -gt 0 -and $calisan.Count -lt $Paralel) {
        $it = $bekleyen.Dequeue(); $e = $it.e
        $log = Join-Path $LogDir ($e.paket + '.log')
        $scriptPath = Join-Path $UxbHome $e.kosucu
        $args = @('-NoProfile', '-File', ('"' + $scriptPath + '"'))
        $exeParam = $e.exe_param
        if (-not $exeParam -and (Test-Path -LiteralPath $scriptPath)) { $exeParam = (Get-RunnerInfo (Get-Item -LiteralPath $scriptPath)).exeParam }
        if ($exeParam) { $args += @("-$exeParam", ('"' + $UxbFull + '"')) }
        $p = Start-Process pwsh -ArgumentList $args -WorkingDirectory $UxbHome -RedirectStandardOutput $log -RedirectStandardError ($log + '.err') -PassThru -NoNewWindow
        $calisan[$p.Id] = @{ p = $p; e = $e; imza = $it.imza; bas = Get-Date; log = $log }
        Write-Output ("[BASLADI] {0}" -f $e.paket)
    }
    Start-Sleep -Milliseconds 700
    foreach ($id in @($calisan.Keys)) {
        $c = $calisan[$id]; $sure = ((Get-Date) - $c.bas).TotalSeconds
        $bitti = $c.p.HasExited
        $zaman = $false
        if (-not $bitti -and $sure -gt $ZamanSiniri) {
            try {
                $c.p.Kill($true)
                $zaman = $true
            } catch [System.InvalidOperationException] {
                if (-not $c.p.HasExited) { throw }
            }
            $bitti = $true
        }
        if (-not $bitti) { continue }
        $c.p.WaitForExit()
        $rc = if ($zaman) { 124 } else { $c.p.ExitCode }
        $err = if (Test-Path ($c.log + '.err')) { Get-Content ($c.log + '.err') -Raw } else { '' }
        if ($err) { Add-Content $c.log "`n--- stderr ---`n$err" }; Remove-Item ($c.log + '.err') -ErrorAction SilentlyContinue
        $tail = @(Get-Content $c.log -Tail 40 -ErrorAction SilentlyContinue)
        $oz = ($tail | Select-String -Pattern '(SONUC|Toplam|TOPLAM|PASS:|gecti|passed|FAIL:)' | Select-Object -Last 1)
        $ozet = if ($oz) { $oz.Line.Trim() } else { ($tail | Where-Object { $_.Trim() } | Select-Object -Last 1) }
        $sonuc = if ($zaman) { 'ZAMAN_ASIMI' } elseif ($rc -eq 0) { 'PASS' } else { 'FAIL' }
        $biten++
        $r = [pscustomobject]@{ paket = $c.e.paket; sonuc = $sonuc; rc = $rc; sure_sn = [int]$sure; ozet = "$ozet"; imza = $c.imza }
        $sonuclar += $r
        [ordered]@{ zaman = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss'); paket = $r.paket; sonuc = $sonuc; rc = $rc; sure_sn = $r.sure_sn
            exe = $UxbFull; exe_sha256 = $exeHash; paket_imza = $c.imza; ozet = $r.ozet; log = $c.log } | ConvertTo-Json -Compress | Add-Content $SonucJsonl -Encoding utf8
        Write-Output ("[{0,-11}] {1,-32} {2,5}s  {3}   ({4}/{5}, gecen {6:mm\:ss})" -f $sonuc, $r.paket, $r.sure_sn, $r.ozet, $biten, $toplam, ((Get-Date) - $t0))
        $calisan.Remove($id)
    }
}

# son durum tablosu: her paketin en son kaydı (bu koşu + eski)
$son = @{}
if (Test-Path $SonucJsonl) { foreach ($ln in Get-Content $SonucJsonl) { try { $x = $ln | ConvertFrom-Json; $son[$x.paket] = $x } catch { } } }
$md = @('# Test son durumu', '', "Güncelleme: $((Get-Date).ToString('yyyy-MM-dd HH:mm')) — kaynak: ``reports/test_sonuclari.jsonl`` (tests/uxb_test.ps1)", '',
    '| Paket | Sonuç | rc | Süre (sn) | Zaman | exe | Özet |', '|---|---|---|---|---|---|---|')
foreach ($k in ($son.Keys | Sort-Object)) { $x = $son[$k]; $md += "| $k | $($x.sonuc) | $($x.rc) | $($x.sure_sn) | $($x.zaman) | $(Split-Path $x.exe -Leaf) | $(("$($x.ozet)" -replace '\|', '/')) |" }
$md | Set-Content $SonDurumMd -Encoding utf8

$f = @($sonuclar | Where-Object { $_.sonuc -in 'FAIL', 'ZAMAN_ASIMI' })
Write-Output ''
Write-Output ("SONUC: {0} paket; PASS {1}, ONBELLEK {2}, FAIL {3}, ZAMAN_ASIMI {4}; sure {5:hh\:mm\:ss}" -f @($sonuclar).Count,
    @($sonuclar | ? sonuc -eq 'PASS').Count, @($sonuclar | ? sonuc -eq 'ONBELLEK').Count, @($sonuclar | ? sonuc -eq 'FAIL').Count, @($sonuclar | ? sonuc -eq 'ZAMAN_ASIMI').Count, ((Get-Date) - $t0))
foreach ($x in $f) { Write-Output ("  {0}: {1} -> {2}" -f $x.sonuc, $x.paket, (Join-Path $LogDir ($x.paket + '.log'))) }
exit ([int]($f.Count -gt 0))
