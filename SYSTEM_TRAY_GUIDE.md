# 🎯 Hướng dẫn System Tray - Silent Printer

## Tính năng System Tray

Phiên bản `SilentPrinter_Tray.exe` chạy hoàn toàn ở background với icon ở góc phải Windows (System Tray).

### ✨ Tính năng chính

- **🎯 System Tray Icon**: Icon máy in xuất hiện ở góc phải màn hình
- **📱 Notifications**: Thông báo khi in thành công/lỗi
- **🔄 Auto-reconnect**: Tự động kết nối lại khi mất kết nối
- **🎛️ Menu điều khiển**: Chuột phải để xem menu
- **🔇 Silent Mode**: Chạy hoàn toàn im lặng, không có cửa sổ console

### 🎮 Cách sử dụng

#### 1. Khởi động
```bash
# Khởi động server (Terminal 1)
cd server
node server.js

# Chạy System Tray (Terminal 2 hoặc double-click)
dist\SilentPrinter_Tray.exe
```

#### 2. Tìm icon
- Tìm icon máy in ở **góc phải màn hình** (System Tray)
- Icon có hình máy in màu xanh với lightning bolt

#### 3. Menu điều khiển
**Chuột phải** vào icon để xem menu:
- **Trạng thái**: Kiểm tra kết nối hiện tại
- **Kết nối lại**: Thử kết nối lại server
- **Thoát**: Đóng ứng dụng

### 📢 Notifications

Ứng dụng sẽ hiển thị thông báo Windows cho:
- ✅ **Khởi động thành công**: "Silent Printer - Ứng dụng đã khởi động"
- 🔗 **Kết nối thành công**: "Đã kết nối tới server in"
- 📄 **In thành công**: "Đã in tài liệu trên [Tên máy in]"
- ❌ **Lỗi in**: "Không thể in trên [Tên máy in]"
- 🔌 **Mất kết nối**: "Đã mất kết nối với server"

### 🔧 Troubleshooting

#### Icon không xuất hiện
1. Kiểm tra Windows Notification Area Settings
2. Đảm bảo "Show all icons" được bật
3. Restart ứng dụng

#### Không nhận được notifications
1. Kiểm tra Windows Notification Settings
2. Đảm bảo notifications được bật cho ứng dụng
3. Kiểm tra Focus Assist settings

#### Không kết nối được server
1. Đảm bảo server đang chạy: `node server.js`
2. Kiểm tra port 3000 không bị chiếm
3. Sử dụng menu "Kết nối lại"

### 🆚 So sánh các phiên bản

| Tính năng | Tray | Final | Debug |
|-----------|------|-------|-------|
| System Tray | ✅ | ❌ | ❌ |
| Notifications | ✅ | ❌ | ❌ |
| Console Window | ❌ | ❌ | ✅ |
| Custom Icon | ✅ | ✅ | ✅ |
| Background Mode | ✅ | ❌ | ❌ |
| Menu Control | ✅ | ❌ | ❌ |

### 🎨 Icon Design

Icon được thiết kế với:
- **Màu chủ đạo**: Xanh Windows (#0078D7)
- **Hình dạng**: Máy in với giấy
- **Chi tiết**: Lightning bolt (biểu tượng in nhanh)
- **Kích thước**: 64x64 pixels, hỗ trợ nhiều độ phân giải

### 🚀 Khuyến nghị

**Sử dụng `SilentPrinter_Tray.exe` làm phiên bản chính** vì:
- Không chiếm không gian màn hình
- Dễ dàng kiểm soát qua System Tray
- Nhận thông báo real-time
- Trải nghiệm người dùng tốt nhất

---

*Tạo bởi Silent Printer System - Phiên bản System Tray 🎯*