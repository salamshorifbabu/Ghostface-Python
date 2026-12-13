from PIL import Image

ASCII_CHARS = “@#W$9876543210?!abc;:+=-,._ “

def create_ghostface(image_path, width=120):
    image = Image.open(image_path).convert(“L”)

    height = int(image.height * width / image.width * 0.5)
    image = image.resize((width, height))

    pixels = image.getdata()

    characters = “”.join(
        ASCII_CHARS[pixel * (len(ASCII_CHARS) - 1) // 255]
        for pixel in pixels
    )

    lines = [
        characters[i:i + width]
        for i in range(0, len(characters), width)
    ]

    return “\n”.join(lines)


if __name__ == “__main__”:
    try:
        art = create_ghostface(“rob-griffin-gkzJ8BnGZo-unsplash.jpg”))

        print(art)

        with open(“ghostface_art.txt”, “w”) as file:
            file.write(art)

        print(“\nGhostface artwork created!”)

    except FileNotFoundError:
        print(“Please add an image named ghostface.jpg!”)
