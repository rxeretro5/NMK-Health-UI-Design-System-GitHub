@echo off
setlocal
set "NMK_PY=%~dp0.venv\Scripts\python.exe"
if exist "%NMK_PY%" goto run
if not defined VIRTUAL_ENV goto fallback
set "NMK_PY=%VIRTUAL_ENV%\Scripts\python.exe"
if exist "%NMK_PY%" goto run
:fallback
set "NMK_PY=py"
:run
"%NMK_PY%" "%~dp0templates\premium_desktop\main.py"
set "NMK_EXIT=%ERRORLEVEL%"
if "%NMK_EXIT%"=="0" exit /b 0
echo Premium demo failed ^(exit %NMK_EXIT%^). See documentation\v1.1-th.html for setup.
pause
exit /b %NMK_EXIT%

