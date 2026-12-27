"""xiao rp2040 · circuitpython. distances in mm, rate in rad/s."""
import time
import json
import board
import busio
import digitalio
import usb_cdc
import adafruit_vl53l1x
import adafruit_mpu6050
import adafruit_gps

port = usb_cdc.data
port.write_timeout = 0.04
i2c = board.I2C()
enable = [digitalio.DigitalInOut(p) for p in (board.D0, board.D1)]
for pin in enable:
    pin.switch_to_output(value=False)
time.sleep(0.05)
sensors = []
for pin, address in zip(enable, (0x30, 0x31)):
    pin.value = True
    time.sleep(0.05)
    sensor = adafruit_vl53l1x.VL53L1X(i2c)
    sensor.set_address(address)
    sensor.distance_mode = 1
    sensor.timing_budget = 50
    sensors.append(sensor)
for sensor in sensors:
    sensor.start_ranging()

imu = adafruit_mpu6050.MPU6050(i2c)
uart = busio.UART(board.TX, board.RX, baudrate=9600, timeout=0.005, receiver_buffer_size=1024)
class Lines:
    def __init__(self):
        self.pending = b""

    @property
    def in_waiting(self):
        return len(self.pending) + uart.in_waiting

    def readline(self):
        if uart.in_waiting:
            self.pending += uart.read(min(uart.in_waiting, 256)) or b""
        if b"\n" in self.pending:
            end = self.pending.index(b"\n") + 1
            line, self.pending = self.pending[:end], self.pending[end:]
            return line
        if len(self.pending) > 256:
            self.pending = b""
        return None

gps = adafruit_gps.GPS(Lines(), debug=False)
last_fix = -10
fix = None
sequence = 0
while True:
    if gps.update():
        if gps.has_fix and gps.latitude is not None and gps.longitude is not None:
            fix = [gps.latitude, gps.longitude]
            last_fix = time.monotonic()
        elif not gps.has_fix:
            fix = None
    if not all(sensor.data_ready for sensor in sensors):
        time.sleep(0.003)
        continue
    values = []
    for sensor in sensors:
        cm = sensor.distance
        sensor.clear_interrupt()
        values.append(None if cm is None else round(cm * 10))
    sequence += 1
    message = dict(seq=sequence, mm=values, yaw=round(imu.gyro[2], 4),
                   gps=fix if time.monotonic() - last_fix < 3 else None)
    if port.connected:
        port.write((json.dumps(message) + "\n").encode())
