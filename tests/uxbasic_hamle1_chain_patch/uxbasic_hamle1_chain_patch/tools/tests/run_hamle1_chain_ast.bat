@echo off
setlocal
REM HAMLE-1 parser/AST zincir testi
REM Kullanım:
REM   tools\tests\run_hamle1_chain_ast.bat path\to\uxbasic.exe

set ROOT=%~dp0..\..
if "%~1"=="" (
  python "%ROOT%\tools\tests\test_hamle1_chain_ast.py" --source-root "%ROOT%"
) else (
  python "%ROOT%\tools\tests\test_hamle1_chain_ast.py" --source-root "%ROOT%" --compiler "%~1"
)
