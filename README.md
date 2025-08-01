Stop Sign Detection with Haar Cascade Classifier
Overview
This project implements a real-time stop sign detection system using Python and OpenCV, designed for a robotic application. It processes a live video feed from a camera to detect stop signs using a Haar cascade classifier. When a stop sign is detected, the system signals '1' (stop) for 3 seconds, then resumes signaling '0' (move). These signals are intended for an Arduino via UART/serial communication to control a robot's movement (stop or move). Currently, without an Arduino, signals are printed to the console for testing.
System Requirements

Python and OpenCV: Detects stop signs in real-time using OpenCV's Haar cascade classifier.
UART Communication: Sends '1' (stop) or '0' (move) to an Arduino (simulated via console output without Arduino).
Hardware: Computer with a webcam (or video file) for testing; Arduino and robot for full integration (not currently available).

Prerequisites

Operating System: Tested on Linux (Ubuntu/Debian).
Software:
Python 3.x
OpenCV: pip3 install opencv-python


Hardware (for testing):
Webcam (e.g., built-in laptop camera or USB webcam).
Stop sign (physical, printed image, or digital image/video).


Files:
stop_sign_detection.py: Main script for detection and signaling.
stop_sign_cascade.xml: Pre-trained Haar cascade file for stop sign detection (must be sourced or trained).



Installation

Install Python Dependencies:sudo pip3 install opencv-python


Obtain Haar Cascade File:
Download a pre-trained stop_sign_cascade.xml from a reliable source (e.g., GitHub, OpenCV repositories).
Place it in the project directory: /home/honorine/Documents/stop-sign-detection/.
Note: If unavailable, training a cascade requires collecting stop sign images and using OpenCV tools (see OpenCV documentation).


Verify Camera:
Ensure your webcam is connected and accessible (test with cheese or another app).
Alternatively, use a video file by modifying the script (see Usage).



Project Structure

stop_sign_detection.py: Main script for real-time stop sign detection and signal output.
stop_sign_cascade.xml: Haar cascade file (not included, must be sourced).
No additional folders or logs are created (unlike OCR-based version).

Usage

Prepare Stop Sign Input:
Use a physical stop sign, printed image, or display a stop sign image on another device.
For testing without a physical sign, use a video file by editing the script:cap = cv2.VideoCapture('path/to/stop_sign_video.mp4')




Run the Script:cd /home/honorine/Documents/stop-sign-detection/
python3 stop_sign_detection.py


Expected Behavior:
A window opens showing the live webcam feed.
When a stop sign is detected, red rectangles are drawn around it, and the console prints "Sending '1' (stop)" for 3 seconds, followed by "Sending '0' (move)".
Press 'q' to exit the program.


Output:
Console: Prints "Sending '1' (stop)" or "Sending '0' (move)" to simulate UART signals.
Video Feed: Displays detected stop signs with rectangles and text labels.



Adding Arduino Integration
When an Arduino is available:

Install PySerial:sudo pip3 install pyserial


Modify the script to include serial communication:
Add at the start (after imports):import serial
ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)  # Wait for serial connection


Replace print("Sending '1' (stop)") with ser.write(b'1').
Replace print("Sending '0' (move)") with ser.write(b'0').
In the finally block, add ser.close() before print("Resources released").



Camera Issues:
Verify webcam connection (ls /dev/video* on Linux).
Try a different camera index (e.g., cv2.VideoCapture(1)).
Use a video file for testing: cap = cv2.VideoCapture('path/to/video.mp4').


Cascade File Error:
If stop_sign_cascade.xml is missing or invalid, the script exits with an error.
Source a reliable cascade file or consider training one.
.


Console Spam:
To reduce frequent '1'/'0' prints, modify the script to print only on signal changes (request this modification).



Limitations

Requires a stop_sign_cascade.xml file, which may be difficult to obtain or train.
Detection accuracy depends on the cascade quality and environmental conditions (lighting, angle).
Currently simulates UART output due to lack of Arduino; full integration requires hardware.

Future Improvements

Add image saving to a folder (like the OCR version) for debugging.
Implement logging for detected stop signs.
Use a deep learning model (e.g., YOLO) for improved accuracy if cascade performance is insufficient.

Notes

This project uses a Haar cascade classifier for faster real-time performance compared to OCR-based detection.
For an alternative OCR-based approach (detecting "STOP" text), request the OCR script, which doesn't require a cascade but is slower and less robust.
Contact the developer for help sourcing a cascade file or adding Arduino support.

