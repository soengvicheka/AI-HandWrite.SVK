# AI Gesture Writing

Draw on a virtual canvas using hand gestures captured by your webcam.

## Project structure

```text
AI-Gesture-Writing/
├── main.py
├── requirements.txt
├── README.md
└── screenshots/
```

## Requirements

- Python 3.12 recommended
- A webcam

The pinned `mediapipe==0.10.21` package is not available for Python 3.13 or newer. Check that the Python 3.12 launcher is available:

```bash
py -3.12 --version
```

If that command is not recognized or Python 3.12 is not found, install Python 3.12 first.

## Install dependencies

In PowerShell, from the project directory, create a virtual environment and install the requirements:

```bash
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run

```bash
.\.venv\Scripts\python.exe main.py
```

Allow webcam access if prompted. Press **Q** to quit.

## Gestures and controls

- Raise only your index finger to draw.
- Pinch your index finger and thumb to erase.
- Make a fist to clear the canvas.
- Show the index and middle fingers to change brush color.
- Press **V** to change brush color or **C** to clear the canvas.

Screenshots of the application can be saved in the `screenshots/` folder.
