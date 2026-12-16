param([string]$Compiler = (Join-Path $PSScriptRoot '../../bin/uxb.exe'))
$ErrorActionPreference = 'Stop'
$pass=0; $fail=0
function Check([string]$name,[bool]$ok,[string]$detail='') { if($ok){$script:pass++;Write-Host "PASS $name"}else{$script:fail++;Write-Host "FAIL $name $detail"} }
$cases=@(
  @{Name='OPTION_DECL';File='option_decl_ast.uxb';Expected='OPTION_VALUE_TYPE'},
  @{Name='RESULT_DECL';File='result_decl_ast.uxb';Expected='RESULT_ERROR_TYPE'}
)
foreach($c in $cases) {
    $out = @(& $Compiler ast (Join-Path $PSScriptRoot $c.File) 2>&1)
    $rc = $LASTEXITCODE
    # Read this invocation's AST. build/son can be stale or absent.
    $json = ''
    foreach($line in $out) {
        if ("$line" -match '->\s+(.+[\\/]ast\.json)\s*$') {
            $json = Get-Content -LiteralPath $Matches[1] -Raw -Encoding UTF8
        }
    }
    Check $c.Name ($rc -eq 0 -and $json -match $c.Expected) ($out -join ' | ')
}
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_result_missing_error.uxb') '--interpreter-backend' AST 2>&1);Check 'RESULT_MISSING_ERROR_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'RESULT OF')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_option_unknown_payload.uxb') '--interpreter-backend' AST 2>&1);Check 'OPTION_UNKNOWN_PAYLOAD_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'NO_SUCH_TYPE')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_result_unknown_error.uxb') '--interpreter-backend' AST 2>&1);Check 'RESULT_UNKNOWN_ERROR_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'NO_SUCH_ERROR_TYPE')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'member_layout.uxb') '--interpreter-backend' AST 2>&1);Check 'OPTION_RESULT_MEMBER_LAYOUT' ($LASTEXITCODE -eq 0) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'option_none_assignment.uxb') '--interpreter-backend' AST 2>&1);Check 'OPTION_NONE_ASSIGNMENT' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match 'OPTION_NONE_OK')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'result_none_assignment.uxb') '--interpreter-backend' AST 2>&1);Check 'RESULT_NONE_ASSIGNMENT' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match 'RESULT_NONE_OK')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'isnone_option.uxb') '--interpreter-backend' AST 2>&1);Check 'ISNONE_OPTION' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match '(?m)^-1$')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'isnone_result.uxb') '--interpreter-backend' AST 2>&1);Check 'ISNONE_RESULT' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match '(?m)^-1$')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_option_string_assignment.uxb') '--interpreter-backend' AST 2>&1);Check 'OPTION_STRING_ASSIGNMENT_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'TYPE_STRING.*TYPE_OPTION')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_result_implicit_ok.uxb') '--interpreter-backend' AST 2>&1);Check 'RESULT_IMPLICIT_OK_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'TYPE_I32.*TYPE_RESULT')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'neg_option_implicit_some.uxb') '--interpreter-backend' AST 2>&1);Check 'OPTION_IMPLICIT_SOME_REJECTS' ($LASTEXITCODE -ne 0 -and (($out -join "`n") -match 'TYPE_I32.*TYPE_OPTION')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'nested_option.uxb') '--interpreter-backend' AST 2>&1);Check 'NESTED_OPTION' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match '(?m)^-1$')) (($out -join ' | '))
$out=@(& $Compiler run (Join-Path $PSScriptRoot 'nested_result.uxb') '--interpreter-backend' AST 2>&1);Check 'NESTED_RESULT' ($LASTEXITCODE -eq 0 -and (($out -join "`n") -match '(?m)^-1$')) (($out -join ' | '))
Write-Host "Toplam: $($pass+$fail) PASS: $pass FAIL: $fail"; if($fail){exit 1}
exit 0
