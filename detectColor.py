import cv2
import numpy as np
def empty(a):
    pass
def trackbars():
    cv2.namedWindow("Trackbars")
    cv2.resizeWindow("Trackbars",640,240)
    cv2.createTrackbar("Hue Min", "Trackbars",0,179,empty)
    cv2.createTrackbar("Hue Max", "Trackbars",179,179,empty)
    cv2.createTrackbar("Sat Min", "Trackbars",0,255,empty)
    cv2.createTrackbar("Sat Max", "Trackbars",255,255,empty)
    cv2.createTrackbar("Val Min", "Trackbars",0,255,empty)
    cv2.createTrackbar("Val Max", "Trackbars",255,255,empty)
def getCountours(mask, drawOn, smoothing_factor=0.5):
    countours, Hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    prev_bboxes = []  # Initialize a list to store previous bounding boxes for smoothing

    for cnt in countours:
        area = cv2.contourArea(cnt)
        if area > 500:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(drawOn, (x, y), (x + w, y + h), (0, 255, 0), 5)

    
    
def stackImages(scale, imgArray):
    rows = len(imgArray)
    cols = len(imgArray[0])
    rowsAvailable = isinstance(imgArray[0], list)
    width = imgArray[0][0].shape[1]
    height = imgArray[0][0].shape[0]
    
    if rowsAvailable:
        for x in range(0, rows):
            for y in range(0, cols):
                if imgArray[x][y].shape[:2] == imgArray[0][0].shape[:2]:
                    imgArray[x][y] = cv2.resize(imgArray[x][y], (0, 0), None, scale, scale)
                else:
                    imgArray[x][y] = cv2.resize(imgArray[x][y], (imgArray[0][0].shape[1], imgArray[0][0].shape[0]), None, scale, scale)
                if len(imgArray[x][y].shape) == 2:
                    imgArray[x][y] = cv2.cvtColor(imgArray[x][y], cv2.COLOR_GRAY2BGR)
        imageBlank = np.zeros((height, width, 3), np.uint8)
        hor = [imageBlank] * rows
        for x in range(0, rows):
            hor[x] = np.hstack(imgArray[x])
        ver = np.vstack(hor)
    else:
        for x in range(0, rows):
            if imgArray[x].shape[:2] == imgArray[0].shape[:2]:
                imgArray[x] = cv2.resize(imgArray[x], (0, 0), None, scale, scale)
            else:
                imgArray[x] = cv2.resize(imgArray[x], (imgArray[0].shape[1], imgArray[0].shape[0]), None, scale, scale)
            if len(imgArray[x].shape) == 2:
                imgArray[x] = cv2.cvtColor(imgArray[x], cv2.COLOR_GRAY2BGR)
        ver = np.hstack(imgArray)
    return ver

def gettrackbars():

    h_min=cv2.getTrackbarPos("Hue Min","Trackbars")
    h_max=cv2.getTrackbarPos("Hue Max","Trackbars")
    s_min=cv2.getTrackbarPos("Sat Min","Trackbars")
    s_max=cv2.getTrackbarPos("Sat Max","Trackbars")
    v_min=cv2.getTrackbarPos("Val Min","Trackbars")
    v_max=cv2.getTrackbarPos("Val Max","Trackbars")

    lower=np.array([h_min,s_min,v_min])
    upper=np.array([h_max,s_max,v_max])
    return lower,upper
def get_limits(color):
    c = np.uint8([[color]])  # Convert the BGR color to a NumPy array
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)  # Convert BGR to HSV

    # Define a range around the HSV value
    lowerLimit = np.array([hsvC[0][0][0] - 10, 100, 100], dtype=np.uint8)
    upperLimit = np.array([hsvC[0][0][0] + 10, 255, 255], dtype=np.uint8)

    return lowerLimit, upperLimit