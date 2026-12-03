@echo off
setlocal
set "NMK_PY=%~dp0.venv\Scripts\python.exe"
if exist "%NMK_PY%" goto run
set "NMK_PY=py"
where py >nul 2>&1
if not errorlevel 1 goto run
set "NMK_PY=python"
:run
"%NMK_PY%" "%~dp0tests\validate.py" %*
set "NMK_RESULT=%errorlevel%"
pause
exit /b %NMK_RESULT%

