@echo off
echo 🎯 Building Silent Printer with Custom Icon...

REM Change to project directory
cd /d "d:\print"

REM Clean old builds
echo 🧹 Cleaning old builds...
if exist "dist\SilentPrinter_Final.exe" del "dist\SilentPrinter_Final.exe"

REM Create dist folder if not exists
if not exist "dist" mkdir dist

REM Build with PyInstaller (with custom icon)
echo 🎨 Building with custom printer icon...
pyinstaller --onefile --noconsole --icon="printer_icon.ico" --name="SilentPrinter_Final" --distpath="dist" --workpath="build" --specpath="build" silent_print_final.py

REM Check if build was successful
if exist "dist\SilentPrinter_Final.exe" (
    echo ✅ Build successful with icon! 
    echo 📁 File created: dist\SilentPrinter_Final.exe
    echo 🎨 Icon: Custom printer icon included
    echo.
    echo 🚀 To use:
    echo 1. Start server: cd server ^&^& node server.js
    echo 2. Run: dist\SilentPrinter_Final.exe
    echo 3. Open browser: http://localhost:3000
    echo.
    echo 💡 The exe runs silently in background and connects to server
) else (
    echo ❌ Build failed!
    echo Check the output above for errors.
)

echo.
echo Press any key to exit...
pause >nul