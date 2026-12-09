@echo off
rem ============================================================
rem  CanSat ground station: build the installer (Setup.exe)
rem  Needs: Python 3.9+ on PATH, Inno Setup 6 (https://jrsoftware.org/isdl.php)
rem  Result: dist\CanSatGroundStation-Setup-1.0.0.exe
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

set "ISCC="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if exist "%LocalAppData%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LocalAppData%\Programs\Inno Setup 6\ISCC.exe"
if exist "%ProgramFiles(x86)%\Inno Setup 7\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 7\ISCC.exe"
if exist "%ProgramFiles%\Inno Setup 7\ISCC.exe" set "ISCC=%ProgramFiles%\Inno Setup 7\ISCC.exe"
if exist "%LocalAppData%\Programs\Inno Setup 7\ISCC.exe" set "ISCC=%LocalAppData%\Programs\Inno Setup 7\ISCC.exe"
if not defined ISCC for /f "delims=" %%i in ('where ISCC 2^>nul') do set "ISCC=%%i"
if not defined ISCC for %%v in (6 7) do for %%k in (HKLM\SOFTWARE\WOW6432Node HKLM\SOFTWARE HKCU\SOFTWARE) do for /f "tokens=2,*" %%a in ('reg query "%%k\Microsoft\Windows\CurrentVersion\Uninstall\Inno Setup %%v_is1" /v InstallLocation 2^>nul ^| find "InstallLocation"') do if exist "%%bISCC.exe" set "ISCC=%%bISCC.exe"
rem Last try: follow the Start Menu shortcut "Inno Setup Compiler" to its folder
if not defined ISCC for /f "delims=" %%i in ('powershell -NoProfile -Command "$s=New-Object -ComObject WScript.Shell; Get-ChildItem -Recurse -Filter *.lnk -Path @([Environment]::GetFolderPath('CommonPrograms'), [Environment]::GetFolderPath('Programs')) -ErrorAction SilentlyContinue | Where-Object { $_.FullName -like '*Inno Setup*' } | ForEach-Object { $d=Split-Path $s.CreateShortcut($_.FullName).TargetPath; $p=Join-Path $d 'ISCC.exe'; if (Test-Path $p) { $p } } | Select-Object -First 1"') do set "ISCC=%%i"
if not defined ISCC (
  echo [ERROR] Inno Setup ISCC.exe not found.
  echo         Install it from https://jrsoftware.org/isdl.php and run this file again.
  echo         If it is installed, open the folder that holds ISCC.exe and
  echo         tell us its path.
  pause
  exit /b 1
)
echo Using Python : %PY%
echo Using ISCC   : "%ISCC%"

echo.
echo [1/3] Installing Python packages...
%PY% -m pip install -r requirements.txt pyinstaller
if errorlevel 1 (
  echo [ERROR] Package install failed. Check the internet connection.
  pause
  exit /b 1
)

echo.
echo [2/3] Building the program (1-3 minutes)...
%PY% -m PyInstaller --noconfirm --clean --onedir --windowed --name CanSatGroundStation --icon icon.ico --add-data "icon.ico;." cansat_ground_station.py
if errorlevel 1 (
  echo [ERROR] Build failed. Read the messages above.
  pause
  exit /b 1
)

echo.
echo [3/3] Making the installer...
"%ISCC%" installer\CanSatGroundStation.iss
if errorlevel 1 (
  echo [ERROR] Installer step failed. Read the messages above.
  pause
  exit /b 1
)

echo.
echo ============================================================
echo  DONE:  dist\CanSatGroundStation-Setup-1.0.0.exe
echo  Copy this file to each laptop and run it to install.
echo ============================================================
if exist "dist" explorer "dist"
pause
exit /b 0
