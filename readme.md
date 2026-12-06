
# Image to NumWorks

A Python application that converts images into Python source files capable of displaying them on a **NumWorks calculator**.

The project uses [Pillow (PIL)](https://pillow.readthedocs.io/) to process images and generate Python code that recreates the image pixel by pixel using the NumWorks graphics library.

It also supports testing the generated code outside the calculator using `kandinsky`, making it easier to preview images during development.

## Features

- Convert images into Python source files.
- Process images using Pillow (PIL).
- Generate code compatible with NumWorks calculators.
- Test generated images outside the calculator using `kandinsky`.
- Display images programmatically without needing to store the original image on the calculator.

## Requirements

- Python 3
- Pillow

Install the dependencies with:

```bash
pip install Pillow
```

For testing outside of a NumWorks calculator, you will also need a compatible implementation of `kandinsky`.

## Usage

### 1. Convert an image

Run the application with the image you want to convert:

```bash
python main.py image.png
```

*Note: Replace this command with the actual arguments supported by your application.*

The application processes the image and generates a Python file containing the instructions needed to recreate it.

### 2. Transfer the generated file

Transfer the generated `.py` file to your NumWorks calculator (good luck) using the NumWorks Python environment.

### 3. Display the image

Run the generated Python script on your calculator.

The image will be drawn programmatically using the `kandinsky` graphics functions.

## How it works

The conversion process consists of three main steps:

1. **Image processing:** Pillow opens and processes the source image.
2. **Code generation:** The application translates the image's pixel data into Python instructions.
3. **Image rendering:** The generated script uses `kandinsky` to draw the image on the NumWorks screen.

## Testing outside NumWorks

The generated code can also be tested on a computer using `kandinsky`, allowing you to preview the result without transferring the file to your calculator.

This is particularly useful when developing or adjusting the image conversion process.

## Compatibility

- **Computer:** Python 3, Pillow, and a compatible `kandinsky` implementation for testing.
- **NumWorks:** Generated Python scripts using the calculator's `kandinsky` module.

Keep in mind that NumWorks has limited memory and processing capabilities. Large images may generate very large Python files and take longer to render.