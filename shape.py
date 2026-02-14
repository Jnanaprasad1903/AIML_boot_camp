import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Blur (very important for better detection)
    gray = cv2.GaussianBlur(gray, (9, 9), 2)

    output = frame.copy()

    circles = cv2.HoughCircles(
        gray,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=100,
        param1=100,
        param2=30,
        minRadius=20,
        maxRadius=200
    )

    if circles is not None:
        circles = np.round(circles[0, :]).astype("int")

        for (x, y, r) in circles:
            # Draw outer circle
            cv2.circle(output, (x, y), r, (0, 255, 0), 4)
            # Draw center point
            cv2.circle(output, (x, y), 2, (0, 0, 255), 3)

    cv2.imshow("Output", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
