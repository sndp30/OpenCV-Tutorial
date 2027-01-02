import cv2

cam = cv2.VideoCapture(0)

while True:
    ret,frame = cam.read()
    width = int(cam.get(3))
    height = int(cam.get(4))

    img = cv2.line(frame,(0,0),(width,height),(255,0,0),5)
    img = cv2.line(frame,(width,0),(0,height),(0,0,255),5)
    cv2.imshow("frame",img)

    if cv2.waitKey(1) == ord('x'):
        break

cam.release()
cv2.destroyAllWindows()