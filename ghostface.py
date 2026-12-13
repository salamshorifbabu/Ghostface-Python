from PIL import Image

# Characters used to create the digital portrait
ASCII_CHARS = “@%#*+=-:. “

def create_ascii(image_path, width=100):
    image = Image.open(image_path).convert(“L”)

    height = int(image.height * width / image.width / 2)
    image = image.resize((width, height))

    pixels = image.getdata()

    ascii_art = “”.join(
        ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
        for pixel in pixels
    )

    lines = [
        ascii_art[i:i + width]
        for i in range(0, len(ascii_art), width)
    ]

    return “\n”.join(lines)


if __name__ == “__main__”:
    art = create_ascii(“ghostface.jpg”)

    print(art)

    with open(“ghostface_art.txt”, “w”) as file:
        file.write(art)

    print(“\nGhostface ASCII art created!”)
