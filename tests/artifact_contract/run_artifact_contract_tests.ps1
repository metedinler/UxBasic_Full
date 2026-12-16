# S-759: artefakt sozlesmesi denetimi (tool_py\tools\Stools\artifact_schema_check.py).
#  kaynak_kanonik   : derleyicinin kendi varsayilan cikti yollari R2 cekirdegini kapsiyor (PASS beklenir)
#  kaynak_bos       : sozlesme okunamayan kaynak agaci FAIL vermeli (UXB_ARTIFACT_CONTRACT_NOT_FOUND)
#  kaynak_eksik     : cekirdek yolu tanimlamayan kaynak FAIL vermeli (UXB_ARTIFACT_CORE_PATH_NOT_DECLARED)
#  kosu             : -Uxb ile her fiil ornek.uxb'yi derler; tanimli dosyalar gercekten uretilir,
#                     her .json okunur; hata.uxb derleme hatasi verir ve error_summary.json status FAIL yazar.
# Kullanim: pwsh -File tests\artifact_contract\run_artifact_contract_tests.ps1 -Uxb bin\uxb.exe [-SkipRun]
param(
    [string]$Uxb = "",
    [string]$Python = "python",
    [switch]$SkipRun
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$tool = Join-Path $repo 'tool_py\tools\Stools\artifact_schema_check.py'
$src = Join-Path $repo 'src'
$work = Join-Path ([IO.Path]::GetTempPath()) ('uxb_artifact_contract_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $work | Out-Null
$pass = 0; $fail = 0

function Invoke-Check([string]$name, [string[]]$toolArgs, [int]$wantRc, [string]$wantCode) {
    $outJson = Join-Path $work "$name.json"
    $outCsv = Join-Path $work "$name.csv"
    $text = (& $Python $tool @toolArgs --out-json $outJson --out-csv $outCsv 2>&1) -join "`n"
    $rc = $LASTEXITCODE
    $ok = ($rc -eq $wantRc)
    if ($ok -and $wantCode -ne '') {
        $found = $false
        if (Test-Path $outJson) { $found = @((Get-Content $outJson -Raw | ConvertFrom-Json).findings | Where-Object { $_.code -eq $wantCode }).Count -gt 0 }
        $ok = $found
    }
    if ($ok) { $script:pass++; Write-Output "PASS $name" }
    else { $script:fail++; Write-Output "FAIL $name (rc=$rc, beklenen rc=$wantRc $wantCode)"; Write-Output $text }
}

try {
    Invoke-Check 'kaynak_kanonik' @('--src', $src, '--mode', 'source') 0 ''

    $emptySrc = Join-Path $work 'src_bos'
    New-Item -ItemType Directory -Force (Join-Path $emptySrc 'common') | Out-Null
    Copy-Item (Join-Path $src 'common\artifact_standard.fbs') (Join-Path $emptySrc 'common\artifact_standard.fbs')
    Invoke-Check 'kaynak_bos' @('--src', $emptySrc, '--mode', 'source') 1 'UXB_ARTIFACT_CONTRACT_NOT_FOUND'

    $partialSrc = Join-Path $work 'src_eksik'
    New-Item -ItemType Directory -Force (Join-Path $partialSrc 'common') | Out-Null
    Copy-Item (Join-Path $src 'common\artifact_standard.fbs') (Join-Path $partialSrc 'common\artifact_standard.fbs')
    Set-Content -Path (Join-Path $partialSrc 'eksik.fbs') -Encoding utf8 -Value @(
        'p.tokensJsonOutPath = p.artifactRoot & "/frontend/lexer/tokens.json"',
        'p.asmRoot = UXBArtifactSubRootForBaseAndRun(b, "asm", r)')
    Invoke-Check 'kaynak_eksik' @('--src', $partialSrc, '--mode', 'source') 1 'UXB_ARTIFACT_CORE_PATH_NOT_DECLARED'

    if (-not $SkipRun) {
        if ($Uxb -eq '') { throw 'kosu testi icin -Uxb <uxb.exe> verin (ya da -SkipRun)' }
        $uxbPath = (Resolve-Path $Uxb).Path
        Invoke-Check 'kosu' @('--src', $src, '--mode', 'run', '--uxb', $uxbPath,
            '--sample', (Join-Path $PSScriptRoot 'ornek.uxb'), '--negative', (Join-Path $PSScriptRoot 'hata.uxb'),
            '--work', (Join-Path $work 'kosu')) 0 ''
    }
}
finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}
Write-Output ("artifact_contract: {0}/{1} PASS" -f $pass, ($pass + $fail))
if ($fail -gt 0) { exit 1 }
exit 0
