import cv2
from picamera2 import Picamera2


hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

picam2 = Picamera2()
picam2.start()

while True:
    frame = picam2.capture_array()
    gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)

    boxes, weights = hog.detectMultiScale(
        gray,
        winStride=(8, 8),
        padding=(8, 8),
        scale=1.05,
    )

    vis = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    for (x, y, w, h), weight in zip(boxes, weights):
        if weight < 0.4:
            continue
        cv2.rectangle(vis, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow("HOG people demo", vis)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
picam2.stop()
cv2.destroyAllWindows()
