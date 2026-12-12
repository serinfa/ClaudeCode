#!/bin/bash
# CanSat 지상국 - 크롬북(Linux 개발 환경) / 리눅스 실행 스크립트
#   터미널에서:  bash run_linux.sh
# 처음 한 번은 패키지를 설치합니다 (인터넷 필요, 비밀번호를 물을 수 있음).
cd "$(dirname "$0")" || exit 1
if ! python3 -c "import tkinter, matplotlib, PIL" >/dev/null 2>&1; then
  echo "처음 실행: 필요한 패키지를 설치합니다..."
  sudo apt-get update && sudo apt-get install -y python3-tk python3-matplotlib python3-pil python3-pil.imagetk fonts-noto-cjk || exit 1
fi
exec python3 cansat_ground_station.py
