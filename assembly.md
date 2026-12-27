# v0.2 · bench notes

all dimensions in mm. forward is +x, left is +y, ground is z = −7. the body needs a 333 × 244 bed plus brim. [print counts](stl/quantities.csv) · [hole checks](checks/holes.csv)

## before ordering four motors

- match one [jgb37-520, 30:1](https://www.aslongdcmotor.com/photo/aslongdcmotor/document/26544/catalog%20aslong%20motor_PDF00.pdf#page=29) to the drawing. check the 37 diameter, 22 gearbox, 7 offset, 6 boss length, 6 × 15.5 shaft and 12 flat length. the vendor variant is unconfirmed.
- the [hat](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/features.html) supplies 5 v to a nominal 12 v motor. check starting torque under load and current on a current-limited bench supply first. stay below 1.8 a per channel and 5 a total on the 5 v rail, including pi and servos. simultaneous startup is unverified.
- print one clamp, hub and tyre first. check nut pockets, clamp grip, tyre retention, insert fit and shaft clearance. the nominal gap at the flat is only 0.1. ream or adjust for printer error.

## assembly order

1. fit eight m3 inserts in the chassis and four in the mast. test the 4.3 bore on scrap first. tap the 2.5 clamp pilots m3, the 2.1 board pilots m2.5 and the 1.7 servo pilots m2. check blind depths.
2. use clamp a front left and rear right. use b on the other corners. attach from inside with two m3 × 10 each. point the offset down, gearbox face 64 from the centreline. pinch with m3 × 25 and nut. fit a nut and m3 × 8 flat point screw against each shaft flat. check rotation by hand.
3. mount the [tof boards](https://github.com/adafruit/Adafruit-VL53L1X-PCB) before the pi. use the lower hole at smaller y and the opposite upper hole on each board. use two m2.5 × 4 each. verify the window clears the beam.
4. fit gps and xiao carrier with four m2.5 × 4 each. confirm gps pitch 30 × 20. cut perfboard to 33.02 × 22.86 and drill four 2.8 holes on 27.94 × 17.78 centres. isolate the screw heads from copper. solder the xiao on headers, usb facing the rear. tape the imu level to its pad.
5. check the cooler, gpio engagement and cable exits before securing the pi and hat. the model assumes 28 between boards. use the actual connector stack to set spacer height. thread the 20 wide strap through the floor and secure the stock pack. check the lead reaches without tension. charge only via the hat with drive off.
6. fit the mast with four m3 × 10 from under the loose lid. feed the ribbon through the raised lid slot and the servo lead through the mast before mounting pan. check both [mg90s](https://towerpro.com.tw/product/mg90s-3/) ear pitches (27.7), output offset (5.6) and horn spacing (18). centre unloaded servos first.
7. mount pan before the yoke and tilt from inside the yoke. use four m2 × 6 for the ears, two for the pan horn and the supplied centre screws. attach the shell with two countersunk m2 × 4 through the opposite access holes at zero tilt. use m3 × 10 and a 0.5 washer for the pivot. leave it free to turn.
8. insert the camera from behind and secure with four m2 × 6. leave cable slack. check the full sweep by hand, then close with eight m3 × 8 button heads.

## limits

the cad uses simplified boards and fasteners. verify the actual gps, pi stack, usb plug depth, servo splines, camera lens and ribbon bend before printing the full set. no wire paths, thread profiles, tyre slip, impact loads, heat or runtime were physically tested. the rear cutouts are unused. the case is open to dust and water.
