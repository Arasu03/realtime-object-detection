# YOLOv8 Real-Time Object Detection

A beginner-friendly webcam object-detection project using Ultralytics YOLOv8 and OpenCV.
This version does not use Streamlit.

## Requirements
- Python 3.8 or newer (use a Python version supported by the installed Ultralytics release)
- A working webcam
- Internet access for the first run if `yolov8n.pt` is not already cached

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

```powershell
python main.py
```

The first run downloads the pretrained `yolov8n.pt` weights automatically through Ultralytics.
A webcam window opens and displays detected objects with bounding boxes, labels, and confidence scores.
Press `q` to exit.

## Notes
- `cv2.VideoCapture(0)` selects the default camera. Try `1` if you use an external webcam.
- Change `conf=0.5` in `main.py` to adjust the confidence threshold.
- The `output/` folder is reserved for optional saved outputs; the current script displays detections live and does not save video.
