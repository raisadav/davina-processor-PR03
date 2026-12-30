@echo off
rem Peluncur lab PR-03 (Davina). Pemakaian: lab | lab cek | lab uji [cepat] | lab jupyter | lab wave
setlocal
set IMG=hpretl/iic-osic-tools:latest
set MNT=-v "%~dp0.:/foss/designs" -w /foss/designs
docker info >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Docker belum jalan. Buka Docker Desktop, tunggu sampai "Engine running", lalu ulangi.
  if "%~1"=="" pause
  exit /b 1
)
if /i "%~1"=="cek" goto cek
if /i "%~1"=="uji" goto uji
if /i "%~1"=="jupyter" goto jupyter
if /i "%~1"=="wave" goto wave
if not "%~1"=="" (
  echo Pilihan tidak dikenal: %1. Gunakan: lab, lab cek, lab uji, lab jupyter, lab wave
  exit /b 1
)
echo Terminal lab. Folder PR-03 ada di /foss/designs. Ketik exit untuk keluar.
docker run --rm -it %MNT% %IMG% --skip bash
exit /b %errorlevel%
:cek
docker run --rm %MNT% %IMG% --skip bash tools/cek_lingkungan.sh
exit /b %errorlevel%
:uji
docker run --rm %MNT% %IMG% --skip bash tools/uji_semua.sh %2
exit /b %errorlevel%
:jupyter
echo Buka http://127.0.0.1:8888/lab di browser. Berhenti: Ctrl+C lalu y.
docker run --rm -it -p 127.0.0.1:8888:8888 %MNT% %IMG% --skip jupyter-lab --no-browser --ip=0.0.0.0 --port=8888
exit /b %errorlevel%
:wave
echo Desktop untuk GTKWave: buka http://localhost:8080/?password=abc123  Berhenti: Ctrl+C.
docker run --rm -it --security-opt seccomp=unconfined -p 127.0.0.1:8080:80 %MNT% %IMG%
exit /b %errorlevel%
