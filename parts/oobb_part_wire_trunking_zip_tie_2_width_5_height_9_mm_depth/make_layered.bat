@echo off
setlocal
python "%~dp0..\..\action_make_layered.py" "%~dp0."
if errorlevel 1 (
    if not defined CI pause
    exit /b 1
)
