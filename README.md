# ADAS AI: Real-Time Driver Assistance System 

An advanced AI-powered Driver Assistance System (ADAS) prototype developed to enhance road safety through real-time object detection, lane tracking, and collision warning.

## Overview
This project integrates Computer Vision and Deep Learning to simulate core features of autonomous driving systems. It processes video streams to identify road actors, track lanes, and provide safety alerts.

## Features
- **Object Detection:** Identifies cars, trucks, buses, and pedestrians using YOLOv8.
- **Lane Detection:** Real-time lane line tracking using Canny edge detection and Hough Transform.
- **Collision Warning:** Visual alerts (COLLISION WARNING) triggered by proximity analysis based on object width.
- **Pedestrian Alerts:** Specific detection logic for vulnerable road users (PEDESTRIAN DETECTED).
- **Performance Monitor:** Integrated FPS counter to ensure real-time processing capabilities.

##  Technologies
- **Python 3.12.4**
- **YOLOv8 (Ultralytics):** High-speed object detection.
- **OpenCV:** Image processing and visualization.
- **NumPy:** Numerical computations for mask generation and lane analysis.

## Demo
![ADAS AI Demo](demo.gif)
*Showcasing real-time car/pedestrian detection, lane tracking, and warning triggers.*

## Project Structure
├── adas_main.py          # Main execution script with AI logic
├── lane_detection.py     # Module for lane tracking algorithms
├── test_video.mp4        # Sample input video
├── yolov8n.pt            # Pre-trained YOLOv8 weights (auto-downloaded)
└── README.md             # Project documentation

Installation
git clone https://github.com/itu-itis22-iskenderb22/real-time-adas-object-detection.git

Install dependencies:
pip install ultralytics opencv-python numpy

Run the main script to start the analysis:
python adas_main.py