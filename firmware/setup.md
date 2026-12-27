# bench setup

[connections](../wiring/connections.csv) · [hat pinout](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html)

1. install [circuitpython for xiao rp2040](https://circuitpython.org/board/seeeduino_xiao_rp2040/). copy both xiao files to the drive root. from the [matching bundle](https://circuitpython.org/libraries), copy adafruit_bus_device, adafruit_register, adafruit_gps, adafruit_mpu6050 and adafruit_vl53l1x into lib. reconnect usb to enable the data port.
2. use raspberry pi os with i2c enabled. install [robot-hat 2.5.x](https://github.com/sunfounder/robot-hat/tree/2.5.x) per sunfounder and install python3-serial and python3-picamera2. check the hat with `robot_hat doctor`.
3. from firmware/pi run `python3 rover.py /dev/ttyACM1`. select the data port if the number differs. confirm left then right distances in mm, gyro z in rad/s and a gps fix outdoors. gps is telemetry only. check 3.3 v levels before connecting.
4. with the drive disconnected, run `python3 camera.py` to centre both servos and save frame.jpg. verify directions in small steps before attaching horns. try `python3 camera.py --tilt 5`.
5. after the electrical checks, lift the wheels and keep the power switch accessible. run `python3 rover.py /dev/ttyACM1 --arm --seconds 1`. confirm forward polarity for every wheel, then verify stops with an obstacle and by disconnecting the sensor link.

the trial moves after three valid packets, steers away from the nearer side and stops at 350 mm or on invalid data. a blocked process or failed bus can leave pwm running. there is no independent watchdog. use a supervised stand. no waypoint navigation or road testing yet.
