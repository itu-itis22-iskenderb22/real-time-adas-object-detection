import cv2
import time
from ultralytics import YOLO
from lane_detection import detect_lanes

model = YOLO("yolov8n.pt")

video = cv2.VideoCapture("test_video.mp4")

prev_time = 0

print("ADAS SYSTEM STARTED")

while video.isOpened():

    success, frame = video.read()

    if not success:
        break

    # FPS hesaplama
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time)
    prev_time = curr_time

    # Lane detection
    lane_frame = detect_lanes(frame)

    # Object detection
    results = model(frame)

    annotated_frame = results[0].plot()

    annotated_frame = cv2.addWeighted(
        annotated_frame,
        0.8,
        lane_frame,
        0.2,
        0
    )

    warning = ""

    for box in results[0].boxes:

        cls = int(box.cls[0])
        label = model.names[cls]

        x1,y1,x2,y2 = box.xyxy[0]

        width = x2 - x1

        # basit mesafe tahmini
        if width > 300:
            warning = "COLLISION WARNING"

        if label == "person":
            warning = "PEDESTRIAN DETECTED"

    if warning != "":
        cv2.putText(
            annotated_frame,
            warning,
            (50,80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0,0,255),
            4
        )

    cv2.putText(
        annotated_frame,
        f"FPS: {int(fps)}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,0),
        2
    )

    cv2.imshow("ADAS AI SYSTEM", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
    
video.release()
cv2.destroyAllWindows()

