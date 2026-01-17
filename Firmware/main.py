# You import all the IOs of your board
import board
import usb_cdc


# These are imports from the kmk library
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.keypad import KeysScanner
from kmk.keys import KC
from kmk.modules.macros import Press, Release, Tap, Macros
from kmk.modules.layers import Layers
from kmk.extensions.rgb import RGB
from kmk.extensions.oled import OLED
from kmk.modules.encoder import EncoderHandler

PAGE_TIME = 0
PAGE_WEATHER = 1

oled_page = PAGE_TIME
serial = usb_cdc.data

time_str = "--:--"
weather_str = "No data"

def read_serial():
    global time_str, weather_str

    if serial.in_waiting:
        msg = serial.readline().decode().strip()
        tag, value = msg.split("|", 1)

        if tag == "TIME":
            time_str = value
        elif tag == "WEATHER":
            weather_str = value

# This is the main instance of your keyboard
keyboard = KMKKeyboard()

# Add the macro extension
macros = Macros()
keyboard.modules.append(macros)

encoder = EncoderHandler()
encoder.pins = (
    (board.GP28, board.GP27),
)
keyboard.modules.append(encoder)

def encoder_up():
    global oled_page
    oled_page = (oled_page + 1) % 2

def encoder_down():
    global oled_page
    oled_page = (oled_page - 1) % 2
    
encoder.map = [
    (encoder_up, encoder_down),
]

oled = OLED(
    width=128,
    height=32,
    i2c=board.I2C(),
)

def draw_oled(oled):
    read_serial()
    oled.clear()
    
    current_layer = keyboard.active_layers[0] if keyboard.active_layers else 0
    oled.write("Primary Layer\n" if current_layer == 0 else "Secondary Layer\n")

    if oled_page == PAGE_TIME:
        oled.write(f"Time: {time_str}")

    elif oled_page == PAGE_WEATHER:
        oled.write(f"Weather: {weather_str}")

oled.draw = draw_oled
keyboard.extensions.append(oled)

class LayerRGB(RGB):
    def on_layer_change(self, layer):
        if layer == 0:
            self.set_rgb(172, 45, 204)   # violet
        elif layer == 1:
            self.set_rgb(255, 0, 0) # red
        self.show()


rgb = LayerRGB(pixel_pin=board.GP26, num_pixels=2)
keyboard.extensions.append(rgb)


class RGBLayers(Layers):
    def activate_layer(self, keyboard, layer, idx=None):
        super().activate_layer(keyboard, layer, idx)
        rgb.on_layer_change(layer)

    def deactivate_layer(self, keyboard, layer):
        super().deactivate_layer(keyboard, layer)
        rgb.on_layer_change(keyboard.active_layers[0])


keyboard.modules.append(RGBLayers())

# Define your pins here!
PINS = [board.GP29, board.GP0, board.GP1, board.GP2, board.GP4, board.GP3]

# Macros for opening certain Programs
OPEN_SPOTIFY = KC.Macro(KC.LCTRL, KC.LALT, KC.M)
OPEN_DISCORD = KC.Macro(KC.LCTRL, KC.LALT, KC.D)
OPEN_CHROME = KC.Macro(KC.LCTRL, KC.LALT, KC.C)
OPEN_VSCODE = KC.Macro(KC.LCTRL, KC.LALT, KC.V)
OPEN_STEAM = KC.Macro(KC.LCTRL, KC.LALT, KC.S)
OPEN_KICAD = KC.Macro(KC.LCTRL, KC.LALT, KC.K)
OPEN_FUSION = KC.Macro(KC.LCTRL, KC.LALT, KC.F)
OPEN_WSL = KC.Macro(KC.LCTRL, KC.LALT, KC.W)
OPEN_OBS = KC.Macro(KC.LCTRL, KC.LALT, KC.O)
OPEN_BLENDER = KC.Macro(KC.LCTRL, KC.LALT, KC.B)

# Tell kmk we are not using a key matrix
keyboard.matrix = KeysScanner(
    pins=PINS,
    value_when_pressed=False,
)

# Here you define the buttons corresponding to the pins
# Look here for keycodes: https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/keycodes.md
# And here for macros: https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/macros.md
keyboard.keymap = [
    [OPEN_SPOTIFY, OPEN_DISCORD, OPEN_CHROME, OPEN_VSCODE, KC.DF(1), OPEN_STEAM],
    [OPEN_KICAD, OPEN_FUSION, OPEN_WSL, OPEN_OBS, KC.DF(0), OPEN_BLENDER],
]

# Start kmk!
if __name__ == '__main__':
    keyboard.go()