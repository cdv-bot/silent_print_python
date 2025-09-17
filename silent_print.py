from email import message
import win32print
import win32ui
import socketio
import threading
import time
from utils.convert_printer_data import convert_printer_data
from utils.on_print_raw import on_print_raw
from utils.on_print_driver import on_print_driver
from utils.get_list_device_print import get_list_device_print


HOST = "localhost"
PORT = 3000


def connect_socket():
    sio = socketio.Client()

    @sio.event
    def connect():
        print("✅ Đã kết nối tới server")

    @sio.on("execute_print_job")
    def on_execute_print_job(data):
        print(data)
        print_content = data["content"]
        print_name = data["printName"]
        type = data["type"]
        if type == "raw":
            on_print_raw(print_name, print_content.encode("cp1258"))
        else:
            on_print_driver(print_name, print_content)

    @sio.on("response_printer_list")
    def on_response_printer_list(data):
        printers = get_list_device_print()
        sio.emit("broadcast_all_devices", printers)

    @sio.event
    def disconnect():
        print("❌ Mất kết nối với server")

    try:
        sio.connect("http://localhost:3000")
        print("🕐 Đang chờ tin nhắn... Nhấn Ctrl+C để thoát.")

        t = threading.Thread(target=sio.wait, daemon=True)
        t.start()

        while t.is_alive():
            time.sleep(0.2)

    except KeyboardInterrupt:
        print("\n🛑 Đã nhấn Ctrl+C. Đang ngắt kết nối...")
    except Exception as e:
        print("❌ Lỗi khi kết nối:", e)
    finally:
        if sio.connected:
            try:
                sio.disconnect()
            except Exception:
                pass
        print("👋 Đã thoát.")


if __name__ == "__main__":
    connect_socket()
    # get_device_print()
