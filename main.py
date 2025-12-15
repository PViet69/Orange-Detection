import cv2
import numpy as np
from detectColor import gettrackbars as get
from detectColor import trackbars as tp
from detectColor import get_limits as lm
from detectColor import stackImages
from detectColor import getCountours
from PIL import Image
# tp()
orange = [0, 165, 255]
cap=cv2.VideoCapture(1)

while True:
    ret,frame=cap.read()

    lower = np.array([0, 147, 150], dtype=np.uint8)
    upper = np.array([84, 255, 233], dtype=np.uint8)

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    frame2=frame.copy()

    mask=cv2.inRange(hsvImage,lower,upper)
    
    getCountours(mask,frame2)

    stacked=stackImages(0.6,[[frame,mask],[mask,frame2]])
    cv2.imshow("frame",stacked)
    if cv2.waitKey(1) & 0xFF==ord('d'):
        break

cap.release()
cv2.destroyAllWindows()