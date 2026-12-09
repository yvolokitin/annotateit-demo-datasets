@echo off
set "VIEWER=%~dp0..\..\AnnotateIt_npm\scripts\ome-zarr-viewer\launch.ps1"
if not exist "%VIEWER%" (
  echo Viewer source not found. Keep AnnotateIt_npm and annotateit-demo-datasets side by side.
  pause
  exit /b 1
)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%VIEWER%" -DatasetPack "%~dp0ome-zarr-v1"
if errorlevel 1 pause
