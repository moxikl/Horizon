# Horizon

Horizon v0.2 is a four-wheel rover with a 3D printed chassis, two front distance sensors, and a camera on a pan and tilt mount. The prototype explores short runs with obstacle avoidance. The tilt axis lets the camera look down at the ground ahead of the wheels.

> **Engineering draft.** Fit and motion have been checked in CAD. Hardware assembly and on-device testing are pending. AI assisted with the CAD revisions and produced the draft firmware, wiring diagram, and documentation. See [Fabricate submission status](docs/fabricate.md).

![Horizon v0.2 assembled in FreeCAD](images/rover.png)

## Build files

| Area | Files |
| --- | --- |
| CAD | [FreeCAD assembly](cad/horizon-v0.2.FCStd) · [Full assembly STEP](cad/horizon-v0.2.step) · [Base v0.2 model](cad/base-v0.2.FCStd) |
| Fabrication | [STL files](stl/) · [Print quantities and dimensions](stl/quantities.csv) · [Assembly guide](assembly.md) |
| Electronics | [Editable wiring diagram](wiring/horizon-v0.2.drawio) · [Pin map](wiring/connections.csv) |
| Firmware | [Setup guide](firmware/setup.md) · [Raspberry Pi](firmware/pi/) · [XIAO RP2040](firmware/xiao/) |
| Checks | [Geometry and mesh results](checks/checks.json) · [Camera sweep](checks/sweep.json) · [How to reproduce](checks/scope.md) |

| Drive | Electronics bay | Pan and tilt |
| --- | --- | --- |
| ![Drive and motor clamps](images/drive.png) | ![Electronics with the lid removed](images/electronics.png) | ![Camera mount detail](images/camera.png) |

## Wiring

[Edit both sheets in draw.io](wiring/horizon-v0.2.drawio) · [Pin map](wiring/connections.csv)

![Power, drive and camera wiring](wiring/drive.svg)

<details>
<summary>Sensor wiring</summary>

![XIAO RP2040, ToF, IMU and GPS wiring](wiring/sensors.svg)

</details>

## Bill of materials

[Download BOM.csv](BOM.csv) · Prices in EUR, including delivery to Germany. Motor, hardware, and printing prices are estimates. The Raspberry Pi 5, Robot HAT V5, and stock battery are already on hand.

| Part | Type | Qty | Unit price (€) | Line total (€) |
| --- | --- | ---: | ---: | ---: |
| [jgb37-520 · 12 v, 200 rpm](https://www.ebay.de/itm/405087843465) | Part | 4 | 11.80 | 47.20 |
| [xh 2-pin motor lead · 20 cm](https://www.berrybase.de/detail/019234a3674370c68fd518ce8d3626b8?search=jst-xh) | Part | 4 | 0.35 | 1.40 |
| [ceramic capacitor kit](https://www.roboter-bausatz.de/p/300-kerkos-im-set-keramikkondensatoren-mit-30-werten-zu-je-10-stueck) | Part | 1 | 2.82 | 2.82 |
| [mg90s metal gear servo](https://www.roboter-bausatz.de/p/mg90s-micro-servo-motor) | Part | 2 | 4.54 | 9.08 |
| [5 mp camera · rpi-cam-a](https://www.berrybase.de/5mp-kamera-fuer-raspberry-pi) | Part | 1 | 5.90 | 5.90 |
| [pi camera cable · 300 mm](https://www.berrybase.de/raspberry-pi-camera-cable-standard-mini-300mm) | Part | 1 | 2.30 | 2.30 |
| [adafruit vl53l1x · 3967](https://www.berrybase.de/adafruit-vl53l1x-time-of-flight-distance-sensor-~30-to-4000mm) | Part | 2 | 16.90 | 33.80 |
| [xiao rp2040](https://www.berrybase.de/seeed-xiao-rp2040-microcontroller) | Part | 1 | 6.30 | 6.30 |
| [usb-a to usb-c · 50 cm](https://www.berrybase.de/usb-c-2.0-sync-ladekabel-a-stecker-c-stecker-schwarz/laenge-0-50m) | Part | 1 | 2.70 | 2.70 |
| [neo-6m + antenna · gy-gps6mv2](https://www.berrybase.de/u-blox-neo-6m-gps-ttl-empfaenger-inkl.-antenne/) | Part | 1 | 6.90 | 6.90 |
| [gy-521 · mpu6050](https://www.roboter-bausatz.de/p/3-achsen-beschleunigungs-lagesensor-gy-521-mpu-6050) | Part | 1 | 3.49 | 3.49 |
| [verbatim microsdhc · 16 gb](https://www.berrybase.de/verbatim-microsdhc-class-10-speicherkarte-16gb) | Part | 1 | 8.90 | 8.90 |
| [raspberry pi 5 active cooler](https://www.berrybase.de/raspberry-pi-active-cooler-luefter-fuer-raspberry-pi-5) | Part | 1 | 5.90 | 5.90 |
| [usb-c supply · 5.1 v, 3 a](https://www.berrybase.de/offizielles-raspberry-pi-usb-c-netzteil-5-1v-3-0a-eu-weiss) | Part | 1 | 7.90 | 7.90 |
| [4-core wire · 5 m](https://www.berrybase.de/vierlingslitze-isoliert-4x0-25mm-fuer-rgb-led-stripes-5m) | Part | 1 | 4.90 | 4.90 |
| [heat shrink · 100 pieces](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz) | Part | 1 | 2.20 | 2.20 |
| [female jumper ribbon · 40](https://www.berrybase.de/40pin-jumper-dupont-kabel-female-female-trennbar/laenge-0-20-m) | Part | 1 | 1.80 | 1.80 |
| [2.54 mm pin strip · 40 pins](https://www.berrybase.de/stiftleiste-1x-40-polig-rm-2-54-gerade) | Part | 1 | 0.60 | 0.60 |
| [perfboard · 9 × 15 cm](https://www.roboter-bausatz.de/p/doppelseitige-lochrasterplatine-9-x-15-cm) | Part | 1 | 2.95 | 2.95 |
| [cable ties · 100 pieces](https://www.berrybase.de/kabelbinder-uv-bestaendig-nylon-100-stueck/farbe-transparent/masse-80x2-4mm) | Part | 1 | 0.50 | 0.50 |
| [hook and loop straps · 5](https://www.berrybase.de/kabelbinder-klettverschluss-l-300-mm-x-b-20-mm-5-stueck-mit-schlaufe-schwarz) | Part | 1 | 3.90 | 3.90 |
| [double-sided tape · 5 m](https://www.berrybase.de/montage-klebeband-doppelseitig-2mm-acryl-transparent-5m) | Part | 1 | 6.90 | 6.90 |
| [gpio stacking header · 2 × 20](https://www.berrybase.de/stacking-header-fuer-raspberry-2x20-40-polig-rm-2-54) | Part | 1 | 1.60 | 1.60 |
| [m2.5 standoff · 20 mm](https://www.berrybase.de/abstandshuelse-metall-mit-gewinde-innen-aussen-m2-5-laenge-20-mm) | Part | 4 | 0.69 | 2.76 |
| [m2.5 standoff · 8 mm](https://www.berrybase.de/abstandshuelse-metall-mit-gewinde-innen-aussen-m2-5-laenge-8-mm) | Part | 4 | 0.50 | 2.00 |
| [m2.5 washer · 0.6 mm](https://www.berrybase.de/unterlegscheibe-metall-rund-m2-5-d5-1mm-h0-6mm) | Part | 4 | 0.04 | 0.16 |
| [m3 insert · 4.8 mm](https://www.berrybase.de/bossard-bn1936-gewindeeinsatz-messing-m3-laenge-4-8mm) | Part | 12 | 0.15 | 1.80 |
| [m3 hex nut · din 934 size](https://www.berrybase.de/bossard-m3-sechskantmutter-stahl-verzinkt-2-4mm-hoehe-5-5mm-schluesselweite) | Part | 8 | 0.05 | 0.40 |
| [m3 × 10 socket · 100 pack](https://www.schraubenking.at/M3-x-10mm-Zylinderschrauben-DIN912-Edelstahl-A2-P003066) | Part | 1 | 2.06 | 2.06 |
| [m3 × 25 socket · 10 pack](https://www.schraubenking.at/M3-x-25mm-Zylinderschrauben-DIN912-Edelstahl-A2-P000572) | Part | 1 | 0.86 | 0.86 |
| [m3 × 8 set screw · 10 pack](https://www.schraubenking.at/M3-x-8mm-Gewindestift-Kegelkuppe-DIN913-Edelstahl-A2-P005088) | Part | 1 | 0.68 | 0.68 |
| [m3 × 8 button · 100 pack](https://www.schraubenking.at/M3-x-8mm-Linsenflachkopfschraube-ISK-ISO7380-1-Edelstahl-A2-P002711) | Part | 1 | 2.02 | 2.02 |
| [m3 washer · 0.5 mm · 100 pack](https://www.schraubenking.at/32mm-Unterlegscheiben-DIN125-Stahl-verzinkt-P002539) | Part | 1 | 0.83 | 0.83 |
| [m2 × 6 socket · 10 pack](https://www.schraubenking.at/M2-x-6mm-Zylinderschrauben-DIN912-Edelstahl-A2-P003960) | Part | 2 | 0.78 | 1.56 |
| [m2 × 4 countersunk · 100 pack](https://www.schraubenking.at/M2-x-4mm-Senkschrauben-TX-ISO14581-Edelstahl-A2-P005632) | Part | 1 | 1.55 | 1.55 |
| [m2.5 × 6 socket · 10 pack](https://www.schraubenking.at/M25-x-6mm-Zylinderschrauben-DIN912-Edelstahl-A2-P005010) | Part | 1 | 0.83 | 0.83 |
| [m2.5 × 4 socket · 10 pack](https://www.schraubenking.at/M25-x-4mm-Zylinderschrauben-DIN912-Edelstahl-A2-P004924) | Part | 2 | 0.82 | 1.64 |
| [print estimate · 13 petg + 4 tpu](https://printlegion.hackclub.com/docs/printers) | 3D printed | 1 | 73.43 | 73.43 |
| [delivery · berrybase](https://www.berrybase.de/versand-und-zahlungsbedingungen) | Shipping | 1 | 4.95 | 4.95 |
| [delivery · roboter-bausatz](https://www.roboter-bausatz.de/c/information/versand-und-zahlung/) | Shipping | 1 | 4.45 | 4.45 |
| [delivery · schraubenking](https://www.schraubenking.at/Versandinformationen) | Shipping | 1 | 5.90 | 5.90 |
| [delivery · motors](https://www.ebay.de/itm/405087843465) | Shipping | 1 | 5.00 | 5.00 |
| [delivery · prints](https://printlegion.hackclub.com/docs/printers) | Shipping | 1 | 9.00 | 9.00 |
| **Total including delivery** | | | | **291.82** |
