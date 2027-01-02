---
title: "MincePad"
github: "https://github.com/vindognz/mince-pad"
description: "to update: custom knockoff streamdeck"
created_at: "2026-12-03"
total_time: "20h"
---

# December 4, 2026: Scoping and planning
<!-- fabricate:entry 4581 -->

I spent this time figuring out how many keys I'd need, choosing design software, deciding what firmware I'll use and more.

Next up is getting into KiCad!

![](https://fabricate.hackclub-assets.com/fc9f103782d0b22e0bb942bedd3d72132886a21d73d3ad90c2e2b56a28011867/image-png/fabricate-journal-%231.png)

**Total time spent: 1h 30m**

# December 4, 2026 (entry 2): Finished the schematic
<!-- fabricate:entry 4609 -->

I designed the entire schematic for the PCB!

This was relatively easy in KiCad, but I had a few confusing moments with library symbols and footprints.

Got there eventually though, and we're ready to route our PCB!

![](https://fabricate.hackclub-assets.com/a084ad8ca2ef3365b651fa01bc821c5c43ff6d5f3093b6855da05afbd5949079/image-png/schematic.png)

**Total time spent: 2h 30m**

# December 6, 2026: Routed the PCB!
<!-- fabricate:entry 4747 -->

I've finished routing the PCB and added some mounting holes for the final assembly.

I also updated the footprints and 3D models a few times to help when I jump into CAD.
(This took me a whilee.)

There's still some final checks to do before moving on, but the board is really starting to come together!

![](https://fabricate.hackclub-assets.com/6343cec52c9b7d5080d5f1b737b96bd0adea6f24b65a919c386413402e93e438/image-png/3d-pcb.png)
![](https://fabricate.hackclub-assets.com/82d90891fb0c831b00d2021aebe117b8e3f7b9d676cbec0c11adfc83f1fe3173/image-png/pcb.png)

**Total time spent: 2h 30m**

# December 9, 2026: PCB tweaks and clean DRC.
<!-- fabricate:entry 5501 -->

In this time, I:
* Resolved all DRC warnings/errors that weren't just cosmetic,
* Filled some void on the back of the PCB with a silkscreen design,
* Exported Gerbers for manufacture.

This was all relatively simple, but I sunk so much time getting the silkscreen perfect.

I think I'm heading into CAD next!

![](https://fabricate.hackclub-assets.com/2b758dd5cb2508b51c5316b97fb022c5de868a770c0332cc7c139a8da5d62cc3/image-png/backsilk.png)
![](https://fabricate.hackclub-assets.com/b384ac8204fb34b6455cc83ab131f4d5e7d0dbce14c9ddc2870f7ef957bbf9bc/image-png/cleandrc.png)

**Total time spent: 2h**

# December 27, 2026: Started on CAD
<!-- fabricate:entry 8018 -->

* Took a break
* Exported .step from KiCad
* Fought Fusion360 (Linux and AutoDesk don't like eachother)
* Decided on a plateless case design with bosses
* Modelled the plate
* Started finding sources for components

This all happened progressively over the time since my last journal.

![](https://fabricate.hackclub-assets.com/490d3bd57aed5a557dfb87a3f5e23f9208003eeb409155ccdf0f008f07405590/image-png/fusion.png)
![](https://fabricate.hackclub-assets.com/1438cafc22d7317b84f8312d35778be4ccc65c6bbe24ede72fccae3ae6237ab5/image-png/plate.png)

**Total time spent: 3h**

# December 29, 2026: Firmware + finished CAD
<!-- fabricate:entry 8395 -->

Yesterday I finished the case in Fusion360, and today was a LOT...

The entire firmware is done, including:
* CircuitPython key matrix + media keys
* Discord mute/deafen button through official RPC
  * Tap/double tap detection
* OBS record and scene switching using WebSocket
* Bongo cat, using the qmk-bongo art (GPL-2.0)

The host software is completely tested and functional (using input() instead of actual serial commands), but the board is completely untested as I don't have the chip yet.

![](https://fabricate.hackclub-assets.com/3688220ed9b5ad4f2b356d57c2ddf786356cec6b77da4b3548ed0b27b34d416e/image-png/bongocat.png)
![](https://fabricate.hackclub-assets.com/6d7a7867ba5e9df9b0193a9c079765c731305af4d0d47c42b125ed9bf7265096/image-png/keylayout.png)

**Total time spent: 4h 30m**

# December 30, 2026: Finishing touches!
<!-- fabricate:entry 8504 -->

Since the last journal I:
* Built the BOM + found a new source for the diodes
* Wrote the README with renders, schematics, PCB and credits
* Added the GPL-2.0 license
* Fixed the .gitignore token typo
* Exported the bottom plate STL
* Had my design sanity checked by my friend

![](https://fabricate.hackclub-assets.com/adf57a8c85550be3584ab532f9993c6f821eabb7dc7d5f391d76d3d9b1b23c65/image-png/sanitychec.png)
![](https://fabricate.hackclub-assets.com/4d4b3a9830ecc71d5ca0435a37ef1e6770186e96c1946feec7163ea7b794a25e/image-png/3d_render.png)

**Total time spent: 3h 30m**

# January 2, 2027: Few firmware tweaks
<!-- fabricate:entry 8848 -->

Review of my firmware led to discovering some undesired behaviour.

In this time, I added graceful handling for dropping serial connections and interactions with the Discord button, while Discord is not running.

A quick journal, but a goodie!

![](https://fabricate.hackclub-assets.com/097367dfbe11b3306b8f6ee13030b6af84e4a6320a152b0d955e52d6f70a98f1/image-png/Screenshot%20from%202027-01-02%2022-40-45.png)
![](https://fabricate.hackclub-assets.com/142d4fd0830f4e4d6760cd0a02001a15a6c23e16aee479dd25a7008f54df8a56/image-png/Screenshot%20from%202027-01-02%2022-41-24.png)

**Total time spent: 30m**
