@echo off
setlocal
cd /d "%~dp0\..\.."
python tools\tests\test_hamle3_mir_x64_chain_patch.py %*
endlocal
