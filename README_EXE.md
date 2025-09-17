# Silent Printer - Executable Version

## 📦 Build thành công!

File executable đã được tạo với icon tùy chỉnh:
- **Phiên bản System Tray**: `dist/SilentPrinter_Tray.exe` 🎯 (chạy ở góc phải Windows)
- **Phiên bản chính**: `dist/SilentPrinter_Final.exe` ✨ (có icon)
- **Phiên bản cũ**: `dist/SilentPrinter.exe` (không icon)
- **Phiên bản debug**: `dist/SilentPrinter_Debug.exe` (có console)

## 🚀 Cách sử dụng:

### 1. Khởi động Server
```bash
cd server
node server.js
```

### 2. Chạy Silent Printer

**Phiên bản System Tray (Khuyến nghị):**
```bash
dist\SilentPrinter_Tray.exe
```
*Chạy ở background với icon ở góc phải Windows 🎯*

**Phiên bản thường:**
```bash
dist\SilentPrinter_Final.exe
```
*File exe có icon máy in đẹp 🎨*

### 3. Sử dụng Web Interface
- Mở trình duyệt: `http://localhost:3000`
- Chọn máy in từ danh sách
- Nhập nội dung cần in
- Nhấn nút "In"

## 📁 Cấu trúc sau khi build:

```
d:/print/
├── dist/
│   ├── SilentPrinter_Final.exe    # 🎯 File executable chính (có icon)
│   ├── SilentPrinter.exe          # File executable cũ
│   └── SilentPrinter_Debug.exe    # Version debug (có console)
├── server/                        # Server Node.js
│   ├── server.js
│   ├── package.json
│   └── package-lock.json
├── client.html                    # Web interface
├── silent_print.py               # Source Python (để tham khảo)
├── silent_print_tray.py          # Script Python với System Tray
├── printer_icon.ico              # 🎨 Icon tùy chỉnh
├── printer_icon.svg              # Icon vector gốc
├── create_icon.py                # Script tạo icon
├── build_exe.bat                 # Script build cơ bản
├── build_final.bat               # Script build với icon
├── build_tray.bat                # Script build System Tray
├── build_debug.bat               # Script build debug
└── README_EXE.md                 # Hướng dẫn này
```

## ⚡ Tính năng:

- ✅ **Standalone executable** - Không cần cài Python
- ✅ **Custom icon** - Icon máy in đẹp và chuyên nghiệp 🎨
- ✅ **System Tray** - Chạy ở background với icon ở góc phải Windows 🎯
- ✅ **Socket.IO integration** - Kết nối real-time với server
- ✅ **Windows printer support** - Hỗ trợ tất cả máy in Windows
- ✅ **Silent printing** - In không hiển thị dialog
- ✅ **Web interface** - Giao diện web thân thiện

## 🔧 Rebuild (nếu cần):

```bash
# Build System Tray (khuyến nghị nhất)
.\build_tray.bat

# Build với icon
.\build_final.bat

# Build debug (có console để debug)
.\build_debug.bat

# Build cơ bản (không icon)
.\build_exe.bat

# Manual System Tray
pyinstaller --onefile --noconsole --icon="printer_icon.ico" --name="SilentPrinter_Tray" silent_print_tray.py

# Manual với icon
pyinstaller --onefile --noconsole --icon="printer_icon.ico" --name="SilentPrinter_Final" silent_print.py
```

## 📝 Lưu ý:

1. **Server phải chạy trước** khi khởi động SilentPrinter.exe
2. **Firewall**: Có thể cần cho phép kết nối port 3000
3. **Antivirus**: Một số antivirus có thể cảnh báo file exe mới build

## 🎯 Workflow hoàn chỉnh:

1. `cd server && node server.js` (Terminal 1)
2. `dist\SilentPrinter_Tray.exe` 🎯 (System Tray)
3. Mở `http://localhost:3000` trong browser
4. Sử dụng web interface để in

**Chúc mừng! Bạn đã có một ứng dụng in hoàn chỉnh! 🎉**