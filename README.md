# Gesture-Based Volume Control using Computer Vision

A real-time computer vision application that enables users to control system volume using hand gestures captured via a webcam. This project demonstrates hand tracking and gesture recognition for human-computer interaction.

---

## Key Features

* Real-time hand detection using MediaPipe
* Gesture-based volume control using finger distance
* Smooth and responsive system volume adjustment
* Lightweight implementation using OpenCV

---

## Tech Stack

* Programming Language: Python
* Libraries: OpenCV, MediaPipe, NumPy, Pycaw, Comtypes
* Concepts: Computer Vision, Hand Tracking, Gesture Recognition

---

## Project Structure

Gesture_Volume_Control/
│
├── control.py
├── HandTrackingModule.py
├── VolumeControl.py

---

## Setup Instructions

1. Create Virtual Environment (Python 3.10 recommended)

py -3.10 -m venv venv310
venv310\Scripts\activate

2. Install Dependencies

pip install opencv-python mediapipe==0.10.9 numpy pycaw comtypes

---

## Run the Application

python control.py

---

## How It Works

* Webcam captures real-time video input
* MediaPipe detects hand landmarks
* Distance between thumb and index finger is calculated
* System volume is adjusted based on the distance

---

## Applications

* Touchless system control
* Assistive technology
* Human-computer interaction systems

---

## Future Enhancements

* Add mute/unmute gesture
* Display volume level UI
* Extend to brightness control
* Improve gesture accuracy

---