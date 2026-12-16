@echo off
setlocal
REM Hamle-4 zincirli nesne/metot regresyon testi
REM Kullanim:
REM   tools\tests\run_hamle4_chain_tests.bat
REM   tools\tests\run_hamle4_chain_tests.bat C:\yol\uxb.exe

set ROOT=%CD%
set UXB_EXE=%~1

if "%UXB_EXE%"=="" (
  python tools\tests\hamle4_chain_runner.py --root "%ROOT%"
) else (
  python tools\tests\hamle4_chain_runner.py --root "%ROOT%" --uxb "%UXB_EXE%" --require-compiler
)

exit /b %ERRORLEVEL%
