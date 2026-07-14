# 🎯 Face-Tracking Servo System

A real-time face-tracking system that uses computer vision to control a servo motor's horizontal position. A camera feed is analyzed in Python with OpenCV, and the detected face's x-position is streamed over serial to an Arduino, which drives a servo motor to follow the face's movement. A pencil mounted on the servo arm visually traces the tracking angle in real time — a simple, satisfying way to see the control loop working.

## 📽️ Demo

*(Add your demo video/GIF here — e.g. `![Demo](media/demo.gif)`)*

As a face moves left and right in front of the camera, the servo — and the pencil attached to it — mirrors the motion, sweeping smoothly to follow the face's horizontal position.

## 🧠 How It Works

1. **Capture** — A webcam streams live video frames into Python via OpenCV.
2. **Detect** — A face-detection model (Haar Cascade) analyzes each frame to locate a face and determine its bounding box.
3. **Track** — The x-coordinate of the detected face's center is calculated and mapped from pixel-space to a servo angle range (e.g. 0°–180°).
4. **Transmit** — The mapped angle value is sent over a USB serial connection to the Arduino.
5. **Actuate** — The Arduino reads the incoming serial value and commands the servo to move to that position in real time.
6. **Visualize** — A pencil taped to the servo horn traces the motion, giving a physical, visual readout of the tracking system's response.

```
Webcam → OpenCV (face detection) → x-position → Serial (USB) → Arduino → Servo → Pencil
```

## 🛠️ Hardware

| Component | Purpose |
|---|---|
| Webcam | Captures live video feed |
| Arduino (Uno/Nano/etc.) | Receives serial data, drives servo |
| Servo motor (e.g. SG90) | Physical actuator for horizontal tracking |
| Pencil + mount | Visualizes servo angle changes |
| USB cable | Serial communication + power |

## 💻 Software

- **Python 3.x**
  - `opencv-python` — face detection and video capture
  - `pyserial` — serial communication with Arduino
- **Arduino (C++)**
  - `Servo.h` — servo control library

## 📂 Project Structure

```
face-tracking-servo/
├── face_tracking.py      # Python script: face detection + serial output
├── servo_control.ino     # Arduino sketch: reads serial, drives servo
├── media/                # Demo images/videos
└── README.md
```

## ⚙️ Setup & Usage

1. **Wire the servo** to the Arduino (signal pin → digital PWM pin, power/ground to 5V/GND — use an external supply if drawing more current than the board can handle).
2. **Upload** `servo_control.ino` to the Arduino using the Arduino IDE.
3. **Install Python dependencies:**
   ```bash
   pip install opencv-python pyserial
   ```
4. **Update the serial port** in `face_tracking.py` to match your Arduino's port (e.g. `COM3` on Windows or `/dev/ttyUSB0` on Linux/Mac).
5. **Run the tracker:**
   ```bash
   python face_tracking.py
   ```
6. Position yourself in front of the camera and watch the servo (and pencil) follow your face's horizontal movement.

## 🚀 Future Improvements

- Add vertical (tilt) tracking with a second servo for full pan-tilt control
- Replace Haar Cascade with a more robust deep-learning face detector (e.g. DNN or MediaPipe) for better accuracy in varied lighting
- Add PID smoothing to reduce servo jitter and overshoot
- Log tracking data to analyze system response and latency

## 📄 License

*(Add a license, e.g. MIT, if you'd like others to reuse this project)*

---

Built as part of ongoing exploration in embedded systems and computer vision.
