@echo off
echo ========================================
echo Building Silent Printer for Windows 7
echo ========================================

REM Clean previous builds
if exist "dist\SilentPrinter_Win7.exe" del "dist\SilentPrinter_Win7.exe"
if exist "build\SilentPrinter_Win7" rmdir /s /q "build\SilentPrinter_Win7"

echo Building executable for Windows 7 compatibility...

REM Build with Windows 7 compatibility flags
pyinstaller ^
    --onefile ^
    --noconsole ^
    --icon="printer_icon.ico" ^
    --name="SilentPrinter_Win7" ^
    --distpath="dist" ^
    --workpath="build" ^
    --specpath="build" ^
    --target-architecture=x86_64 ^
    --exclude-module=tkinter ^
    --exclude-module=matplotlib ^
    --exclude-module=IPython ^
    --hidden-import=win32print ^
    --hidden-import=win32ui ^
    --hidden-import=win32con ^
    --hidden-import=pystray ^
    --hidden-import=PIL ^
    --hidden-import=socketio ^
    --hidden-import=engineio ^
    --runtime-hook=win7_hook.py ^
    silent_print_final.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo Build successful for Windows 7! 🎉
    echo ========================================
    echo.
    echo File created: dist\SilentPrinter_Win7.exe
    echo Compatible with: Windows 7, 8, 10, 11
    echo.
    echo Features:
    echo - System tray icon 🎯 góc phải Windows
    echo - Menu chuột phải: Trạng thái, Kết nối lại, Thoát
    echo - Notifications khi in thành công/lỗi
    echo - Chạy hoàn toàn ở background
    echo - Tương thích Windows 7+
    echo.
    echo Cách sử dụng:
    echo 1. Khởi động server: cd server ^&^& node server.js
    echo 2. Chạy exe: dist\SilentPrinter_Win7.exe
    echo 3. Tìm icon ở system tray ^(góc phải màn hình^)
    echo 4. Chuột phải vào icon để xem menu
    echo.
) else (
    echo.
    echo ========================================
    echo Build failed! ❌
    echo ========================================
    echo Please check the error messages above.
)

pause