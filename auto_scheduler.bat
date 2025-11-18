@echo off
echo ====================================
echo   LPU Automated Class Scheduler
echo ====================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Show current schedule
echo 📅 Checking your class schedule...
python test_schedule.py
echo.

REM Ask user which mode to run
set /p "choice=Choose mode (1=Auto Scheduler, 2=Manual Join, 3=Exit): "

if "%choice%"=="1" (
    echo.
    echo 🤖 Starting automatic scheduler...
    echo Press Ctrl+C to stop
    python precise_join.py
) else if "%choice%"=="2" (
    echo.
    echo 🔧 Starting manual join...
    python precise_join.py manual
) else if "%choice%"=="3" (
    echo Goodbye!
    exit /b 0
) else (
    echo Invalid choice. Please run the script again.
)

echo.
pause