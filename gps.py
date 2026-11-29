import serial
import pynmea2

gps_serial = serial.Serial("/dev/serial0", baudrate=9600) # data transmitted is written in this file
#baudrate is how many bits transmitted per second

try:
    while True:
        line = gps_serial.readline().decode("ascii", errors="replace")
        if line.startswith("$GPGGA"):
            msg = pynmea2.parse(line)
            print(f"latitude: {msg.latitude}, longitude: {msg.longitude}")
except KeyboardInterrupt:
    print("quitting")