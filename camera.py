from picamera2 import Picamera2
from time import sleep
import os
camera = Picamera2()
camera.start()
sleep(5)
camera.capture_file(f'{os.getcwd()}/image.jpg')
camera.stop()
