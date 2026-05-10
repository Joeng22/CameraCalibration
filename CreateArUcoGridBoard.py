import os
import numpy as np
import cv2

# ------------------------------
# ENTER YOUR PARAMETERS HERE:
ARUCO_DICT = cv2.aruco.DICT_4X4_250
SQUARES_VERTICALLY = 11
SQUARES_HORIZONTALLY = 8
MARKER_LENGTH = 0.025
MARKER_SEPARATION = 0.005
LENGTH_PX = 640   # total length of the page in pixels
MARGIN_PX = 20    # size of the margin in pixels
SAVE_NAME = 'arUcoMarkerGrid_DICT_4X4_250.png'
# ------------------------------

def create_and_save_new_board():
    dictionary = cv2.aruco.getPredefinedDictionary(ARUCO_DICT)
    board = cv2.aruco.GridBoard((SQUARES_VERTICALLY, SQUARES_HORIZONTALLY), MARKER_LENGTH, MARKER_SEPARATION, dictionary)
    size_ratio = SQUARES_HORIZONTALLY / SQUARES_VERTICALLY
    print(" #### :" ,LENGTH_PX, int(LENGTH_PX*size_ratio), size_ratio)
    img = cv2.aruco.GridBoard.generateImage(board, (LENGTH_PX, 480), marginSize=MARGIN_PX)
    cv2.imshow("img", img)
    cv2.waitKey(2000)
    cv2.imwrite(SAVE_NAME, img)

create_and_save_new_board()