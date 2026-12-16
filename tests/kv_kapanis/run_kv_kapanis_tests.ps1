[CmdletBinding()]
param([string]$Uxb = ".\bin\uxb.exe", [string]$Filtre = "", [int]$Paralel = 0, [string]$Programlar = "", [string]$Haric = "", [string]$Motorlar = "")
# Kilavuz V2 kayitlarinin (SORUN_TAKIP S-numaralari) kapanis testleri. Dosya adi onekleri kaydi gosterir (s623_..., s569_...).
# Secim (2026-12-11): -Filtre <parca> (ad icerir), -Programlar a,b (tam ad, uzantisiz), -Haric a,b* (joker),
#   -Motorlar AST,MIR,x64,AST-x64,JS,WASM (expected listesiyle kesisim). -Paralel N: programlar N ayri
#   surecte kosar (her program zaten kendi gecici klasorunde; varsayilan 0 = eskisi gibi sirali).
# Her program AST, MIR, native x64 (bld), eski AST-x64, JS ve WASM'da kosulur; expected\<ad>.engines.txt motor listesini daraltir.
#   expected\<ad>.txt           : birebir beklenen cikti (INFO/WARN satirlari atilir)
#   expected\<ad>.contains.txt  : "MOTOR=metin" satirlari -> cikti metni icermeli (birebir yerine)
#   expected\<ad>.rc.txt        : "MOTOR=kod" satirlari -> programin cikis kodu (yorumlayicilar: uxb run cikisi; native: exe cikisi)
# Her program kendi gecici calisma dizininde kosar (dosya acan programlar depoyu kirletmez); her yol mutlaktir.
# Native yollar icin yalitilmis calisma ani dizini UXB_NATIVE_RUNTIME_DIR ortam degiskeniyle verilebilir (derleyiciye aktarilir).
$ErrorActionPreference = "Continue"
. (Join-Path $PSScriptRoot '..\support\controlled_process.ps1')
$root = $PSScriptRoot
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$wat2wasmExe = Join-Path $repo "tools\wabt\bin\wat2wasm.exe"
$nodeExe = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not [IO.Path]::IsPathRooted($Uxb)) { $Uxb = (Resolve-Path $Uxb).Path }
$tmpRoot = Join-Path ([IO.Path]::GetTempPath()) ("uxb_kvk_" + [Guid]::NewGuid().ToString("N").Substring(0, 8))
New-Item -ItemType Directory -Force $tmpRoot | Out-Null
$sure = 300
$script:sonRc = $null
$global:uxbKvLastRc = $null

function Norm([string]$s, [bool]$ham = $false) {
  $l = ($s -replace "`r", "") -split "`n"
  if ($ham) { $l = $l | Where-Object { $_ -notmatch '^\s*$' } } else { $l = $l | Where-Object { $_ -notmatch '^INFO|^WARN|^\s*$' } }
  return ($l -join "`n")
}
function Kos([string]$exe, [string[]]$arglist, [string]$cwd, [bool]$ham = $false) {
  $safeArgs = @($arglist | Where-Object { $null -ne $_ } | ForEach-Object {
    $v = [string]$_
    if ($v.Length -ge 2 -and $v[0] -eq '"' -and $v[$v.Length - 1] -eq '"') { $v.Substring(1, $v.Length - 2) } else { $v }
  })
  $run = Invoke-UxbControlledProcess $exe $safeArgs $cwd $sure
  $script:sonRc = [int]$run.ExitCode
  $global:uxbKvLastRc = [int]$run.ExitCode
  $n = Norm $run.Output $ham
  if ($run.TimedOut) { return "ZAMAN-ASIMI`n" + $n }
  return $n
}
function Motor([string]$m, [string]$prog, [string]$work) {
  $script:sonRc = $null
  switch ($m) {
    "AST" { return Kos $Uxb @("run", "`"$prog`"") $work }
    "MIR" { return Kos $Uxb @("run", "`"$prog`"", "--interpreter-backend", "MIR") $work }
    { $_ -in "x64", "AST-x64" } {
      $extra = @(); if ($m -eq "AST-x64") { $extra = @("--x64-mode", "AST") }
      $o = Kos $Uxb (@("bld", "`"$prog`"") + $extra + @("-o", "out_$m.exe")) $work $true
      $mm = [regex]::Match($o, "build tamamlandi: (\S+)")
      if ($mm.Success) { $exeAbs = $mm.Groups[1].Value.Trim(); if (-not [IO.Path]::IsPathRooted($exeAbs)) { $exeAbs = Join-Path $work $exeAbs }; return Kos $exeAbs @() $work }
      return "BUILDFAIL: " + (Norm $o)
    }
    "JS" {
      if (-not $nodeExe) { return "BUILDFAIL: node bulunamadi" }
      $js = Join-Path $work "p.js"
      $o = Kos $Uxb @("jsw", "`"$prog`"", "--js-out", "`"$js`"") $work
      if (Test-Path $js) { return Kos $nodeExe @("`"$js`"") $work }
      return "BUILDFAIL: " + $o
    }
    "WASM" {
      if (-not $nodeExe -or -not (Test-Path $wat2wasmExe)) { return "BUILDFAIL: node ya da wat2wasm bulunamadi" }
      $wd = Join-Path $work "wasm"; New-Item -ItemType Directory -Force $wd | Out-Null
      $o = Kos $Uxb @("wat", "`"$prog`"", "--emit-wasm", "--wasm-out", "`"$wd\p.wasm`"", "--wat-out", "`"$wd\p.wat`"", "`"--wat2wasm=$wat2wasmExe`"") $work
      if (Test-Path "$wd\p.wasm") { return Kos $nodeExe @("`"$wd\run_wasm.js`"") $work }
      return "BUILDFAIL: " + $o
    }
  }
}
function Harita([string]$yol) {
  $h = @{}
  if (Test-Path $yol) { foreach ($ln in (Get-Content $yol -Encoding utf8)) { if ($ln -match "^\s*([^=]+)=(.*)$") { $h[$Matches[1].Trim()] = $Matches[2] } } }
  return $h
}

$secProg = @($Programlar -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$secHaric = @($Haric -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$secMotor = @($Motorlar -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$secilen = @(Get-ChildItem $root -Filter *.uxb | Sort-Object Name | Where-Object {
    $n = $_.BaseName
    ($Filtre -eq "" -or $n -like "*$Filtre*") -and
    ($secProg.Count -eq 0 -or $secProg -contains $n) -and
    (@($secHaric | Where-Object { $n -like $_ }).Count -eq 0)
  })

if ($Paralel -gt 1 -and $secilen.Count -gt 1) {
  # Her program ayri pwsh surecinde (-Programlar <ad>); ciktilari sirayla basilir, PASS/FAIL toplanir.
  $self = $MyInvocation.MyCommand.Path
  $q = [System.Collections.Generic.Queue[object]]::new(); $secilen | ForEach-Object { $q.Enqueue($_) }
  $run = @{}; $pass = 0; $fail = 0; $done = 0; $t0 = Get-Date
  try {
    while ($q.Count -gt 0 -or $run.Count -gt 0) {
      while ($q.Count -gt 0 -and $run.Count -lt $Paralel) {
        $f = $q.Dequeue(); $lg = Join-Path $tmpRoot ($f.BaseName + ".plog")
        $a = @('-NoProfile', '-File', $self, '-Uxb', $Uxb, '-Programlar', $f.BaseName)
        if ($Motorlar) { $a += @('-Motorlar', $Motorlar) }
        $p = Start-Process pwsh -ArgumentList $a -WorkingDirectory $repo -RedirectStandardOutput $lg -RedirectStandardError ($lg + '.err') -PassThru -NoNewWindow
        $run[$p.Id] = @{ p = $p; f = $f; lg = $lg }
      }
      Start-Sleep -Milliseconds 500
      foreach ($id in @($run.Keys)) {
        $c = $run[$id]; if (-not $c.p.HasExited) { continue }
        $c.p.WaitForExit(); $done++
        $txt = @(Get-Content $c.lg -ErrorAction SilentlyContinue) + @(Get-Content ($c.lg + '.err') -ErrorAction SilentlyContinue)
        foreach ($ln in $txt) {
          if ($ln -match '^\s*PASS ') { $pass++; Write-Host $ln -ForegroundColor Green }
          elseif ($ln -match '^\s*FAIL ') { $fail++; Write-Host $ln -ForegroundColor Red }
          elseif ($ln -match '^\s+(beklenen|gelen)\s*:') { Write-Host $ln -ForegroundColor Red }
        }
        if (-not ($txt -match '^Toplam:')) { $fail++; Write-Host "  FAIL KOSUCU/$($c.f.BaseName) (alt surec ozet vermedi, rc=$($c.p.ExitCode))" -ForegroundColor Red }
        Write-Host ("  [{0}/{1}] {2} ({3:mm\:ss})" -f $done, $secilen.Count, $c.f.BaseName, ((Get-Date) - $t0)) -ForegroundColor DarkGray
        Remove-Item -LiteralPath $c.lg, ($c.lg + '.err') -Force -ErrorAction SilentlyContinue
        $run.Remove($id)
      }
    }
  } finally { if (Test-Path $tmpRoot) { try { [IO.Directory]::Delete($tmpRoot, $true) } catch {} } }
  "==================== OZET ===================="
  "Toplam: $($pass+$fail)   PASS: $pass   FAIL: $fail"
  if ($fail -eq 0) { "Tum kontroller gecti."; exit 0 } else { exit 1 }
}

$pass = 0; $fail = 0
try {
  foreach ($f in $secilen) {
    $ef = Join-Path $root "expected\$($f.BaseName).engines.txt"
    $only = if (Test-Path $ef) { ((Get-Content $ef -Raw).Trim() -split "\s+") } else { @("AST", "MIR", "x64", "AST-x64", "JS", "WASM") }
    if ($secMotor.Count -gt 0) { $only = @($only | Where-Object { $secMotor -contains $_ }) }
    $contains = Harita (Join-Path $root "expected\$($f.BaseName).contains.txt")
    # "ALL=<metin>": motor anahtari olmayan her motor icin gecerlidir (language_guards / task_model kosucularindaki gibi)
    if ($contains.ContainsKey("ALL")) { foreach ($mAll in $only) { if (-not $contains.ContainsKey($mAll)) { $contains[$mAll] = $contains["ALL"] } } }
    $rcMap = Harita (Join-Path $root "expected\$($f.BaseName).rc.txt")
    $xf = Join-Path $root "expected\$($f.BaseName).txt"
    $expected = if (Test-Path $xf) { "$(Get-Content $xf -Raw -Encoding utf8)".Trim() -replace "`r", "" } else { "" }
    foreach ($m in $only) {
      $work = Join-Path $tmpRoot ($f.BaseName + "_" + $m)
      New-Item -ItemType Directory -Force $work | Out-Null
      $r = Motor $m $f.FullName $work
      $rc = $global:uxbKvLastRc
      if ($contains.ContainsKey($m)) { $ok = $r.Contains($contains[$m]) } else { $ok = ($r -eq $expected) }
      $rcNot = ""
      if ($ok -and $rcMap.ContainsKey($m)) { if ("$rc" -ne $rcMap[$m].Trim()) { $ok = $false; $rcNot = "cikis kodu beklenen=$($rcMap[$m].Trim()) gelen=$rc" } }
      if ($ok) { $pass++; Write-Host "  PASS $m/$($f.BaseName)" -ForegroundColor Green }
      else {
        $fail++
        $bek = if ($contains.ContainsKey($m)) { "icerir: " + $contains[$m] } else { $expected -replace "`n", ' | ' }
        $gel = ($r -replace "`n", ' | '); if ($gel.Length -gt 400) { $gel = $gel.Substring(0, 400) + " ..." }
        Write-Host "  FAIL $m/$($f.BaseName)`n    beklenen: $bek`n    gelen   : $gel (rc=$rc) $rcNot" -ForegroundColor Red
      }
      # 2026-12-12: the motor's work folder (native EXE + its copied runtime DLLs) goes as soon as the
      # result is recorded; kept to the end of the run they reached ~20 GB and filled C: (S-117 family).
      try { [IO.Directory]::Delete($work, $true) } catch {}
    }
  }
} finally { if (Test-Path $tmpRoot) { try { [IO.Directory]::Delete($tmpRoot, $true) } catch {} } }
"==================== OZET ===================="
"Toplam: $($pass+$fail)   PASS: $pass   FAIL: $fail"
if ($fail -eq 0) { "Tum kontroller gecti." } else { exit 1 }
