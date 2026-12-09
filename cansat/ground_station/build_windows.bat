@echo off
rem ============================================================
rem  CanSat ground station: build a single Windows program (.exe)
rem  Double-click this file. Result: dist\CanSatGroundStation.exe
rem  Needs: Python 3.9+ (tick "Add python.exe to PATH" when installing)
rem  This file is ASCII only, on purpose: Windows cmd misreads batch
rem  files that hold Korean (UTF-8) text and runs broken fragments.
rem ============================================================
setlocal
cd /d "%~dp0"

set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
  echo [ERROR] Python not found.
  echo         Install it from https://www.python.org/downloads/
  echo         and tick "Add python.exe to PATH" during setup.
  pause
  exit /b 1
)

echo [1/2] Installing Python packages...
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt pyinstaller
if errorlevel 1 (
  echo [ERROR] Package install failed. Check the internet connection.
  pause
  exit /b 1
)

echo.
echo [2/2] Building the exe (1-3 minutes)...
%PY% -m PyInstaller --noconfirm --clean --onefile --windowed --name CanSatGroundStation --icon icon.ico --add-data "icon.ico;." cansat_ground_station.py
if errorlevel 1 (
  echo [ERROR] Build failed. Read the messages above.
  pause
  exit /b 1
)

echo.
echo ============================================================
echo  DONE:  dist\CanSatGroundStation.exe
echo  This one exe runs on PCs without Python.
echo  Logs are saved in Documents\CanSat_logs.
echo ============================================================
explorer dist
pause
