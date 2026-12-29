import cv2
from ultralytics import YOLO

# Load the pretrained YOLOv8 Nano model.
# The first run downloads yolov8n.pt automatically if it is not present.
model = YOLO("yolov8n.pt")

# Open the default webcam (use 1 if your external webcam is the default).
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Unable to access the webcam. Check camera permissions or try VideoCapture(1).")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Unable to read a frame from the webcam.")
            break

        # Run object detection on the current frame.
        results = model.predict(source=frame, conf=0.5, verbose=False)

        # Draw predicted boxes, class names, and confidence scores.
# Draw bounding boxes
        annotated_frame = results[0].plot()

        cv2.imshow("YOLOv8 Real-Time Object Detection", annotated_frame)

        # Press q to quit.
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
