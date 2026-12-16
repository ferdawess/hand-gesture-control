# 🖐️ AI Hand Gesture Control

![AI Hand Gesture Control](cover.jpeg)

A real-time computer vision project that allows users to
control five LEDs using hand gestures, without physical contact.

Developed by Ferdawess, an IoT engineering student.

## 🚀 Features

- Real-time hand tracking
- Detection of 21 hand landmarks
- Automatic finger counting
- Dynamic graphical interface
- Individual LED control
- Python-Arduino serial communication
- Contactless interaction

## 🛠️ Technologies Used

- Python 3.12
- OpenCV
- MediaPipe
- PySerial
- Arduino Uno
- Computer Vision
- Artificial Intelligence

## ⚙️ How It Works

1. The webcam captures live video.
2. MediaPipe detects the hand landmarks.
3. Python identifies open and closed fingers.
4. Finger states are transmitted through USB.
5. Arduino controls the corresponding LEDs.

## 🔌 Hardware Components

- Arduino Uno
- 5 LEDs
- 5 resistors (220 ohms)
- Breadboard
- Jumper wires
- USB cable
- Webcam

## 📌 Arduino Wiring

| Finger | Arduino Pin |
|--------|-------------|
| Thumb  | D2 |
| Index  | D3 |
| Middle | D4 |
| Ring   | D5 |
| Pinky  | D6 |

Each LED is connected through a 220-ohm resistor
to its corresponding digital pin, with a common GND.

## 💻 Installation

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Download the MediaPipe Hand Landmarker model:

[Download AI Model](https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/resolve/main/hand_landmarker.task)

Place `hand_landmarker.task` in the same folder as `main.py`.

Upload `arduino_control.ino` using Arduino IDE.

Close the Arduino Serial Monitor before running Python.

Run the Python application:

```bash
python main.py
```

Enter your Arduino COM port when requested.

Press Q to exit the application.

## 📡 Serial Communication

Baud rate: 9600

Example: 10101

Each digit represents the state of one finger
and its corresponding LED.

- 1 = ON
- 0 = OFF

## 🎬 Live Demonstration

Real-time LED control using hand gestures.

![Project Demonstration](hand-gesture-demo.gif)

## 📚 Skills Developed

- Python programming
- Embedded systems
- Computer vision
- Artificial intelligence
- Arduino programming
- Serial communication
- Hardware and software integration

## 🔮 Future Improvements

- Improved gesture recognition
- Support for both hands
- Robotic hand control
- Smart home integration
- Improved graphical interface

## 👩‍💻 Author

Ferdawess

First-year IoT student passionate about artificial
intelligence, robotics and embedded systems.
