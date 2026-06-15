import cv2
from cv2 import aruco
import numpy as np

# Open the laptop webcam
webcam = cv2.VideoCapture(0)

aruco_dictionary = aruco.getPredefinedDictionary(aruco.DICT_5X5_50)
detector_parameters = aruco.DetectorParameters()
marker_detector = aruco.ArucoDetector(aruco_dictionary, detector_parameters)

# If error is less than this, we consider it locked
pixel_threshold = 10

while True:
    is_frame_read, current_frame = webcam.read()
    if not is_frame_read:
        break

    frame_height, frame_width = current_frame.shape[:2]
    screen_center_x = frame_width // 2
    screen_center_y = frame_height // 2

    # Draw a green plus sign at the center of the screen
    cv2.line(current_frame, (screen_center_x - 20, screen_center_y), (screen_center_x + 20, screen_center_y), (0, 255, 0), 2)
    cv2.line(current_frame, (screen_center_x, screen_center_y - 20), (screen_center_x, screen_center_y + 20), (0, 255, 0), 2)

    grayscale_frame = cv2.cvtColor(current_frame, cv2.COLOR_BGR2GRAY)
    detected_corners, detected_ids, _ = marker_detector.detectMarkers(grayscale_frame)

    movement_command = "NO TARGET"

    if detected_ids is not None:
        aruco.drawDetectedMarkers(current_frame, detected_corners, detected_ids)

        first_marker_corners = detected_corners[0][0]
        marker_center_x = int(np.mean(first_marker_corners[:, 0]))
        marker_center_y = int(np.mean(first_marker_corners[:, 1]))

        # Blue dot on the marker center
        cv2.circle(current_frame, (marker_center_x, marker_center_y), 5, (255, 0, 0), -1)

        # Red line from screen center to marker center
        cv2.line(current_frame, (screen_center_x, screen_center_y), (marker_center_x, marker_center_y), (0, 0, 255), 2)

        horizontal_error = marker_center_x - screen_center_x
        vertical_error = marker_center_y - screen_center_y

        if abs(horizontal_error) < pixel_threshold and abs(vertical_error) < pixel_threshold:
            movement_command = "LOCK ENGAGED"
        else:
            if horizontal_error < -pixel_threshold:
                movement_command = "MOVE LEFT"
            elif horizontal_error > pixel_threshold:
                movement_command = "MOVE RIGHT"
            if vertical_error < -pixel_threshold:
                movement_command += " MOVE UP"
            elif vertical_error > pixel_threshold:
                movement_command += " MOVE DOWN"

    cv2.putText(current_frame, movement_command, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.imshow("ArUco Tracker", current_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

webcam.release()
cv2.destroyAllWindows()