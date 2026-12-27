"""capture one frame with conservative travel around a centred horn."""
import argparse
import time
from contextlib import ExitStack

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pan", type=int, choices=range(-30, 31), default=0, metavar="degrees")
    parser.add_argument("--tilt", type=int, choices=range(-10, 26), default=0, metavar="degrees")
    parser.add_argument("--output", default="frame.jpg")
    args = parser.parse_args()
    from robot_hat import Servo
    from picamera2 import Picamera2
    with ExitStack() as stack:
        cam = Picamera2()
        stack.callback(cam.close)
        cam.configure(cam.create_still_configuration())
        cam.start()
        for pin, angle in (("P0", args.pan), ("P1", args.tilt)):
            servo = Servo(pin)
            stack.callback(servo.pulse_width, 0)
            servo.angle(angle)
        time.sleep(1.5)
        cam.capture_file(args.output)

if __name__ == "__main__":
    main()
