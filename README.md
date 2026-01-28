# Mangodude's Macropad

My general purpose macropad with 6 keys, 2 backlight LEDs an OLED screen and a rotary encoder. OLED screen can display various data via serial communication. The keyboard uses 2 different layers. Each key is a macro for opening a certain program on my computer.

![Macropad](imgs/hackpad_overall.png)

## Schematic

![Schematic](imgs/schematic.png)

## PCB

![PCB](imgs/pcb.png)

## Case

![Case](imgs/case.png)

## BOM

- 6x Cherry MX Switches
- 2x SK6812 MINI Leds
- 1x XIAO RP2040
- 6x Blank DSA Keycaps
- 4x M3x16 Bolt
- 4x M3 Heatset
- 1x EC11 Rotary encoder
- 1x SSD1306 128x32 OLED display

## Firmware

- KMK and script on PC to send time and weather data to XIAO RP2040
