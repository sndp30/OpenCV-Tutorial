import numpy as np
import cv2

cam = cv2.VideoCapture(0)

while True:
    ret,frame = cam.read()
    width = int(cam.get(3))
    height = int(cam.get(4))

    # image = np.zeros(frame.shape, np.uint8)     #an array with value 0s is formed which is black color

    # small_frame = cv2.resize(frame,(0,0),fx=0.5,fy=0.5)

    # image[:height//2,:width//2] = small_frame
    # image[:height//2,width//2:] = small_frame
    # image[height//2:,:width//2] = small_frame
    # image[height//2:,width//2:] = small_frame




    cv2.imshow('frame',frame)

    if cv2.waitKey(1) == ord('x'):
        break

cam.release()
cv2.destroyAllWindows()
    



