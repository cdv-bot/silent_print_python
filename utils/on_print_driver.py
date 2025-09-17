import win32ui


def on_print_driver(printer_name: str, text: str):
    print(f"Máy in chọn: {printer_name}")
    pdc = win32ui.CreateDC()
    pdc.CreatePrinterDC(printer_name)

    pdc.StartDoc("Silent Job")
    pdc.StartPage()

    y = 100
    for line in text.splitlines():
        pdc.TextOut(100, y, line)
        y += 100

    # Kết thúc
    pdc.EndPage()
    pdc.EndDoc()
    pdc.DeleteDC()

    print(f"✅ Đã gửi nội dung đến máy in: {printer_name}")
