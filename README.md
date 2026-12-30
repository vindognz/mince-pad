# Mince Pad

Mince Pad is a custom, 8-key macropad, featuring an open case aesthetic for easy access to the MCU boot / reset buttons.

I've wanted a Stream Deck for ages, but couldn't justify spending $100+ on one. So, I made Mince Pad as a FOSS alternative with custom keybinds.

## Features
* Media keys (prev, pause/play, next)
* Discord mute/deafen 
* OBS record toggler/scene switcher
* OLED bongo cat

## Firmware
The board runs CircuitPython, with `host.py` running on the PC handling Discord and OBS interactions. The PC side is tested using typed commands instead of serial communication, the board code is untested until I have the hardware.

## Pictures
### 3D render:

<img src="images/3d_render.png" width=700>

### Schematic:

<img src="images/schematic.png" width=700>

### PCB:

<img src="images/pcb.png" width=700>

## Credits
Bongo cat frames converted to BMP from [dancarroll/qmk-bongo](https://github.com/dancarroll/qmk-bongo) (GPL-2.0), based on work by j-inc, with art by [@pixelbenny](https://twitter.com/pixelbenny).

## BOM
|Part|Type|Quantity|Unit price (NZD)|Line total (NZD)|Link|Vendor|Funding|Notes|
|---|---|---|---|---|---|---|---|---|
|0.91in 128x32 I2C OLED (SSD1306)|Part|1|7.60|7.60|https://www.aliexpress.com/item/1005006764984043.html|AliExpress|Grant|Before tax and shipping|
|MX 5-pin switches (5, brown tactile)|Part|1|9.59|9.59|https://www.aliexpress.com/item/1005004669222541.html|AliExpress|Grant|Before tax and shipping|
|MX 5-pin switches (3, brown tactile)|Part|1|7.29|7.29|https://www.aliexpress.com/item/1005004669222541.html|AliExpress|Grant|Before tax and shipping|
|Keycaps (10, white)|Part|1|7.19|7.19|https://www.aliexpress.com/item/1005005513800132.html|AliExpress|Grant|Before tax and shipping|
|Seeed XIAO RP2040|Part|1|9.09|9.09|https://www.aliexpress.com/item/1005011828090971.html|AliExpress|Grant|Unsoldered module; before tax and shipping|
|1N4148W diode SOD-123 (10, so 2 extra)|Part|1|3.90|3.90|https://www.aliexpress.com/item/1005013816951544.html|AliExpress|Grant|Before tax and shipping|
|PCB fabrication|PCB|1|6.51|6.51|https://cart.jlcpcb.com/quote|JLCPCB|Grant|Includes shipping|
|M2 screws (6 needed)|Part|1|0.50|0.50|https://www.anzor.co.nz/machine-screws/pan-machine-screws-pozi/304-stainless/m2-304-stainless/m2-x-5-304-pan-pozi-mscrew|Anzor|Grant|Local store, estimated price|
|3D printed plate|3D printed|1|5.00|5.00||N/A|Paying myself|Paying my friend to print it|
|USB-C data cable|Part|1|10.00|10.00|https://www.kmart.co.nz/product/usb-a-to-usb-c-cable-1m-black-43721009/|Kmart|Already own|Already bought, reusing for this project|
|AliExpress Shipping|Shipping|1|21.60|21.60||AliExpress|Grant||
|AliExpress tax|Tax or fee|1|9.54|9.54||AliExpress|Grant||
|Total||||97.81|||||
|Grant total||||82.81|||||
