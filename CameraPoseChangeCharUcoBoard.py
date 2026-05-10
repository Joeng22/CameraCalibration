import os
import numpy as np
import cv2

# ------------------------------
# ENTER YOUR PARAMETERS HERE:
ARUCO_DICT = cv2.aruco.DICT_4X4_250
SQUARES_VERTICALLY = 11
SQUARES_HORIZONTALLY = 8
SQUARE_LENGTH = 0.035
MARKER_LENGTH = 0.025
# ------------------------------

def read_charuco_board(ImagePath):
    print("ImagePath : " , ImagePath)
    img = cv2.imread(ImagePath)
    return img

def create_board_dictionary():
    charuco_dict = cv2.aruco.getPredefinedDictionary(ARUCO_DICT)
    board = cv2.aruco.CharucoBoard((SQUARES_VERTICALLY, SQUARES_HORIZONTALLY), SQUARE_LENGTH, MARKER_LENGTH, charuco_dict)
    return charuco_dict,board

def get_euler_angles(rvec):
    """Converts a rotation vector to Roll, Pitch, Yaw in degrees."""
    # 1. Convert rvec to a 3x3 Rotation Matrix
    R, _ = cv2.Rodrigues(rvec)
    
    # 2. Decompose the Matrix into Euler angles (using ZYX convention)
    # Pitch (rx), Yaw (ry), Roll (rz)
    sy = np.sqrt(R[0,0] * R[0,0] + R[1,0] * R[1,0])
    singular = sy < 1e-6

    if not singular:
        x = np.arctan2(R[2,1], R[2,2]) # Pitch (rotation around X)
        y = np.arctan2(-R[2,0], sy)    # Yaw (rotation around Y)
        z = np.arctan2(R[1,0], R[0,0]) # Roll (rotation around Z)
    else:
        x = np.arctan2(-R[1,2], R[1,1])
        y = np.arctan2(-R[2,0], sy)
        z = 0

    return np.degrees([x, y, z])

def get_pose(detector,image,camera_matrix,dist_coeffs):
    """Detects board and returns rotation (rvec) and translation (tvec)."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    corners, ids, _, _ = detector.detectBoard(gray)
    if ids is not None and len(ids) >= 4:
        obj_pts, img_pts = board.matchImagePoints(corners, ids)
        success, rvec, tvec = cv2.solvePnP(obj_pts, img_pts, camera_matrix, dist_coeffs)
        if success:
            pitch, yaw, roll = get_euler_angles(rvec)
            output = f"Pitch: {pitch:7.2f} | Yaw: {yaw:7.2f} | Roll: {roll:7.2f}"
            print("ROTATION (degrees): ",output)
            tx, ty, tz = tvec.flatten()
            print(f"\rTRANSLATION (m)   -> X: {tx:7.3f} | Y: {ty:7.3f} | Z: {tz:7.3f}", end="")
            print("\n\n")
            return rvec, tvec 
        else:
            return None, None
    return None, None

def calculate_relative_pose(rvec1, tvec1, rvec2, tvec2):
    """Calculates transformation from Camera 1 to Camera 2."""
    # Convert vectors to 3x3 rotation matrices
    R1, _ = cv2.Rodrigues(rvec1)
    R2, _ = cv2.Rodrigues(rvec2)

    # Relative Rotation: R_rel = R2 * R1^T
    # This represents the rotation to get from Pose 1 to Pose 2
    R_rel = R2 @ R1.T
    rvec_rel, _ = cv2.Rodrigues(R_rel)

    # Relative Translation: t_rel = t2 - R_rel * t1
    t_rel = tvec2 - R_rel @ tvec1
    
    return rvec_rel, t_rel


if __name__=="__main__":
    ImagePath_1 = r"D:\Joe\AIJoe\Calibration\CameraCalibration\Result\test3.png"#ChArUco_Marker_DICT_4X4_250.png"
    ImagePath_2 = r"D:\Joe\AIJoe\Calibration\CameraCalibration\Result\test4.png"#ChArUco_Marker_DICT_4X4_250.png"

    img_1 = read_charuco_board(ImagePath_1)
    img_2 = read_charuco_board(ImagePath_2)
    img_1_display = img_1.copy()
    img_2_display = img_2.copy()

    #Create CharUco board and dictionary
    charucodictionary,board = create_board_dictionary()

    # 2. Initialize the Detector
    params = cv2.aruco.DetectorParameters()
    charuco_detector = cv2.aruco.CharucoDetector(board)

    # 3. Load pre-calibrated camera parameters
    # Replace these with your actual calibration data
    camera_matrix = np.array([[800, 0, 320], [0, 800, 240], [0, 0, 1]], dtype=float)
    dist_coeffs = np.zeros((5, 1))

    rv1, tv1 = get_pose(charuco_detector,img_1,camera_matrix,dist_coeffs)
    rv2, tv2 = get_pose(charuco_detector,img_2,camera_matrix,dist_coeffs)

    if rv1 is not None and rv2 is not None:
        rv_rel, tv_rel = calculate_relative_pose(rv1, tv1, rv2, tv2)
        
        # Extract components
        tx, ty, tz = tv_rel.flatten()
        rx, ry, rz = np.degrees(rv_rel).flatten()

        print("--- RELATIVE CAMERA POSE CHANGE ---")
        print(f"Translation (m)   -> X: {tx:.2f}, Y: {ty:.2f}, Z: {tz:.2f}")
        print(f"Rotation (deg)    -> X: {rx:.2f}, Y: {ry:.2f}, Z: {rz:.2f}")
    else:
        print("Could not detect board in both images.")