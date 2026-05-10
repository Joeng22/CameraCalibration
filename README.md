# Camera Calibration — ArUco & ChArUco utilities

Small Python helpers to **print calibration targets** (single markers, ChArUco boards, and ArUco grid boards) and to **verify ChArUco detection** with OpenCV.

## Requirements

- **Python 3** with **OpenCV** built with the ArUco module (`cv2.aruco`). The standard `opencv-python` wheel from PyPI includes this; if ArUco is missing, install the contrib build (e.g. `opencv-contrib-python`) instead.
- **NumPy** (pulled in with OpenCV in most setups).

Example:

```bash
pip install opencv-python numpy
```

## Scripts

| File | Purpose |
|------|---------|
| `CreateArUcoMarker.py` | Renders **one** ArUco marker to a PNG (`marker_id`, `marker_size` pixels). |
| `CreateCharUcoBoard.py` | Renders a **ChArUco** board (checkerboard + embedded markers) for camera calibration. |
| `CreateArUcoGridBoard.py` | Renders an **ArUco grid** board (rows/columns of markers). |
| `charUcoBoardDetection.py` | Loads a board image, runs `CharucoDetector`, and draws detected markers and Charuco corners. |

## Configuration

Each script uses constants at the **top of the file** (dictionary type, grid size, physical sizes in meters, output resolution, filenames, etc.). Edit those values to match your printer, board layout, and calibration pipeline.

**Important:** For `charUcoBoardDetection.py`, the board definition (`ARUCO_DICT`, `SQUARES_*`, `SQUARE_LENGTH`, `MARKER_LENGTH`) must **match** the board you generated in `CreateCharUcoBoard.py`, or detection will fail or be inconsistent.

Also update the hardcoded `ImagePath` in `charUcoBoardDetection.py` to point at your saved board image (for example under a `Result\` folder next to these scripts).

## Running

From this directory:

```bash
python CreateArUcoMarker.py
python CreateCharUcoBoard.py
python CreateArUcoGridBoard.py
python charUcoBoardDetection.py
```

The generator scripts briefly show a preview window and write PNGs to the **current working directory** (unless you change `SAVE_NAME` to include another path).

## Notes

- Physical units (`SQUARE_LENGTH`, `MARKER_LENGTH`, etc.) are used for the board object in OpenCV; the printed scale should match what you use during **full camera calibration** (e.g. `calibrateCamera` with Charuco).
- ChArUco is often preferred for calibration because it provides many corner observations from partial views of the board.
