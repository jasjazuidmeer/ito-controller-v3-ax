# Firmware

The [reference ESP32-S3 port](reference-rev-l-esp32s3/) comes from [luciddreams/ito-controller](https://github.com/luciddreams/ito-controller/tree/0ebdb9c93ef75129ee87d4a1aaec636517240f6c/firmware/esp32s3). Its source documentation is retained with the code. It targets revision L, with commissioning and power gates designed for that revision.

## AX status

No AX-qualified firmware was found in the local AX package. Do not flash the reference code onto an energized AX controller. GPIO mapping, boot states, safety interlocks, DAC and expander behavior, sensor scaling and calibration must be checked against the AX schematic and physical board first.

Keep power outputs disabled until the AX port and independent hardware tests have been reviewed. Do not commit Wi-Fi passwords, tokens or local credential headers.
