import board
import keypad
import usb_hid
import usb_cdc
import supervisor

from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

DOUBLE_TAP_MS = 300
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

while True:
    event = keys.events.get()

    if event:
        state = "pressed" if event.pressed else "released"
        print(event.key_number, state)

        if event.pressed:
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

    if first_tap is not None:
        waited = (supervisor.ticks_ms() - first_tap) % (1 << 29)

        if waited > DOUBLE_TAP_MS:
            usb_cdc.data.write(b"mute\n")
            first_tap = None