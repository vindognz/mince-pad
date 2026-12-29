import board
import keypad
import usb_hid
import usb_cdc
import supervisor
import displayio
import i2cdisplaybus
import adafruit_displayio_ssd1306

from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

usb_cdc.data.write_timeout = 0

DOUBLE_TAP_MS = 300
TAP_SHOW_MS = 150
first_tap = None # time of a tap still waiting

keys = keypad.KeyMatrix(
    row_pins=(board.D8, board.D9),
    column_pins=(board.D3, board.D2, board.D1, board.D0),
    columns_to_anodes=True
)

media = ConsumerControl(usb_hid.devices)

actions = {
    1: ConsumerControlCode.SCAN_PREVIOUS_TRACK,
    2: ConsumerControlCode.PLAY_PAUSE,
    3: ConsumerControlCode.SCAN_NEXT_TRACK,
}

displayio.release_displays()
bus = i2cdisplaybus.I2CDisplayBus(board.I2C(), device_address=0x3C)
display = adafruit_displayio_ssd1306.SSD1306(bus, width=128, height=32)

def load_frame(name):
    bitmap = displayio.OnDiskBitmap(f"/bongo/{name}.bmp")
    return displayio.TileGrid(bitmap, pixel_shader=bitmap.pixel_shader)

paws_up = load_frame("up")
taps = [load_frame("left"), load_frame("right")]
next_tap = 0
tap_time = None

screen = displayio.Group()
screen.append(paws_up)
display.root_group = screen

while True:
    event = keys.events.get()

    if event:
        state = "pressed" if event.pressed else "released"
        print(event.key_number, state)

        if event.pressed:
            screen[0] = taps[next_tap]
            next_tap = 1 - next_tap
            tap_time = supervisor.ticks_ms()

            if event.key_number in actions:
                media.send(actions[event.key_number])

            if event.key_number == 5:
                if first_tap is None:
                    first_tap = supervisor.ticks_ms()
                else:
                    usb_cdc.data.write(b"deafen\n")
                    first_tap = None

            if event.key_number == 6:
                usb_cdc.data.write(b"record\n")
            
            if event.key_number == 7:
                usb_cdc.data.write(b"scene\n")

    if tap_time is not None:
        if (supervisor.ticks_ms() - tap_time) % (1 << 29) > TAP_SHOW_MS:
            screen[0] = paws_up
            tap_time = None

    if first_tap is not None:
        waited = (supervisor.ticks_ms() - first_tap) % (1 << 29)

        if waited > DOUBLE_TAP_MS:
            usb_cdc.data.write(b"mute\n")
            first_tap = None