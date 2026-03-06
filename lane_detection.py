import cv2
import numpy as np

def detect_lanes(frame):
    height, width = frame.shape[:2]

    #//Görüntüyü hazırlama
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    # MASKELEME (Region of Interest)
    mask = np.zeros_like(edges)

    polygons = np.array([
        [(0, height), (width, height), (width // 2, height // 2 + 50)]
    ])
    cv2.fillPoly(mask, polygons, 255)
    masked_edges = cv2.bitwise_and(edges, mask)

    
    lines = cv2.HoughLinesP(
        masked_edges, 
        1, 
        np.pi/180, 
        50,           
        minLineLength=50, 
        maxLineGap=150
    )

    lane_frame = np.zeros_like(frame) 

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
           
            if abs(y1 - y2) > 10: 
                cv2.line(lane_frame, (x1, y1), (x2, y2), (0, 255, 0), 5)

    return lane_frame

