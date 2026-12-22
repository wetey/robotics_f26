from time import sleep
import cv2
from picamera2 import Picamera2

picam2 = Picamera2()
picam2.start()
sleep(2)  
rgb = picam2.capture_array()
picam2.stop()
cv2.imwrite("my_image.jpg", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
img = cv2.imread("my_image.jpg")
if img is None:
    raise RuntimeError("failed to read my_image.jpg")
cv2.imshow("Photo Window", img)
cv2.waitKey(0) 
cv2.destroyAllWindows()
