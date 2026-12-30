import cv2

img = cv2.imread("assets/image.jpg",-1)
img = cv2.resize(img,(600,600))

img = cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
cv2.imshow("image",img)


cv2.waitKey(0)
cv2.destroyAllWindows()



