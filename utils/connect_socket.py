import socketio
import threading

from utils.on_print_raw import on_print_raw
from utils.on_print_driver import on_print_driver
from utils.get_list_device_print import get_list_device_print

HOST_URL = "https://silent-print-server.onrender.com"


def connect_socket(self):
    self.socket_io = socketio.Client()

    @self.socket_io.event
    def connect():
        self.icon.notify("Kết nối thành công!", "Đã kết nối tới server")
        print("✅ Đã kết nối tới server")

    @self.socket_io.on("execute_print_job")
    def on_execute_print_job(data):
        print(data)
        print_content = data["content"]
        print_name = data["printName"]
        type = data["type"]
        if type == "raw":
            on_print_raw(print_name, print_content.encode("cp1258"))
        else:
            on_print_driver(print_name, print_content)

    @self.socket_io.on("response_printer_list")
    def on_response_printer_list(data):
        printers = get_list_device_print()
        self.socket_io.emit("broadcast_all_devices", printers)

    @self.socket_io.event
    def disconnect():
        print("❌ Mất kết nối với server")
        if self.icon:
            self.icon.notify("Mất kết nối!", "Đã mất kết nối với server")

    try:
        self.socket_io.connect(HOST_URL)
        self.socket_thread = threading.Thread(target=self.socket_io.wait, daemon=True)
        self.socket_thread.start()
    except Exception as e:
        print("❌ Lỗi khi kết nối:", e)
        if self.icon:
            self.icon.notify("Lỗi kết nối!", f"Không thể kết nối: {e}")
