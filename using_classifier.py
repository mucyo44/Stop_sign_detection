import cv2
import time
import numpy as np

# Load the pre-trained Haar cascade classifier for stop signs
cascade_path = 'stop_sign_classifier_2.xml'
stop_cascade = cv2.CascadeClassifier(cascade_path)

if stop_cascade.empty():
    print("Error: Could not load cascade classifier. Ensure 'stop_sign_cascade.xml' is in the script directory.")
    exit()

# Initialize video capture (0 for default camera)
# To use a video file instead, replace 0 with 'path/to/video.mp4'
cap = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera. Check camera connection or use a video file.")
    exit()

# Variables for stop signal timing
stop_signal_duration = 3  # Duration to "send" stop signal (seconds)
last_stop_time = 0
sending_stop = False

try:
    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame")
            break

        # Convert frame to grayscale for detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect stop signs
        stop_signs = stop_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(100, 100)
        )

        # Draw rectangles around detected stop signs
        for (x, y, w, h) in stop_signs:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
            cv2.putText(frame, 'Stop Sign', (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 1)

        # Decision-making logic
        current_time = time.time()
        if len(stop_signs) > 0 and not sending_stop:
            # Stop sign detected, "send" '1'
            print("Sending '1' (stop)")
            sending_stop = True
            last_stop_time = time.time()
        elif sending_stop and (current_time - last_stop_time) < stop_signal_duration:
            # Continue "sending" '1' for 3 seconds
            print("Sending '1' (stop)")
        else:
            # No stop sign or stop duration ended, "send" '0'
            print("Sending '0' (move)")
            sending_stop = False

        # Display the frame
        cv2.imshow('Stop Sign Detection', frame)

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