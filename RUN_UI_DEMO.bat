@echo off
setlocal
set "NMK_PY=%~dp0.venv\Scripts\python.exe"
if exist "%NMK_PY%" goto run
set "NMK_PY=py"
where py >nul 2>&1
if not errorlevel 1 goto run
set "NMK_PY=python"
:run
"%NMK_PY%" "%~dp0templates\dashboard\main.py" %*
if errorlevel 1 (
  echo See documentation\guide-th.html for Python and PySide6 setup.
  pause
  exit /b 1
)

