<!-- This is how you make comments on .md files -->
<!-- ## makes a big title -->
<!-- # makes a smaller title -->
<!-- ``` makes a block code ``` -->
<!-- ` makes a smaller block code (inline) -->
<!-- ** makes the text bold ** -->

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

```
Project_4-CSC-101/
├── Images/
│   ├── cats.webp
│   ├── doggie.jpg
│   ├── greyscale.jpg
│   └── photo.jpg
├── Project4.py
└── README.md
```

The program also accepts an explicit path meaning it is able to find files with the correct directory if not specifically inside the "Images" folder. 

If inside the `Image` folder you can type just the filename:
doggie.jpg

For files inside the folder you can use a relative path:
Photos\doggie.jpg

Or you can use an absolute path for its exact location:
C:\Users\You\Pictures\doggie.jpg

## Run the program

This program has been tested to work for **JPG/JPEG** and **WebP**
althought it should work with:
**PNG**, **GIF**, **BMP**, **TIFF** 

## NOTE for .GIF: 
Only the first frame would be printed rather than a full gif file as all ASCII art is turned into a .txt file

Answer the prompts:
1. **Image filename or path:** If the image is in `Image`, enter its filename,
   such as `doggie.jpg`. Otherwise, enter a path to the imge.
2. **Desired width:** Enter a positive whole number for the number of
   characters across the ASCII art. Press Enter to use the default width of
   `100`. The height is scaled to roughly preserve the image proportions.
   (Higher numbers may result in a blurrier image and vice versa)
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