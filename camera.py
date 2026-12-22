from picamera2 import Picamera2
from time import sleep
import os
camera = PiCamera2()
camera.start_preview()
sleep(5)
camera.capture(f'{os.getcwd()}/image.jpg')
camera.stop_preview()
