# Prototype assembly

1. Confirm the PCB revision against the actual order and review the BOM, placement data and stencil orientation.
2. Inspect bare boards and verify footprints against the actual purchased components. Confirm polarity and pin 1 for diodes, ICs, LEDs and electrolytic capacitors.
3. Apply top-side paste using the stencil. Place and inspect SMD components before reflow using the paste manufacturer's profile.
4. Inspect solder joints and continuity. Fit through-hole parts and connectors afterward.
5. Before powering the board, inspect for shorts and verify interlocks. Use a current-limited supply and dummy loads for supervised commissioning. Leave heater and TEC loads disconnected until the power stages have been qualified.

The XIAO ESP32-S3 module is socketed and is not included in the AX BOM. Confirm it separately. Do not use the revision-L reference firmware to energize AX.
