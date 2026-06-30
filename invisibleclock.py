import cv2
import time
import numpy as np

cam = cv2.VideoCapture(0)
time.sleep(1)
bg = 0
for i in range(30):
    ret, bg = cam.read()
    if not ret:
        continue
bg = np.flip(bg, axis=1)
while cam.isOpened():
    ret, frame = cam.read()
    if not ret:
        break
    frame = np.flip(frame, axis=1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red = np.array([100, 40, 40])
    upper_red = np.array([100, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red, upper_red)
    lower_red = np.array([155, 40, 40])
    upper_red = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red, upper_red)
    mask1 = mask1 + mask2
    kernel = np.ones((3, 3), np.uint8)
    mask1 = cv2.morphologyEx(mask1, cv2.MORPH_OPEN, kernel)
    # mask1 = cv2.morphologyEx(mask1, cv2.MORPH_CLOSE, kernel)
    mask1 = cv2.dilate(mask1, kernel, iterations=1)
    mask2 = cv2.bitwise_not(mask1)
    res = cv2.bitwise_and(frame, frame, mask=mask2)
    res = cv2.bitwise_and(res, bg, mask=mask1)
    cv2.imshow("res", res)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
