@echo off
rem IPAM portable EXE build (PyInstaller onefile, no console window)
rem Output: dist\IPAM.exe  -> copy to the shared network-drive folder
setlocal
cd /d "%~dp0"
rem Prefer a real install (the "python" on PATH may be the Microsoft Store alias stub)
set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=py"

"%PY%" -m pip install --quiet --upgrade pyinstaller openpyxl || goto :error
"%PY%" -m unittest discover -s tests || goto :error

rem 빌드 설정(제외 모듈·데이터)은 IPAM.spec 에 있다
"%PY%" -m PyInstaller --noconfirm --clean IPAM.spec || goto :error

echo.
echo BUILD OK: %cd%\dist\IPAM.exe
exit /b 0

:error
echo BUILD FAILED
exit /b 1
