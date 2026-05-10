# Camera Calibration — ArUco & ChArUco utilities

Small Python helpers to **print calibration targets** (single markers, ChArUco boards, and ArUco grid boards), **verify ChArUco detection**, estimate **board pose** (rotation and translation vs. the camera), and compare **two views** to get a **relative pose change** with OpenCV.

## Repository layout

| Item | Role |
|------|------|
| `requirements.txt` | Declared dependencies for pip (`numpy`, `opencv-contrib-python`). |
| `CreateArUcoMarker.py` | Single-marker PNG generator. |
| `CreateCharUcoBoard.py` | ChArUco board PNG generator. |
| `CreateArUcoGridBoard.py` | ArUco grid board PNG generator. |
| `charUcoBoardDetection.py` | Detect Charuco corners/markers on an image and preview overlays. |
| `CameraPoseEstimationCharUcoBoard.py` | Same detection path, plus `solvePnP`, axis drawing, and printed pose (Euler / translation). |
| `CameraPoseChangeCharUcoBoard.py` | Two images of the same Charuco board; `solvePnP` on each, then **relative** rotation/translation between the two camera poses (see script comments). |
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
| `CameraPoseChangeCharUcoBoard.py` | Loads **`ImagePath_1`** and **`ImagePath_2`**, detects Charuco in each, runs `solvePnP` twice with the same intrinsics, and prints **relative** translation (m) and rotation (degrees) between the two poses using `calculate_relative_pose`. |

## Configuration

Each script uses constants at the **top of the file** (dictionary type, grid size, physical sizes in meters, output resolution, filenames, etc.). Edit those values to match your printer, board layout, and calibration pipeline.

**Board consistency:** In `charUcoBoardDetection.py`, `CameraPoseEstimationCharUcoBoard.py`, and `CameraPoseChangeCharUcoBoard.py`, the board definition (`ARUCO_DICT`, `SQUARES_*`, `SQUARE_LENGTH`, `MARKER_LENGTH`) must **match** the board from `CreateCharUcoBoard.py`, or detection and pose will be wrong.

**Paths:** Update the hardcoded `ImagePath` (or **`ImagePath_1` / `ImagePath_2`** in `CameraPoseChangeCharUcoBoard.py`) to your images (for example under `Result\`).

**Pose scripts:** In `CameraPoseEstimationCharUcoBoard.py` and `CameraPoseChangeCharUcoBoard.py`, replace `camera_matrix` and `dist_coeffs` with output from your real camera calibration for meaningful pose. The relative-pose script assumes the **same** intrinsics for both images (same camera / calibration).

## Running

From this directory:

```bash
python CreateArUcoMarker.py
python CreateCharUcoBoard.py
python CreateArUcoGridBoard.py
python charUcoBoardDetection.py
python CameraPoseEstimationCharUcoBoard.py
python CameraPoseChangeCharUcoBoard.py
```

The generator scripts briefly show a preview window and write PNGs to the **current working directory** (unless you change `SAVE_NAME` to include another path).

## Notes

- Physical units (`SQUARE_LENGTH`, `MARKER_LENGTH`, etc.) define the board in **meters** for OpenCV; keep them consistent with **full camera calibration** (e.g. `calibrateCamera` with Charuco).
- ChArUco is often preferred for calibration because it yields many corner observations from partial views of the board.
- Pose estimation needs **at least four** Charuco corners detected (`solvePnP` in the single-image pose script; the **relative** script needs that in **both** images).
