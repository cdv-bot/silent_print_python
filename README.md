# Silent Printer Socket System

Hệ thống in ấn thông qua Socket.IO với giao diện web để quản lý và kiểm tra máy in.

## Cấu trúc dự án

```
print/
├── server.js              # Node.js server với Socket.IO
├── printer_bridge.py      # Python bridge kết nối với silent_printer
├── silent_printer.py      # Tool in ấn chính
├── package.json           # Dependencies Node.js
├── requirements.txt       # Dependencies Python
├── start.bat             # File khởi chạy nhanh
├── example_usage.py      # Ví dụ sử dụng silent_printer
└── public/
    └── index.html        # Giao diện web client
```

## Yêu cầu hệ thống

- **Node.js** >= 14.0.0
- **Python** >= 3.6
- **Windows** (do sử dụng win32print)
- Máy in đã được cài đặt và kết nối

## Cài đặt

### 1. Cài đặt Python dependencies
```bash
pip install pywin32
# hoặc
pip install -r requirements.txt
```

### 2. Cài đặt Node.js dependencies
```bash
npm install
```

## Cách chạy

### Cách 1: Sử dụng file khởi chạy (Khuyến nghị)
```bash
start.bat
```

### Cách 2: Chạy thủ công
```bash
node server.js
```

Sau đó mở trình duyệt tại: http://localhost:3000

## Sử dụng

1. **Kết nối**: Mở trình duyệt tại http://localhost:3000
2. **Chọn máy in**: Click "Lấy danh sách máy in" để xem các máy in có sẵn
3. **Thiết lập máy in**: Chọn máy in từ dropdown và click "Thiết lập máy in"
4. **In thử nghiệm**: Nhập nội dung và click "In thử nghiệm"
5. **Theo dõi**: Xem log hoạt động trong phần "Nhật ký hoạt động"

## Tính năng

- ✅ Giao diện web thân thiện
- ✅ Kết nối real-time qua Socket.IO
- ✅ Quản lý danh sách máy in
- ✅ In thử nghiệm với nội dung tùy chỉnh
- ✅ Theo dõi trạng thái máy in
- ✅ Log hoạt động chi tiết
- ✅ Hỗ trợ tiếng Việt

## API Socket Events

### Client → Server
- `get-printers`: Lấy danh sách máy in
- `set-printer`: Thiết lập máy in mặc định
- `test-print`: In thử nghiệm
- `get-status`: Lấy trạng thái máy in

### Server → Client
- `printers-list`: Danh sách máy in
- `printer-set`: Xác nhận thiết lập máy in
- `print-result`: Kết quả in ấn
- `printer-status`: Trạng thái máy in
- `error`: Thông báo lỗi

## Xử lý lỗi thường gặp

### Lỗi: "Module 'win32print' not found"
```bash
pip install pywin32
```

### Lỗi: "Access denied" khi in
- Chạy với quyền Administrator
- Kiểm tra máy in đã được chia sẻ

### Lỗi: "Port 3000 already in use"
- Đóng các ứng dụng đang sử dụng port 3000
- Hoặc thay đổi port trong server.js

### Máy in không hiển thị
- Kiểm tra máy in đã được cài đặt
- Kiểm tra driver máy in
- Restart Windows Print Spooler service

## Phát triển

Để phát triển thêm tính năng:

1. **Thêm lệnh mới**: Sửa đổi `printer_bridge.py`
2. **Thêm UI**: Sửa đổi `public/index.html`
3. **Thêm Socket events**: Sửa đổi `server.js`

## Giấy phép

MIT License - Xem file LICENSE để biết thêm chi tiết.