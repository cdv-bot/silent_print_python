from PIL import Image, ImageDraw


def create_icon_image():
    width = 64
    height = 64
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Vẽ hình chữ nhật màu xanh (máy in)
    draw.rectangle(
        [8, 16, 56, 40], fill=(0, 120, 215, 255), outline=(0, 80, 160, 255), width=2
    )

    # Vẽ giấy
    draw.rectangle(
        [12, 8, 52, 16],
        fill=(255, 255, 255, 255),
        outline=(200, 200, 200, 255),
        width=1,
    )

    # Vẽ lightning bolt (in)
    points = [(32, 44), (28, 52), (36, 52), (32, 60)]
    draw.polygon(points, fill=(255, 215, 0, 255))

    return image
