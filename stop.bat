@echo off
echo Stopping MLFlow Hub...
taskkill /F /FI "WINDOWTITLE eq MLFlow Hub Backend" >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq MLFlow Hub Frontend" >nul 2>&1
taskkill /F /IM uvicorn.exe >nul 2>&1
taskkill /F /IM node.exe /FI "WINDOWTITLE eq MLFlow Hub*" >nul 2>&1
echo Done. All servers stopped.
pause
