@echo off
setlocal EnableExtensions
pushd "%~dp0\..\.."
if errorlevel 1 exit /b 1
call "%~dp0interop\toolchain.env.bat"
if errorlevel 1 exit /b 1
"%UXB_LINK_CMD%" @"%~dp0program_link_args.rsp" -o "%~dp0program.exe"
if errorlevel 1 (
  popd
  exit /b 1
)
copy /Y "C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\build\compiler\uxb_runtime.dll" "%~dp0uxb_runtime.dll" >nul
if errorlevel 1 (
  echo [x64-build] cannot copy native dependency: uxb_runtime.dll
  popd
  exit /b 1
)
copy /Y "C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\dist\runtime_ext\libwinpthread-1.dll" "%~dp0libwinpthread-1.dll" >nul
if errorlevel 1 (
  echo [x64-build] cannot copy native dependency: libwinpthread-1.dll
  popd
  exit /b 1
)
"%UXB_CC_CMD%" -O2 -static-libgcc -municode "%~dp0uxb_loader_probe.c" -o "%~dp0uxb_loader_probe.exe"
if errorlevel 1 (
  popd
  exit /b 1
)
"%~dp0uxb_loader_probe.exe" "%~dp0uxb_runtime.dll"
if errorlevel 1 (
  popd
  exit /b 1
)
echo [x64-build] link complete: %~dp0program.exe
popd
exit /b 0
