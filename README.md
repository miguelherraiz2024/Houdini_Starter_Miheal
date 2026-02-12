# Houdini_Starter_Miheal

Desktop application built with **Python** and **PySide6** that generates a standardized folder structure for [SideFX Houdini](https://www.sidefx.com/) projects.

## Features

- Simple GUI to select a root directory and name your project.
- Automatically creates a complete folder hierarchy used in Houdini production workflows.
- Input validation (empty names, invalid characters, non-existent paths).
- Cross-platform — works on Windows, macOS, and Linux.

## Generated Folder Structure

```
<ProjectName>/
├── brief/
├── geo/
├── hda/
├── hip/
├── input/
├── ref/
├── render/
├── scripts/
└── video/
```

## Requirements

- Python 3.10+
- PySide6

## Installation

```bash
# Clone the repository
git clone https://github.com/miguelherraiz2024/Houdini_Starter_Miheal.git
cd Houdini_Starter_Miheal

# Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install PySide6
```

## Usage

```bash
python main.py
```

1. Click **Browse** to choose a root folder.
2. Enter a project name (e.g. `CityGen`).
3. Click **Create** — the tool will generate all sub-folders inside the chosen directory.

## Project Structure

| File | Description |
|------|-------------|
| `main.py` | Entry point — starts the Qt application |
| `ui.py` | GUI definition (MainWindow, buttons, inputs) |
| `folders.py` | Business logic — validates inputs and creates the folder tree |
| `Assets/` | Static assets used by the UI (logo/images) |

## License

This project is licensed under the [MIT License](LICENSE).
