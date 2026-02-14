import cv2

img = cv2.imread("C:/Users/Jnana prasad g r/Pictures/bea.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
resized = cv2.resize(img,(400,400))
cv2.imshow("Original",resized)

cv2.waitKey(0)
cv2.destroyAllWindows()

#crop
cropped_image = img[100:200,100:200]
cv2.imshow("windows name here",cropped_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

#flip/rotate


#blur
blur = cv2.GaussianBlur(img,(5,5),0)
cv2.imshow("Blurred img",blur)
cv2.waitKey(0)
cv2.destroyAllWindows()