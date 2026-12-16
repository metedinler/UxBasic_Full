@echo off
setlocal
set ROOT=%~dp0..\..
python "%~dp0test_hamle2_runtime_chain_patch.py" --root "%ROOT%"
exit /b %ERRORLEVEL%
