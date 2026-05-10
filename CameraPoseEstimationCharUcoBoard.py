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
LENGTH_PX = 640   # total length of the page in pixels
MARGIN_PX = 20    # size of the margin in pixels
SAVE_NAME = 'ChArUco_Marker_DICT_4X4_250.png'
# ------------------------------

def create_new_board():
    dictionary = cv2.aruco.getPredefinedDictionary(ARUCO_DICT)
    board = cv2.aruco.CharucoBoard((SQUARES_VERTICALLY, SQUARES_HORIZONTALLY), SQUARE_LENGTH, MARKER_LENGTH, dictionary)
    size_ratio = SQUARES_HORIZONTALLY / SQUARES_VERTICALLY
    img = cv2.aruco.CharucoBoard.generateImage(board, (LENGTH_PX, int(LENGTH_PX*size_ratio)), marginSize=MARGIN_PX)
    return img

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


if __name__=="__main__":
    #create_new_board()
    ImagePath = r"D:\Joe\AIJoe\Calibration\CameraCalibration\Result\test.png"#ChArUco_Marker_DICT_4X4_250.png"
    img = read_charuco_board(ImagePath)
    img_display = img.copy()
    charucodictionary,board = create_board_dictionary()


    # 2. Initialize the Detector
    params = cv2.aruco.DetectorParameters()
    charuco_detector = cv2.aruco.CharucoDetector(board)

    charuco_corners, charuco_ids, marker_corners, marker_ids = charuco_detector.detectBoard(img)

    # 3. Load pre-calibrated camera parameters
    # Replace these with your actual calibration data
    camera_matrix = np.array([[800, 0, 320], [0, 800, 240], [0, 0, 1]], dtype=float)
    dist_coeffs = np.zeros((5, 1))

    # 4. Visualization
    if charuco_ids is not None:
        # Draw ArUco markers (optional)
        cv2.aruco.drawDetectedMarkers(img_display, marker_corners, marker_ids)
        # Draw ChArUco corners (the white/black intersections)
        cv2.aruco.drawDetectedCornersCharuco(img_display, charuco_corners, charuco_ids, (255, 0, 0))
    else:
        print("****** FAILED Charuco board not detected ********")

    cv2.imshow('ChArUco Detection', img_display)
    cv2.waitKey(0)

    # 4. Use PnP solver if enough corners (minimum 4) are detected
    if charuco_ids is not None and len(charuco_ids) >= 4:
        # Match 2D image points to their corresponding 3D object points
        obj_points, img_points = board.matchImagePoints(charuco_corners, charuco_ids)
        
        # solvePnP estimates rotation (rvec) and translation (tvec)
        # Using SOLVEPNP_ITERATIVE (default) for highest precision
        success, rvec, tvec = cv2.solvePnP(obj_points, img_points, camera_matrix, dist_coeffs)

        if success:
            # Draw the coordinate axes (length = 0.1 meters)
            cv2.drawFrameAxes(img, camera_matrix, dist_coeffs, rvec, tvec, 0.1)
            print(f"Distance: {np.linalg.norm(tvec):.3f}m")

            # tvec is [x, y, z] in the units used for SQUARE_LENGTH (meters)
            tx, ty, tz = tvec.flatten()

            # Get Euler Angles
            pitch, yaw, roll = get_euler_angles(rvec)
            rx, ry, rz = np.degrees(rvec).flatten()

            # Print Output
            output = f"Pitch: {pitch:7.2f} | Yaw: {yaw:7.2f} | Roll: {roll:7.2f}"
            print("ROTATION (degrees): ",output)
            print(f"\rTRANSLATION (m)   -> X: {tx:7.3f} | Y: {ty:7.3f} | Z: {tz:7.3f}", end="")

    cv2.imshow('ChArUco PnP Pose Estimation', img)
    cv2.waitKey(0)

    cv2.destroyAllWindows()