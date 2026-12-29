import board
import keypad
import usb_hid
import usb_cdc

from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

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

while True:
    event = keys.events.get()

    if event:
        state = "pressed" if event.pressed else "released"
        print(event.key_number, state)

        if event.pressed:
            if event.key_number in actions:
                media.send(actions[event.key_number])

            if event.key_number == 5:
                usb_cdc.data.write(b"discord\n")