def convert_printer_data(data):
    result = []
    for item in data:
        result.append(
            {
                "flags": item[0],
                "description": item[1],
                "name": item[2],
                "extra": item[3],
            }
        )
    return result
