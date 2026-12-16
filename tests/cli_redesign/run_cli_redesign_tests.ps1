# R2 CLI yeniden tasarimi testleri (docs/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md).
# Olumlu durumlar: kisa secenekler, yeni fiiller, -o / -J yonlendirmesi, -D / -I, asama durma noktalari, dokumler,
#                  info, map, --run, --time-passes, fiilsiz run.
# Olumsuz durumlar: bilinmeyen kisa secenek, kaldirilan adlar, gecersiz --stop-after / --dump / --target,
#                  uygulanmamis fiil/secenek (exit 30), gecersiz -D adi, olmayan arac yolu, ayristirma hatasi.
# Kullanim: pwsh tests\cli_redesign\run_cli_redesign_tests.ps1 [-Uxb bin\uxb_<ad>.exe] [-SkipNative]
param(
    [string]$Uxb = '',
    [switch]$SkipNative
)
$ErrorActionPreference = 'Continue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = (Resolve-Path (Join-Path $here '..\..')).Path
if ($Uxb -eq '') { $Uxb = Join-Path $root 'bin\uxb.exe' }
$Uxb = (Resolve-Path $Uxb).Path
$work = Join-Path $here ('_work_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $work | Out-Null
Copy-Item (Join-Path $here '*.uxb') $work

$script:pass = 0
$script:fail = 0
$script:failed = @()

function Invoke-Uxb([string[]]$argv) {
    Push-Location $work
    try {
        $out = & $Uxb @argv 2>&1 | ForEach-Object { "$_" }
        $code = $LASTEXITCODE
    } finally { Pop-Location }
    return [pscustomobject]@{ Code = $code; Text = ($out -join "`n") }
}

# name, argv, beklenen cikis kodu, ciktida olmasi gereken desen(ler), olmamasi gereken desen, var olmasi gereken dosya
function Test-Case {
    param([string]$Name, [string[]]$Argv, [int]$Code, [string[]]$Has = @(), [string]$Not = '', [string]$File = '', [string]$FileHas = '')
    $r = Invoke-Uxb $Argv
    $why = @()
    if ($r.Code -ne $Code) { $why += "cikis=$($r.Code) beklenen=$Code" }
    foreach ($h in $Has) { if ($r.Text -notmatch $h) { $why += "desen yok: $h" } }
    if ($Not -ne '' -and $r.Text -match $Not) { $why += "olmamasi gereken desen var: $Not" }
    if ($File -ne '') {
        $fp = if ([IO.Path]::IsPathRooted($File)) { $File } else { Join-Path $work $File }
        if (!(Test-Path $fp)) { $why += "dosya yok: $File" }
        elseif ($FileHas -ne '' -and ((Get-Content $fp -Raw) -notmatch $FileHas)) { $why += "dosyada desen yok: $FileHas" }
    }
    if ($why.Count -eq 0) {
        $script:pass++
        "PASS  $Name"
    } else {
        $script:fail++
        $script:failed += $Name
        "FAIL  $Name :: $($why -join '; ')"
        ($r.Text -split "`n" | Select-Object -First 6) | ForEach-Object { "        | $_" }
    }
}

"uxb: $Uxb"
"work: $work"
""
"--- OLUMLU ---"
Test-Case 'kisa -h yardim'                -Argv @('-h')                                  -Code 0 -Has @('FIILLER', 'G3 MOTOR')
Test-Case 'hlp <fiil> yardimi'            -Argv @('hlp', 'bld')                          -Code 0 -Has @('native Windows x64')
Test-Case 'hlp --all kayit dokumu'        -Argv @('hlp', '--all')                        -Code 0 -Has @('KAYITLI TUM UZUN')
Test-Case 'kisa -v surum'                 -Argv @('-v')                                  -Code 0 -Has @('(?m)^uXBasic \d+\.\d+\.\d+\s*$')   # S-770: SemVer
Test-Case 'run calistirir'                -Argv @('run', 'ornek.uxb')                    -Code 0 -Has @('merhaba', 'tanimsiz')
Test-Case 'fiilsiz kullanim = run'        -Argv @('ornek.uxb')                           -Code 0 -Has @('merhaba')
Test-Case 'run -e mir (kisa motor)'       -Argv @('run', 'ornek.uxb', '-e', 'mir')       -Code 0 -Has @('merhaba')
Test-Case 'run --engine mir (uzun ad)'    -Argv @('run', 'ornek.uxb', '--engine', 'mir') -Code 0 -Has @('merhaba')
Test-Case 'cmp iki motor'                 -Argv @('cmp', 'ornek.uxb')                    -Code 0 -Has @('merhaba')
Test-Case 'run -o program ciktisi'        -Argv @('run', 'ornek.uxb', '-o', 'cikti.txt') -Code 0 -File 'cikti.txt' -FileHas 'merhaba'
Test-Case 'run -J rapor'                  -Argv @('run', 'ornek.uxb', '-J', 'rapor.json') -Code 0 -File 'rapor.json'
Test-Case '-D bayrak (deger 1)'           -Argv @('run', 'ornek.uxb', '-D', 'HATA_AYIKLA') -Code 0 -Has @('tanimli') -Not 'tanimsiz'
Test-Case '-D AD=DEGER'                   -Argv @('run', 'sayi.uxb', '-D', 'SAYI=42')    -Code 0 -Has @('42')
Test-Case '-D birden cok kez'             -Argv @('run', 'ornek.uxb', '-D', 'X=1', '-D', 'HATA_AYIKLA=1') -Code 0 -Has @('tanimli')
Test-Case '--define=AD=DEGER bicimi'      -Argv @('run', 'sayi.uxb', '--define=SAYI=7')  -Code 0 -Has @('7')
Test-Case 'pp fiili dokum'                -Argv @('pp', 'sayi.uxb', '-D', 'SAYI=42')     -Code 0 -Has @('PRINT 42')
Test-Case 'pp -o dosya'                   -Argv @('pp', 'sayi.uxb', '-D', 'SAYI=5', '-o', 'on.txt') -Code 0 -File 'on.txt' -FileHas 'PRINT 5'
Test-Case 'lex --dump tokens'             -Argv @('lex', 'ornek.uxb', '--dump', 'tokens') -Code 0 -Has @('PRINT') -Not 'merhaba\s*$'
Test-Case 'lex -o tokens json'            -Argv @('lex', 'ornek.uxb', '-o', 'tok.json')  -Code 0 -File 'tok.json'
Test-Case 'par durur, calistirmaz'        -Argv @('par', 'ornek.uxb')                    -Code 0 -Has @('(Parse ok|Ayristirma basarili)') -Not '(?m)^merhaba'
Test-Case 'ast -o json'                   -Argv @('ast', 'ornek.uxb', '-o', 'ast.json')  -Code 0 -File 'ast.json'
Test-Case 'ast --dump ast'                -Argv @('ast', 'ornek.uxb', '--dump', 'ast')   -Code 0 -Has @('\{')
Test-Case 'sem durur'                     -Argv @('sem', 'ornek.uxb')                    -Code 0 -Has @('Anlam analizi basarili') -Not '(?m)^merhaba'
Test-Case 'mir -o tam json'               -Argv @('mir', 'ornek.uxb', '-o', 'mir.json')  -Code 0 -File 'mir.json'
Test-Case 'mir --dump mir'                -Argv @('mir', 'ornek.uxb', '--dump', 'mir')   -Code 0 -Has @('\{')
Test-Case 'eski --dump-mir bayragi'       -Argv @('mir', 'ornek.uxb', '--dump-mir')      -Code 0 -Has @('\{')
Test-Case 'run --stop-after sem'          -Argv @('run', 'ornek.uxb', '--stop-after', 'sem') -Code 0 -Not '(?m)^merhaba'
Test-Case 'chk kaynagi denetler'          -Argv @('chk', 'ornek.uxb')                    -Code 0 -Not '(?m)^merhaba'
Test-Case 'map -o harita'                 -Argv @('map', 'ornek.uxb', '-o', 'harita.json') -Code 0 -File 'harita.json' -FileHas 'AST'
Test-Case 'map csv'                       -Argv @('map', 'ornek.uxb', '--source-map-csv-out', 'harita.csv') -Code 0 -File 'harita.csv'
Test-Case 'info --options'                -Argv @('info', '--options')                   -Code 0 -Has @('-T', '--target', '--engine|--interpreter-backend')
Test-Case 'info --routes'                 -Argv @('info', '--routes')                    -Code 0 -Has @('wasm', 'NOT_IMPLEMENTED')
Test-Case 'info -J secenek json'          -Argv @('info', '--options', '-J', 'secenek.json') -Code 0 -File 'secenek.json' -FileHas 'uxb.cli_options.r2'
Test-Case 'info --capabilities'           -Argv @('info', '--capabilities')              -Code 0 -Has @('x86 emekli')
Test-Case 'run --target js yalniz uyari'  -Argv @('run', 'ornek.uxb', '--target', 'js')  -Code 0 -Has @('merhaba', 'WARN')
Test-Case 'js -o dosya'                   -Argv @('js', 'ornek.uxb', '-o', 'p.js')       -Code 0 -File 'p.js'
Test-Case 'eski jsw adi'                  -Argv @('jsw', 'ornek.uxb', '-o', 'q.js')      -Code 0 -File 'q.js'
Test-Case 'wat -o dosya'                  -Argv @('wat', 'ornek.uxb', '-o', 'p.wat')     -Code 0 -File 'p.wat'
Test-Case 'fiilsiz --target js'           -Argv @('ornek.uxb', '--target', 'js', '--js-out', 'r.js') -Code 0 -File 'r.js'
Test-Case '--max-steps -5 deger sayilir'  -Argv @('run', 'ornek.uxb', '--max-steps', '-5') -Code 2 -Not 'Bilinmeyen kisa'
Test-Case '--time-passes'                 -Argv @('run', 'ornek.uxb', '--time-passes')   -Code 0 -Has @('Asama sureleri', 'TOPLAM')
Test-Case '-q sessiz calisir'             -Argv @('run', 'ornek.uxb', '-q')              -Code 0 -Has @('merhaba')
Test-Case '-elo kisayolu korunur'         -Argv @('run', 'ornek.uxb', '-elo', 'hata.log') -Code 0 -Has @('merhaba')
if (-not $SkipNative) {
    Test-Case 'asm -o nasm'               -Argv @('asm', 'ornek.uxb', '-o', 'p.asm')     -Code 0 -File 'p.asm'
    Test-Case 'bld -o exe --run'          -Argv @('bld', 'ornek.uxb', '-o', 'p.exe', '--run') -Code 0 -Has @('merhaba') -File 'p.exe'
    Test-Case 'run --build-x64 birlesik'  -Argv @('run', 'ornek.uxb', '--build-x64', '--build-x64-out', 'b.exe') -Code 0 -Has @('merhaba') -File 'b.exe'
}

""
"--- OLUMSUZ ---"
Test-Case 'bilinmeyen kisa secenek'       -Argv @('run', 'ornek.uxb', '-Z')              -Code 20 -Has @('Bilinmeyen kisa CLI secenegi')
Test-Case 'bilinmeyen uzun secenek'       -Argv @('run', 'ornek.uxb', '--yok-boyle')     -Code 20 -Has @('Bilinmeyen CLI secenegi')
Test-Case 'kaldirilan --sessiz'           -Argv @('run', 'ornek.uxb', '--sessiz')        -Code 20 -Has @('CLI_OPTION_REMOVED', '--quiet')
Test-Case 'kaldirilan --parse-only'       -Argv @('ornek.uxb', '--parse-only')           -Code 20 -Has @('CLI_OPTION_REMOVED', 'par fiili')
Test-Case 'fmt uygulanmadi (30)'          -Argv @('fmt', 'ornek.uxb')                    -Code 30 -Has @('UXB_NOT_IMPLEMENTED')
Test-Case 'doc uygulanmadi (30)'          -Argv @('doc', 'ornek.uxb')                    -Code 30 -Has @('UXB_NOT_IMPLEMENTED')
Test-Case '--strict etkisiz uyarisi'      -Argv @('run', 'ornek.uxb', '--strict')        -Code 0 -Has @('WARN.*UXB_NOT_IMPLEMENTED', 'merhaba')
Test-Case 'gecersiz --stop-after'         -Argv @('run', 'ornek.uxb', '--stop-after', 'xyz') -Code 20 -Has @('CLI_INVALID_STOP_AFTER')
Test-Case 'gecersiz --dump'               -Argv @('run', 'ornek.uxb', '--dump', 'xyz')   -Code 20 -Has @('CLI_INVALID_DUMP')
Test-Case '--target motor adi'            -Argv @('bld', 'ornek.uxb', '--target', 'mir') -Code 20 -Has @('CLI_INVALID_TARGET', '--engine')
Test-Case '--target gecersiz'             -Argv @('js', 'ornek.uxb', '--target', 'abc')  -Code 20 -Has @('CLI_INVALID_TARGET')
Test-Case '-T x86 emekli'                 -Argv @('asm', 'ornek.uxb', '-T', 'x86')       -Code 20 -Has @('CLI_TARGET_RETIRED')
Test-Case 'x86 fiili emekli'              -Argv @('x86', 'ornek.uxb')                    -Code 20 -Has @('CLI_TARGET_RETIRED')
Test-Case '--run yanlis fiil'             -Argv @('run', 'ornek.uxb', '--run')           -Code 20 -Has @('CLI_RUN_UNSUPPORTED')
Test-Case 'fiilsiz uretim + -o'           -Argv @('ornek.uxb', '--emit-js', '-o', 'x.js') -Code 20 -Has @('CLI_OUT_NEEDS_VERB')
Test-Case 'mtx -J kullanilmaz'            -Argv @('mtx', '-J', 'm.json')                 -Code 20 -Has @('CLI_JSON_OUT_UNSUPPORTED')
Test-Case 'gecersiz -D adi'               -Argv @('pp', 'sayi.uxb', '-D', '9ABC=1')      -Code 2 -Has @('UXB_CLI_DEFINE_INVALID')
Test-Case 'olmayan --runtime-dir'         -Argv @('run', 'ornek.uxb', '--runtime-dir', 'C:\yok_boyle_klasor_r2') -Code 2 -Has @('UXB_TOOLCHAIN_PATH')
Test-Case 'olmayan --assembler'           -Argv @('bld', 'ornek.uxb', '--assembler', 'C:\yok_boyle_klasor_r2\nasm.exe') -Code 2 -Has @('UXB_TOOLCHAIN_PATH')
Test-Case 'ayristirma hatasi (1)'         -Argv @('run', 'bozuk.uxb')                    -Code 1 -Not '(?m)^merhaba'
Test-Case 'sozcuk hatasi (2)'             -Argv @('run', 'bozuk_sozcuk.uxb')             -Code 2 -Has @('LEX_UNTERMINATED_STRING')
Test-Case 'par fiili de hatayi bildirir'  -Argv @('par', 'bozuk.uxb')                    -Code 1
Test-Case 'S-476 yazim hatali fiil'       -Argv @('rnu', 'ornek.uxb')                    -Code 20 -Has @('CLI_UNKNOWN_VERB') -Not '(?m)^merhaba'
Test-Case 'S-455 gecersiz --diag-format'  -Argv @('run', 'ornek.uxb', '--diag-format', 'xyz') -Code 2 -Has @('UXB_INVALID_DIAG_FORMAT')
Test-Case 'S-469 gecersiz --codegen-source' -Argv @('asm', 'ornek.uxb', '--codegen-source', 'xyz') -Code 2 -Has @('codegen source')
Test-Case 'S-205 --doc-json-out uyarisi'  -Argv @('run', 'ornek.uxb', '--doc-json-out', 'd.json') -Code 0 -Has @('WARN.*--doc-json-out etkisiz')
Test-Case 'S-206 --debug-token-dump basar' -Argv @('run', 'ornek.uxb', '--debug-token-dump') -Code 0 -Has @('(?m)^\d+:\d+\t')
Test-Case 'S-209 fiilsiz uretim + -J'     -Argv @('ornek.uxb', '--emit-js', '-J', 'x.json') -Code 20 -Has @('CLI_OUT_NEEDS_VERB')
Test-Case 'eski b28 secici'               -Argv @('run', 'ornek.uxb', '-b28')            -Code 20 -Has @('removed')

""
"SONUC: $script:pass gecti, $script:fail kaldi"
if ($script:fail -gt 0) { "Kalanlar: $($script:failed -join ', ')" }
Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
if ($script:fail -gt 0) { exit 1 }
exit 0
