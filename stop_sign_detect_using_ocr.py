import cv2
import pytesseract
import time
import numpy as np
import re
import os
from datetime import datetime


# Create stop_sign folder if it doesn't exist
save_folder = 'stop_sign'
if not os.path.exists(save_folder):
    os.makedirs(save_folder)
    print(f"Created folder: {save_folder}")

# Path to Tesseract executable (should be in PATH on Linux)
# If not found, uncomment and set the path, e.g.:
# pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'

# Initialize video capture (0 for default camera)
try:
    cap = cv2.VideoCapture(0)
except Exception as e:
    print(f"Error initializing camera: {e}")
    exit()

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera. Check camera connection or use a video file.")
    exit()

# Variables for stop signal timing
stop_signal_duration = 3  # Duration to "send" stop signal (seconds)
last_stop_time = 0
sending_stop = False

def preprocess_frame(frame):
    """Preprocess frame to improve OCR accuracy."""
    try:
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        # Apply adaptive thresholding
        thresh = cv2.adaptiveThreshold(
            blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV, 11, 2
        )
        return thresh
    except Exception as e:
        print(f"Error in preprocess_frame: {e}")
        return frame  # Return original frame on error

try:
    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame")
            break

        # Preprocess frame for OCR
        processed_frame = preprocess_frame(frame)

        # Perform OCR
        try:
            text = pytesseract.image_to_string(processed_frame, config='--psm 6')
        except pytesseract.TesseractNotFoundError:
            print("Error: Tesseract not found. Ensure Tesseract is installed and in PATH.")
            break
        except Exception as e:
            print(f"OCR error: {e}")
            continue

        # Check for "STOP" (case-insensitive)
        stop_detected = bool(re.search(r'\bSTOP\b', text, re.IGNORECASE))

        # Save frame and log if STOP is detected
        if stop_detected:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            save_path = os.path.join(save_folder, f'stop_sign_{timestamp}.jpg')
            cv2.imwrite(save_path, frame)
            cv2.putText(frame, 'Robot stopped', (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        else:
            cv2.putText(frame, 'Robot is moving', (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 2)

        # Decision-making logic
        current_time = time.time()
        if stop_detected and not sending_stop:
            # Stop sign detected, "send" '1'
            print("Sending '1' (stop)")
            sending_stop = True
            last_stop_time = current_time
        elif sending_stop and (current_time - last_stop_time) < stop_signal_duration:
            # Continue "sending" '1' for 3 seconds
            print("Sending '1' (stop)")
        else:
            # No stop sign or stop duration ended, "send" '0'
            print("Sending '0' (move)")
            sending_stop = False

        # Display the frame
        cv2.imshow('Stop Sign OCR Detection', frame)

        # Break loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        # Small delay to control frame rate
        time.sleep(0.01)

except KeyboardInterrupt:
    print("Program terminated by user")

except Exception as e:
    print(f"Error: {e}")

finally:
    # Cleanup
    print("Sending '0' (move) on exit")
    cap.release()
    cv2.destroyAllWindows()
    print("Resources released")