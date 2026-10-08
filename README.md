# Project 4: ASCII Art Maker

This program converts an image into text-based ASCII art. It turns the image
into grayscale, resizes it to a chosen character width, and maps pixel
brightness to characters. You can preview the normal result, optionally view
an inverted version, and save the version you want to keep.

## Requirements

- Python 3.10 or newer
- Pillow (PIL, Python Imaging Library)

Install Pillow from a terminal:

```bash
python -m pip install Pillow
```

## Add an image

Put the image into the `Images` folder located inside the same directory as `Project4.py`.

```text
Project_4-CSC-101/
|- Images
| --- doggie.jpg
| --- greyscale.jpg
| --- photo.jpg
|- Project4.py
|- README.md
```

The program also accepts an explicit path. Relative paths with folders are
resolved from the project directory, and absolute paths can point anywhere.

## Run the program

From the project directory, run:

```bash
python Project4.py
```

Answer the prompts:

1. **Image filename or path:** If the image is in `Images`, enter its filename,
   such as `doggie.jpg`. Otherwise, enter a path to the image.
2. **Desired width:** Enter a positive whole number for the number of
   characters across the ASCII art. Press Enter to use the default width of
   `100`. The height is scaled to roughly preserve the image proportions.
3. **Invert:** After the normal ASCII art is displayed, enter `y` to display
   an inverted version, or `n` to keep the normal version.
4. **Save:** Enter `y` to save the version currently displayed, or `n` to skip
   saving.

## Output folders

Saved files are placed in folders next to `Project4.py`. The program creates a
folder if it does not already exist.

- Normal art: `ASCII results/<image-name>_asciiart.txt`
- Inverted art: `ASCII Inverted results/<image-name>_inverted_asciiart.txt`

For example, saving the inverted version of `doggie.jpg` creates
`ASCII Inverted results/doggie_inverted_asciiart.txt`.