# Autonomous Spatial Tracking and Guidance System

A real-time ArUco marker tracking system built with Python and OpenCV. The system detects an ArUco marker through a webcam and generates live movement commands to guide a virtual robotic platform toward the target.

---

## Table of Contents
- [About](#about)
- [Dependencies](#dependencies)
- [Installation Steps](#installation-steps)
- [ArUco Marker Test Target](#aruco-marker-test-target)
- [How the Tracking Logic Works](#how-the-tracking-logic-works)
- [Project Structure](#project-structure)
- [Built With](#built-with)

---

## About

An autonomous, real-time tracking system that uses a laptop webcam to track the position of an ArUco marker. It detects the marker, calculates its centroid, and aligns it with the center of the camera frame by generating directional movement commands.

| State | Command Shown |
|-------|--------------|
| Marker not visible | `NO TARGET` |
| Marker is left of center | `MOVE LEFT` |
| Marker is right of center | `MOVE RIGHT` |
| Marker is above center | `MOVE UP` |
| Marker is below center | `MOVE DOWN` |
| Marker is centered (±10px) | `LOCK ENGAGED` |

---

## Dependencies

| Library | Version | Purpose |
|---------|---------|---------|
| Python | 3.8+ | Core language |
| opencv-contrib-python | 4.x | Webcam feed + ArUco detection |
| numpy | 1.x | Centroid calculation |

---

## Installation Steps

**1. Clone the repository**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

**2. Create and activate a virtual environment**
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the tracker**
```bash
python main.py
```
Press **`Q`** to quit.

---

## ArUco Marker Test Target

The file `ArUco_marker_5x5.png` is already included in this repository — no extra setup needed.

**To generate your own marker**, run the following Python script:

```python
import cv2
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_5X5_50)
marker = cv2.aruco.generateImageMarker(aruco_dict, 0, 400)
cv2.imwrite("ArUco_marker_5x5.png", marker)
print("Saved: ArUco_marker_5x5.png")
cv2.imshow("ArUco Marker - ID 0 - DICT_5X5_50", marker)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

**How to use the marker:**
1. Open `ArUco_marker_5x5.png` on your phone at **80–100% brightness**, or print it on paper.
2. Hold it in front of your webcam at a comfortable distance.
3. The system will detect it and begin tracking instantly.

---

## How the Tracking Logic Works

The system follows a simple pipeline on every single webcam frame:

**Step 1 — Capture & Convert**
> Read a frame from the webcam and convert it to grayscale. Grayscale is faster to process and ArUco detection does not need color information.

**Step 2 — Detect the Marker**
> Scan the grayscale frame for an ArUco pattern. If found, extract its 4 corner coordinates.

**Step 3 — Calculate the Centroid**
> Average the 4 corner coordinates to find the exact center of the marker.
> ```
> marker_center_x = mean of all 4 corner X values
> marker_center_y = mean of all 4 corner Y values
> ```

**Step 4 — Calculate the Error**
> Compare the marker center to the screen center to find how far off-target we are.
> ```
> horizontal_error = marker_center_x - screen_center_x
> vertical_error   = marker_center_y - screen_center_y
> ```

**Step 5 — Generate the Command**
> Apply a ±10 pixel dead zone to decide what command to show:
> ```
> If |horizontal_error| < 10 AND |vertical_error| < 10
>          LOCK ENGAGED  
> Else
>          MOVE LEFT / RIGHT / UP / DOWN
> ```

> Without it, the command would flicker rapidly between states when the marker is nearly centered. The 10px tolerance keeps the output stable.

---

## Project Structure

```
AUTONOMOUS_TRACKING/
├── main.py                  # Main tracking script
├── ArUco_marker_5x5.png     # Test marker (display on phone or print)
├── requirements.txt         # Python dependencies
├── .gitignore               # Excludes venv and cache files
└── README.md                # This file
```

---

## Built With

- [OpenCV](https://opencv.org/) — Computer vision and webcam interface
- [NumPy](https://numpy.org/) — Numerical computation

---
