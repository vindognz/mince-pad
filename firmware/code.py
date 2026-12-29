import board
import keypad

keys = keypad.KeyMatrix(
    row_pins=(board.D8, board.D9),
    column_pins=(board.D3, board.D2, board.D1, board.D0),
    columns_to_anodes=True
)

while True:
    event = keys.events.get()

    if event:
        state = "pressed" if event.pressed else "released"
        print(event.key_number, state)
