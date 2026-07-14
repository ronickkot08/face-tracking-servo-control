# 🎯 Face-Tracking Servo System

A real-time face-tracking system that uses computer vision to control a servo motor's horizontal position. 
A camera feed is analyzed in Python with OpenCV, and the detected face's x-position is streamed over serial to an Arduino, which drives a servo motor to follow the face's movement. A pencil mounted on the servo arm visually traces the tracking angle in real time. 

## 📽️ Demo

https://github.com/user-attachments/assets/ebcc21fb-3ec2-4ad9-9b82-0cb2994780bd

As a face moves left and right in front of the camera, the servo — and the pencil attached to it — mirrors the motion, sweeping smoothly to follow the face's horizontal position.

## 🧠 How It Works

1. **Capture** — A webcam streams live video frames into Python via OpenCV.
2. **Detect** — A face-detection model (Haar Cascade) analyzes each frame to locate a face and determine its bounding box.
3. **Track** — The x-coordinate of the detected face's center is calculated and mapped from pixel-space to a servo angle range (e.g. 0°–180°).
4. **Transmit** — The mapped angle value is sent over a USB serial connection to the Arduino.
5. **Movement** — The Arduino reads the incoming serial value and commands the servo to move to that position in real time.

```
Webcam → OpenCV (face detection) → x-position → Serial (USB) → Arduino → Servo → Pencil
```

## 🛠️ Hardware

| Component | Purpose |
|---|---|
| Webcam | Captures live video feed |
| Arduino Uno | Receives serial data, drives servo |
| Servo motor (SG90) | Physical component for horizontal tracking |
| Pencil + tape | Visualizes servo angle changes |
| USB cable | Serial communication + power |

## 💻 Software

- **Python 3.11.9**
  - `opencv-python` — face detection and video capture
  - `pyserial` — serial communication with Arduino
- **Arduino (C++)**
  - `Servo.h` — servo control library

## 🚀 Future Improvements

- Add vertical tracking with a second servo for full control
- Log tracking data to analyze system response and latency
