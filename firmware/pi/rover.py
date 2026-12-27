"""short, supervised obstacle avoidance trial. telemetry only unless --arm."""
import argparse
import json
import time
from contextlib import ExitStack


def drive(frame, previous):
    seq, pair = frame["seq"], frame["mm"]
    if type(seq) is not int or seq <= previous or len(pair) != 2:
        raise ValueError("old or malformed packet")
    if any(type(x) is not int or not 40 <= x <= 4000 for x in pair):
        raise ValueError("range unavailable")
    left, right = pair
    if min(pair) <= 350:
        return 0, 0
    if min(pair) < 650:
        if abs(left - right) < 90:
            return 0, 0
        return (16, 5) if left < right else (5, 16)
    return 18, 18


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", help="xiao data port, e.g. /dev/ttyACM1")
    parser.add_argument("--arm", action="store_true", help="enable wheel outputs")
    parser.add_argument("--seconds", type=float, default=3)
    args = parser.parse_args()
    if not 0 < args.seconds <= 10:
        parser.error("choose a duration up to 10 seconds")
    import serial
    with ExitStack() as stack:
        wire = stack.enter_context(serial.Serial(args.port, 115200, timeout=0.16))
        motors = []
        if args.arm:
            from robot_hat import Motor, PWM
            for n in (12, 14, 16, 18):
                motor = Motor(PWM(n), PWM(n + 1), mode=2)
                stack.callback(motor.speed, 0)
                motors.append(motor)
        wire.reset_input_buffer()
        wire.readline()  # discard any fragment
        last = -1
        good = 0
        start = time.monotonic()
        while time.monotonic() - start < args.seconds:
            before = time.monotonic()
            line = wire.read_until(b"\n", 256)
            now = time.monotonic()
            if now - start >= args.seconds:
                break
            if (not line.endswith(b"\n") or now - before > .16 or wire.in_waiting > 256):
                raise TimeoutError("sensor stream stalled or backlogged")
            frame = json.loads(line)
            if not args.arm:
                print(frame, flush=True)
                continue
            left, right = drive(frame, last)
            if last >= 0 and frame["seq"] != last + 1:
                raise ValueError("lost packet")
            last = frame["seq"]
            if not (left or right):
                break
            good += 1
            if good >= 3:
                # m1 front left, m2 rear left, m3 front right, m4 rear right
                for motor, speed in zip(motors, (left, left, -right, -right)):
                    motor.speed(speed)


if __name__ == "__main__":
    main()
