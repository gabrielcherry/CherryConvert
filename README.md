# Photo Converter

A simple Linux GUI application to convert images in a folder to PNG format.

## Features

- Select a folder containing images.
- Convert all images (jpg, jpeg, bmp, webp, heic, etc.) to PNG.
- Progress bar and status updates.

## Requirements

- Python 3.x
- Tkinter (usually included with Python)
- Pillow
- pillow-heif

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd PictureConvert
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Run the application:
    ```bash
    python main.py
    ```

2.  Click **Select Folder** to choose the directory containing your images.
3.  Click **Start Conversion** to begin the process.
4.  Wait for the "Conversion complete" message.
