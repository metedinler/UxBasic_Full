@echo off
setlocal
cd /d "%~dp0..\..\.."
set "GCC=C:\msys64\ucrt64\bin\gcc.exe"
set "OUTDIR=uxb\dist\runtime_ext"
if not exist "%GCC%" (
  echo ERROR: MSYS2 UCRT64 gcc not found.
  exit /b 2
)
call uxb\runtime_ext\uxstats\build_uxstats_dll.bat
if errorlevel 1 exit /b 1
"%GCC%" -O2 -std=c99 -Iuxb\runtime_ext\uxstats -o "%OUTDIR%\uxstats_dll_probe.exe" "uxb\tests\uxstats\uxstats_dll_probe.c" -L"%OUTDIR%" -luxstats -lm
if errorlevel 1 (
  echo ERROR: uxstats probe build failed.
  exit /b 1
)
set "PATH=%CD%\%OUTDIR%;C:\msys64\ucrt64\bin;%PATH%"
"%OUTDIR%\uxstats_dll_probe.exe"
endlocal
