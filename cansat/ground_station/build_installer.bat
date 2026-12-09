@echo off
rem ============================================================
rem  CanSat ground station: build the installer (Setup.exe)
rem  Needs: Python 3.9+ on PATH, Inno Setup 6 (https://jrsoftware.org/isdl.php)
rem  Result: dist\CanSatGroundStation-Setup-1.0.0.exe
rem  Keep comments ASCII: Korean text in rem lines after "chcp 65001"
rem  makes cmd misread the file and run pieces of the comments.
rem ============================================================
chcp 65001 > nul
cd /d "%~dp0"

set PY=
where py >nul 2>nul && set PY=py -3
if not defined PY (
  where python >nul 2>nul && set PY=python
)
if not defined PY (
  echo [오류] Python 을 찾을 수 없습니다. python.org 에서 설치하고 "Add python.exe to PATH" 를 체크하세요.
  pause
  exit /b 1
)

set ISCC=
for %%v in (6 7) do (
  if exist "%ProgramFiles(x86)%\Inno Setup %%v\ISCC.exe" set ISCC="%ProgramFiles(x86)%\Inno Setup %%v\ISCC.exe"
  if exist "%ProgramFiles%\Inno Setup %%v\ISCC.exe" set ISCC="%ProgramFiles%\Inno Setup %%v\ISCC.exe"
  if exist "%LocalAppData%\Programs\Inno Setup %%v\ISCC.exe" set ISCC="%LocalAppData%\Programs\Inno Setup %%v\ISCC.exe"
)
if not defined ISCC (
  for /f "delims=" %%i in ('where ISCC 2^>nul') do set ISCC="%%i"
)
if not defined ISCC (
  for %%k in (HKLM\SOFTWARE\WOW6432Node HKLM\SOFTWARE HKCU\SOFTWARE) do (
    for /f "tokens=2,*" %%a in ('reg query "%%k\Microsoft\Windows\CurrentVersion\Uninstall\Inno Setup 6_is1" /v InstallLocation 2^>nul ^| find "InstallLocation"') do (
      if exist "%%bISCC.exe" set ISCC="%%bISCC.exe"
    )
  )
)
if not defined ISCC (
  echo [오류] Inno Setup 6 을 찾을 수 없습니다.
  echo        https://jrsoftware.org/isdl.php 에서 설치한 뒤 다시 실행하세요.
  pause
  exit /b 1
)

echo [1/3] 필요한 패키지 설치 중...
%PY% -m pip install -r requirements.txt pyinstaller
if errorlevel 1 goto fail

echo [2/3] 프로그램 빌드 중... (1~3분)
%PY% -m PyInstaller --noconfirm --clean --onedir --windowed ^
  --name CanSatGroundStation ^
  --icon icon.ico ^
  --add-data "icon.ico;." ^
  cansat_ground_station.py
if errorlevel 1 goto fail

echo [3/3] 설치 프로그램 만드는 중...
%ISCC% installer\CanSatGroundStation.iss
if errorlevel 1 goto fail

echo.
echo ============================================================
echo  완료!  dist\CanSatGroundStation-Setup-1.0.0.exe
echo  이 파일을 다른 PC 로 복사해서 실행하면 설치됩니다.
echo ============================================================
explorer dist
pause
exit /b 0

:fail
echo [오류] 실패했습니다. 위의 메시지를 확인하세요.
pause
exit /b 1
