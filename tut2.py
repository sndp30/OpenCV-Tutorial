import numpy as np
import cv2

cam = cv2.VideoCapture(0)

while True:
    ret,frame = cam.read()
    image = np.zeros(frame.shape, np.uint8)     #an array with value 0s is formed which is black color

    cv2.imshow('frame',image)

    if cv2.waitKey(1) == ord('x'):
        break

cam.release()
cv2.destroyAllWindows()
    



