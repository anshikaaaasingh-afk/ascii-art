# 🖼️ Image to ASCII Art Converter

A Python script that converts any image into ASCII art — turning pixels into characters based on brightness, rendered right in your terminal or saved as a text file.

## Features

- 📸 Converts JPG, PNG, and other common image formats into ASCII art
- 🔤 Maps pixel brightness to a customizable set of ASCII characters
- 📏 Adjustable output width/resolution
- 🎚️ Optional grayscale conversion and contrast adjustment
- 💾 Save the ASCII output to a `.txt` file
- 🖥️ Preview directly in the terminal

## Demo

```
@@@@@@@@@@@@@@@@@@@@
@@@%%%%%%%%%%%%%%@@@
@@%%######......%%@@
@@%%##..........##%@
@@%%##..........##%@
@@%%######......%%@@
@@@%%%%%%%%%%%%%%@@@
@@@@@@@@@@@@@@@@@@@@
```
<!-- Replace with actual output from your own image -->

## Tech Stack

- **Python 3.x**
- **Pillow (PIL)** — for image loading and pixel processing
- **NumPy** — for fast pixel-array operations *(if used)*
- **argparse** — for command-line options *(if applicable)*

## Installation

1. Clone the repository
   ```bash
   git clone https://github.com/anshikaaaasingh-afk/image-to-ascii.git
   cd image-to-ascii
   ```

2. Install dependencies
   ```bash
   pip3 install -r requirements.txt
   ```

3. Run the script
   ```bash
   python3 image_to_ascii.py --image photo.jpg
   ```

## Usage

```bash
python3 image_to_ascii.py --image photo.jpg
python3 image_to_ascii.py --image photo.jpg --width 120
python3 image_to_ascii.py --image photo.jpg --output result.txt
```

| Option     | Description                                  |
|------------|-----------------------------------------------|
| `--image`  | Path to the input image (required)            |
| `--width`  | Width of the ASCII output in characters (default: 100) |
| `--chars`  | Custom character set, from darkest to lightest |
| `--output` | Save result to a `.txt` file instead of printing |

## How It Works

1. The image is loaded and resized to fit the desired output width (adjusting for character aspect ratio).
2. Each pixel is converted to grayscale to get a brightness value.
3. Brightness values are mapped to characters from a gradient (e.g. `@%#*+=-:. `, dark to light).
4. Rows of mapped characters are printed together to form the final ASCII image.

## Project Structure

```
image-to-ascii/
├── image_to_ascii.py     # Main conversion logic
├── requirements.txt
└── README.md
```

## Future Improvements

- [ ] Colored ASCII output (ANSI escape codes)
- [ ] Live webcam-to-ASCII mode
- [ ] GUI for selecting images and settings
- [ ] Export as HTML with styled characters
- [ ] Batch conversion for multiple images

## License

This project is licensed under the MIT License.

## Author

**Anshika Singh**
GitHub: [@anshikaaaasingh-afk](https://github.com/anshikaaaasingh-afk)
