import pystray
from utils.connect_socket import connect_socket
from utils.create_icon_image import create_icon_image


class SilentPrinterTray:
    def __init__(self):
        self.socket_io = None
        self.icon = None
        self.running = True
        self.socket_thread = None

    # show status of socket connection
    def show_status(self, icon):
        if self.socket_io and self.socket_io.connected:
            icon.notify("Trạng thái", "Đang kết nối và hoạt động bình thường")
        else:
            icon.notify("Trạng thái", "Chưa kết nối hoặc đã mất kết nối")

    # reconnect socket
    def reconnect(self, icon, item):
        try:
            if self.socket_io and self.socket_io.connected:
                self.socket_io.disconnect()
            connect_socket(self)
            icon.notify("Kết nối lại", "Đang thử kết nối lại...")
        except Exception as e:
            icon.notify("Lỗi", f"Không thể kết nối lại: {e}")

    # exit app
    def quit_app(self, icon, item):
        if self.socket_io and self.socket_io.connected:
            try:
                self.socket_io.disconnect()
            except Exception:
                pass

        icon.stop()

    def run(self):
        image = create_icon_image()
        status = (
            "Đang kết nối"
            if self.socket_io and self.socket_io.connected
            else "Chưa kết nối"
        )
        menu = pystray.Menu(
            pystray.MenuItem(lambda text: f"Trạng thái: {'Đã kết nối' if self.socket_io and self.socket_io.connected else 'Chưa kết nối'}", self.show_status),
            pystray.MenuItem("Kết nối lại", self.reconnect),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Thoát", self.quit_app),
        )

        self.icon = pystray.Icon(
            "SilentPrinter", image, "Silent Printer - Đang chạy", menu
        )

        connect_socket(self)
        self.icon.run()


if __name__ == "__main__":
    app = SilentPrinterTray()
    app.run()
