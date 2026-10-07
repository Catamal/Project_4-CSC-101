"""Convert an image into printable ASCII art."""

# Projet 4, ASCII ART: Convert images into ASCII art.
# 10/5/26
# Kingsley Wickstrom

from pathlib import Path

from PIL import Image, UnidentifiedImageError


ASCII_CHARS = "@%#*+=-:. "


def img_to_ascii(image_path: str | Path, width: int = 100) -> str:
    """Convert an image to ASCII art at the requested character width."""
    with Image.open(image_path) as original:
        grayscale = original.convert("L")
        height = max(1, round(width * grayscale.height / grayscale.width * 0.55))
        resized = grayscale.resize((width, height), Image.Resampling.LANCZOS)

    pixels = list(resized.getdata())
    last_character = len(ASCII_CHARS) - 1
    rows = [
        "".join(
            ASCII_CHARS[pixel * last_character // 255]
            for pixel in pixels[start : start + width]
        )
        for start in range(0, len(pixels), width)
    ]
    return "\n".join(rows)


def main() -> None:
    image_path = input("Enter the path to the image: ").strip()
    if not image_path:
        print("Error: please enter an image path.")
        return

    width_text = input("Enter the desired width (default: 100): ").strip()
    try:
        width = int(width_text) if width_text else 100
        if width <= 0:
            raise ValueError
    except ValueError:
        print("Error: width must be a positive whole number.")
        return

    try:
        art = img_to_ascii(image_path, width)
    except FileNotFoundError:
        print(f"Error: image file not found: {image_path}")
        return
    except (UnidentifiedImageError, OSError) as error:
        print(f"Error: could not read the image: {error}")
        return

    print("\n" + art)
    save = input("Save to file? (y/n): ").strip().lower()
    if save == "y":
        source = Path(image_path)
        output_path = source.with_name(f"{source.stem}_asciiart.txt")
        try:
            output_path.write_text(art + "\n", encoding="utf-8")
        except OSError as error:
            print(f"Error: could not save ASCII art: {error}")
            return
        print(f"ASCII art saved to {output_path}")


if __name__ == "__main__":
    main()
