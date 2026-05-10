# Camera Calibration — ArUco & ChArUco utilities

Small Python helpers to **print calibration targets** (single markers, ChArUco boards, and ArUco grid boards), **verify ChArUco detection**, and estimate **board pose** (rotation and translation vs. the camera) with OpenCV.

## Repository layout

| Item | Role |
|------|------|
| `requirements.txt` | Declared dependencies for pip (`numpy`, `opencv-contrib-python`). |
| `CreateArUcoMarker.py` | Single-marker PNG generator. |
| `CreateCharUcoBoard.py` | ChArUco board PNG generator. |
| `CreateArUcoGridBoard.py` | ArUco grid board PNG generator. |
| `charUcoBoardDetection.py` | Detect Charuco corners/markers on an image and preview overlays. |
| `CameraPoseEstimationCharUcoBoard.py` | Same detection path, plus `solvePnP`, axis drawing, and printed pose (Euler / translation). |
| `Result/` | Example or output images used by scripts (adjust paths to match your machine). |

## Requirements

- **Python 3**
- **NumPy**
- **OpenCV Python with ArUco** — this repo’s `requirements.txt` uses **`opencv-contrib-python`**, which provides `cv2.aruco`. Do not install **`opencv-python`** in the same environment; it conflicts with the contrib wheel.

Install from this folder:

```bash
pip install -r requirements.txt
```

## Scripts

| File | Purpose |
|------|---------|
| `CreateArUcoMarker.py` | Renders **one** ArUco marker to a PNG (`marker_id`, `marker_size` pixels). |
| `CreateCharUcoBoard.py` | Renders a **ChArUco** board (checkerboard + embedded markers) for camera calibration. |
| `CreateArUcoGridBoard.py` | Renders an **ArUco grid** board (rows/columns of markers). |
| `charUcoBoardDetection.py` | Loads an image, runs `CharucoDetector`, draws detected markers and Charuco corners. |
| `CameraPoseEstimationCharUcoBoard.py` | Detects the board, then uses `solvePnP` with a **camera matrix** and **distortion** (placeholders in code — replace with your calibration), draws `drawFrameAxes`, and prints distance and Euler-style angles. |

## Configuration

Each script uses constants at the **top of the file** (dictionary type, grid size, physical sizes in meters, output resolution, filenames, etc.). Edit those values to match your printer, board layout, and calibration pipeline.

**Board consistency:** In `charUcoBoardDetection.py` and `CameraPoseEstimationCharUcoBoard.py`, the board definition (`ARUCO_DICT`, `SQUARES_*`, `SQUARE_LENGTH`, `MARKER_LENGTH`) must **match** the board from `CreateCharUcoBoard.py`, or detection and pose will be wrong.

**Paths:** Update the hardcoded `ImagePath` in the detection/pose scripts to your image (for example something under `Result\`).

**Pose script:** In `CameraPoseEstimationCharUcoBoard.py`, replace `camera_matrix` and `dist_coeffs` with output from your real camera calibration for meaningful pose and axes.

## Running

From this directory:

```bash
python CreateArUcoMarker.py
python CreateCharUcoBoard.py
python CreateArUcoGridBoard.py
python charUcoBoardDetection.py
python CameraPoseEstimationCharUcoBoard.py
```

The generator scripts briefly show a preview window and write PNGs to the **current working directory** (unless you change `SAVE_NAME` to include another path).

## Notes

- Physical units (`SQUARE_LENGTH`, `MARKER_LENGTH`, etc.) define the board in **meters** for OpenCV; keep them consistent with **full camera calibration** (e.g. `calibrateCamera` with Charuco).
- ChArUco is often preferred for calibration because it yields many corner observations from partial views of the board.
- Pose estimation needs **at least four** Charuco corners detected (`solvePnP` path in the pose script).
