import win32print
from utils.convert_printer_data import convert_printer_data


def get_list_device_print():
    printers = win32print.EnumPrinters(
        win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS
    )
    return convert_printer_data(printers)
