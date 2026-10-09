# Project 4, ASCII ART: Convert images into ASCII art. check README.md for more information.
# 10/5/26
# Kingsley Wickstrom

from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError
# image for reading image initially
# imageops for extra inversion feature
# UnidentifiedImageError for extra error handler

ASCII_char = "@%#*+=-:. "
proj_dir = Path(__file__).resolve().parent 
# This one needs a bit of explanation:
# _file_ is the path to the current Python file
# which is turned into a Path object with Path()
# and then made absolute with .resolve()
# with .parent returning the parent directory
img_dir = proj_dir / "Images" # all these 
# / operations create paths relative to the 
# proj_dir, the folder of this project
ASCII_res_dir = proj_dir / "ASCII results"
inv_res_dir = proj_dir / "ASCII Inverted results"


def resolve_image_path(image_name: str) -> Path:
    """Find a named image in Images, or accept an explicit image path."""
    requested_path = Path(image_name)
    if requested_path.is_absolute():
        return requested_path

    if requested_path.parent != Path("."):
        return proj_dir / requested_path

    images_path = img_dir / requested_path
    if images_path.exists():
        return images_path
    return proj_dir / requested_path


def img_to_ascii(
    image_path: str | Path, width: int = 100, invert: bool = False):
    """Convert an image to ASCII art at the requested character width."""
    with Image.open(image_path) as original:
        grayscale = original.convert("L")
        if invert:
            grayscale = ImageOps.invert(grayscale)
        height = max(1, round(width * grayscale.height / grayscale.width * 0.55))
        resized = grayscale.resize((width, height), Image.Resampling.LANCZOS)

    pixels = resized.tobytes()
    last_character = len(ASCII_char) - 1
    rows = [
        "".join(
            ASCII_char[pixel * last_character // 255]
            for pixel in pixels[start : start + width]
        )
        for start in range(0, len(pixels), width)
    ]
    return "\n".join(rows)


def main() -> None:
    image_name = input("Enter the image filename from Images, or a path: ").strip()
    if not image_name:
        print("Error: please enter an image path.")
        return
    image_path = resolve_image_path(image_name)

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
    invert = input("Would you like to see it inverted? (y/n): ").strip().lower()
    is_inverted = invert == "y"
    if is_inverted:
        try:
            art = img_to_ascii(image_path, width, invert=True)
        except (UnidentifiedImageError, OSError) as error:
            print(f"Error: could not invert the image: {error}")
            return
        print("\nInverted version:\n" + art)

    save = input("Save to file? (y/n): ").strip().lower()
    if save == "y":
        source = Path(image_name)
        results_dir = inv_res_dir if is_inverted else ASCII_res_dir
        suffix = "_inverted" if is_inverted else ""
        output_path = results_dir / f"{source.stem}{suffix}_asciiart.txt"
        try:
            results_dir.mkdir(parents=True, exist_ok=True)
            output_path.write_text(art + "\n", encoding="utf-8")
        except OSError as error:
            print(f"Error: could not save ASCII art: {error}")
            return
        print(f"ASCII art saved to {output_path}")

if __name__ == "__main__":
    main()