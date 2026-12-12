#!/bin/bash
# CanSat 지상국 - macOS 실행 스크립트 (Finder 에서 더블클릭)
# 처음 한 번은 필요한 패키지를 설치하느라 1~2분 걸립니다. 인터넷이 필요합니다.
# 준비물: python.org 에서 받은 Python 3 (Tk 포함). Homebrew Python 이면 brew install python-tk
cd "$(dirname "$0")" || exit 1
VENV="$HOME/.cansat_ground_station_venv"
PY=""
for c in /Library/Frameworks/Python.framework/Versions/Current/bin/python3 /opt/homebrew/bin/python3 /usr/local/bin/python3 /usr/bin/python3; do
  if [ -x "$c" ] && "$c" -c "import tkinter" >/dev/null 2>&1; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "Python 3 (tkinter 포함) 를 찾지 못했어요."
  echo "https://www.python.org/downloads/macos/ 에서 Python 3 를 설치한 뒤 다시 더블클릭하세요."
  read -r -p "엔터를 누르면 닫힙니다..." _
  exit 1
fi
if [ ! -x "$VENV/bin/python" ]; then
  echo "처음 실행: 패키지를 설치합니다..."
  "$PY" -m venv "$VENV" || exit 1
  "$VENV/bin/python" -m pip install --upgrade pip >/dev/null
  "$VENV/bin/python" -m pip install -r requirements.txt || { read -r -p "설치 실패. 인터넷 연결을 확인하세요. 엔터..." _; exit 1; }
fi
exec "$VENV/bin/python" cansat_ground_station.py
