import cv2

cam = cv2.VideoCapture(0)

while True:
    ret,frame = cam.read()
    width = int(cam.get(3))
    height = int(cam.get(4))


    cv2.imshow("frame",frame)

    if cv2.waitKey(1) == ord('x'):
        break

cam.release()
cv2.destroyAllWindows()