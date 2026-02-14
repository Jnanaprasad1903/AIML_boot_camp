'''
you have to build a program where user would enter the path in terminal and  you will return a resized img of that input

save it and show on the window also, folder name which you would save must be named as op in root folder of your prorgram

'''

import cv2
input = input("Enter the path of the image: ")
img = cv2.imread(input)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
resized = cv2.resize(img,(400,400))
cv2.imshow("Resized Image",resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

import os

cv2.imwrite("resized_image.jpg", resized)
output_path = os.path.abspath("resized_image.jpg")
