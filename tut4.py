#color, color coversion (RGB,BGR,HSV) and color detection
import numpy as np
import cv2


cam = cv2.VideoCapture(0)

while True:
    ret,frame = cam.read()

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    light_red = np.array([0,50,90])
    dark_red = np.array([130,255,255])

    mask = cv2.inRange(hsv,light_red,dark_red) 
    result = cv2.bitwise_and(frame,frame,mask=mask)


    cv2.imshow("frame",result)

    if cv2.waitKey(1)==ord('x'):
        break

cam.release()
cv2.destroyAllWindows()



