# S-773: kalici build klasoru testleri.
# --run-id verilmeyen calisma build/son yuvasina yazar; ayni anda calisan ikinci derleme son_2'yi alir;
# zaman damgali kimlik build/calisma_gunlugu.tsv satirinda ve run_manifest.json icinde kalir; --run-id verilirse
# klasor adi kimliktir (eski davranis). Testler gecici bir calisma klasorunde kosar, uxb/build'e dokunmaz.
param(
    [string]$Uxb = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe')
)
$ErrorActionPreference = 'Stop'
$Uxb = (Resolve-Path $Uxb).Path
$work = Join-Path ([IO.Path]::GetTempPath()) ("uxb_kalici_build_" + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
$pass = 0; $fail = 0
function Test-Sonuc([string]$ad, [bool]$ok, [string]$ayrinti) {
    if ($ok) { $script:pass++; "PASS $ad" } else { $script:fail++; "FAIL $ad -- $ayrinti" }
}

$prog = Join-Path $work 'p.uxb'
Set-Content -Path $prog -Value 'PRINT 7' -Encoding utf8
$uzun = Join-Path $work 'uzun.uxb'
# ikinci derleme yuvayi tutarken calisabilsin diye birkac saniye suren program
Set-Content -Path $uzun -Value @(
    'DIM t AS F64 = TIMER',
    'DO WHILE TIMER - t < 3',
    'LOOP',
    'PRINT 1'
) -Encoding utf8

Push-Location $work
try {
    # 1) olumlu: --run-id yok -> build/son, zaman damgali kimlik gunlukte
    $o = & $Uxb run $prog 2>&1 | Out-String
    $son = Join-Path $work 'build\son'
    Test-Sonuc 'run_id_yok_son_klasoru' ((Test-Path $son) -and ($o -match '7')) "cikti=$o"
    $gunluk = Join-Path $work 'build\calisma_gunlugu.tsv'
    $satir = @(if (Test-Path $gunluk) { Get-Content $gunluk })
    Test-Sonuc 'gunluk_satiri' (($satir.Count -eq 1) -and (($satir[0] -split "`t")[1] -eq 'son') -and (($satir[0] -split "`t")[2] -match '_p\d+$')) ("satir=" + ($satir -join ' | '))
    $man = Join-Path $son 'json\run_manifest.json'
    $manText = if (Test-Path $man) { Get-Content $man -Raw } else { '' }
    Test-Sonuc 'manifest_zaman_damgali_kimlik' ($manText -match '"run_id"\s*:\s*"[^"]*_p\d+"') "manifest yok ya da run_id damgasiz"

    # 2) olumlu: ikinci ardil calisma ayni yuvayi kullanir, yeni klasor acilmaz
    & $Uxb run $prog 2>&1 | Out-Null
    $klasorler = @(Get-ChildItem (Join-Path $work 'build') -Directory | ForEach-Object Name)
    Test-Sonuc 'ardil_calisma_ayni_yuva' (($klasorler.Count -eq 1) -and ($klasorler[0] -eq 'son')) ("klasorler=" + ($klasorler -join ','))

    # 3) olumlu: eszamanli iki derleme -> son ve son_2
    $p1 = Start-Process -FilePath $Uxb -ArgumentList @('run', $uzun) -PassThru -NoNewWindow -RedirectStandardOutput (Join-Path $work 'p1.txt') -RedirectStandardError (Join-Path $work 'p1e.txt')
    Start-Sleep -Milliseconds 700
    & $Uxb run $prog 2>&1 | Out-Null
    $p1.WaitForExit()
    $klasorler = @(Get-ChildItem (Join-Path $work 'build') -Directory | ForEach-Object Name | Sort-Object)
    Test-Sonuc 'eszamanli_ikinci_yuva' (($klasorler -contains 'son') -and ($klasorler -contains 'son_2')) ("klasorler=" + ($klasorler -join ','))
    $son2Satir = @(Get-Content $gunluk | Where-Object { ($_ -split "`t")[1] -eq 'son_2' })
    Test-Sonuc 'gunlukte_son_2' ($son2Satir.Count -ge 1) "son_2 satiri yok"

    # 4) olumlu: --run-id verilirse klasor adi kimliktir (eski davranis)
    & $Uxb run $prog --run-id ozel_kimlik 2>&1 | Out-Null
    Test-Sonuc 'run_id_verilince_eski_davranis' (Test-Path (Join-Path $work 'build\ozel_kimlik\json\run_manifest.json')) "build\ozel_kimlik yok"

    # 5) olumsuz: --run-id verilen calisma yuva almaz, gunluge satir yazmaz
    $once = @(Get-Content $gunluk).Count
    & $Uxb run $prog --run-id ikinci_kimlik 2>&1 | Out-Null
    $sonra = @(Get-Content $gunluk).Count
    Test-Sonuc 'run_id_verilince_yuva_yok' ($once -eq $sonra) "gunluk $once -> $sonra"

    # 6) olumsuz: yuva klasoru yalniz kilit sahibi surecce tutulur; surec bitince kilit birakilir
    $kilit = Join-Path $work 'build\son.kilit'
    $acik = $true
    try { $fs = [IO.File]::Open($kilit, 'Open', 'ReadWrite', 'None'); $fs.Close() } catch { $acik = $false }
    Test-Sonuc 'surec_bitince_kilit_birakilir' $acik "son.kilit hala kilitli"
}
finally {
    Pop-Location
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
"Toplam: {0}   PASS: {1}   FAIL: {2}" -f ($pass + $fail), $pass, $fail
if ($fail -gt 0) { exit 1 }
