import cv2

cap = cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()
    if ret:
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        resized_frame =  cv2.resize(gray,(1920,1080))
        cv2.imshow("My cam",resized_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
        
cap.release()
cv2.destroyALLWindows()

#try chnaging the color from BGR to RGB
#try Cropping the frame so that on face is only visible

