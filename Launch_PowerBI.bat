@echo off
title TradeSight Export Analytics - Power BI Launcher
echo ==============================================================================
echo Launching TradeSight Export Analytics in Microsoft Power BI Desktop...
echo ==============================================================================

:: 1. Terminate any stuck background processes
taskkill /F /IM PBIDesktop.exe /T >nul 2>&1
taskkill /F /IM msmdsrv.exe /T >nul 2>&1

:: 2. Launch the Power BI Project
start "" "%LOCALAPPDATA%\Microsoft\WindowsApps\PBIDesktopStore.exe" "%~dp0powerbi\TradeSight_Analytics.pbip"

echo.
echo Power BI Desktop launched successfully with TradeSight_Analytics.pbip!
echo If the startup window appears, click anywhere on the canvas or Open.
echo.
timeout /t 5 >nul
