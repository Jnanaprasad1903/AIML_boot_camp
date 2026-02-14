import cv2

img = cv2.imread("C:/Users/Jnana prasad g r/Pictures/bea.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
read_image = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

print(type(read_image))
cv2.imshow("Original",read_image)

cv2.waitKey(0)
cv2.destroyAllWindows()