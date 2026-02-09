## Simple Image Viewer (`viewer.py`)

A tiny keyboard-driven image viewer built with **Tkinter** + **Pillow**.

It displays images at their **native resolution**, shows the **pixel dimensions** underneath, and lets you quickly step through a list of files (wrapping around at the ends). You can also delete images with a confirmation prompt.

### Features

- Displays each image at **native (1:1) resolution** (no scaling)
- Shows:
  - Full file path
  - **Resolution** in pixels (e.g. `4032×3024px`)
  - Key hints
- Keyboard controls:
  - **Space** → next image
  - **Backspace** → previous image
  - **Delete** → delete image (confirmation popup first)
  - **Esc** → quit
- Wraps around when reaching the end/beginning of the list
- Accepts:
  - Individual image paths
  - One or more directories (loads supported images inside, sorted)
- Supported formats: `.png .jpg .jpeg .bmp .gif .tif .tiff .webp`

### Requirements

- Python 3
- Pillow

```bash
pip install pillow
```

### Usage

View specific files:

```bash
python3 viewer.py /path/to/a.jpg /path/to/b.png
```

View all supported images in a directory:

```bash
python3 viewer.py /path/to/folder_of_images
```

You can pass multiple folders and files together:

```bash
python3 viewer.py ./pics ./more_pics image1.jpg
```

### Notes / Behaviour

- Images are shown at **1:1 pixel size**. Large images may extend beyond your screen.
- Deleting an image removes it from the current list and continues viewing the next available image.
- If an image fails to load, an error is shown and the viewer skips it.
