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



if __name__=="__main__":
    #create_new_board()
    ImagePath = r"D:\Joe\AIJoe\Calibration\CameraCalibration\Result\ChArUco_Marker_DICT_4X4_250.png"
    img = read_charuco_board(ImagePath)

    charucodictionary,board = create_board_dictionary()

    # 2. Initialize the Detector
    params = cv2.aruco.DetectorParameters()
    charuco_detector = cv2.aruco.CharucoDetector(board)

    charuco_corners, charuco_ids, marker_corners, marker_ids = charuco_detector.detectBoard(img)

    # 4. Visualization
    if charuco_ids is not None:
        # Draw ArUco markers (optional)
        cv2.aruco.drawDetectedMarkers(img, marker_corners, marker_ids)
        # Draw ChArUco corners (the white/black intersections)
        cv2.aruco.drawDetectedCornersCharuco(img, charuco_corners, charuco_ids, (255, 0, 0))
    else:
        print("****** FAILED Charuco board not detected ********")

    cv2.imshow('ChArUco Detection', img)
    cv2.waitKey(0)

    cv2.destroyAllWindows()