import cv2
import numpy as np

# Select aruco dictionary
ARUCO_DICT = cv2.aruco.DICT_4X4_250
aruco_dict = cv2.aruco.getPredefinedDictionary(ARUCO_DICT)

marker_id = 19
marker_size = 400

marker_image = cv2.aruco.generateImageMarker(aruco_dict,marker_id,marker_size)

SAVE_NAME = 'ArUco_Marker_DICT_4X4_250.png'
cv2.imshow("img", marker_image)
cv2.waitKey(2000)
cv2.imwrite(SAVE_NAME, marker_image)