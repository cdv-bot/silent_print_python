import win32print


def on_print_raw(printer_name: str, raw_bytes: bytes):
    try:
        hPrinter = win32print.OpenPrinter(printer_name)
        try:
            job_info = (
                "Python Raw Print Job",
                None,
                "RAW",
            )
            win32print.StartDocPrinter(hPrinter, 1, job_info)

            win32print.StartPagePrinter(hPrinter)
            win32print.WritePrinter(hPrinter, raw_bytes)
            win32print.EndPagePrinter(hPrinter)

            win32print.EndDocPrinter(hPrinter)
            print("✅ Đã gửi lệnh in RAW thành công.")
        finally:
            win32print.ClosePrinter(hPrinter)

    except Exception as e:
        print(f"❌ Lỗi khi in: {e}")
