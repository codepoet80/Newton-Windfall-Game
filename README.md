# Windfall

![Windfall on a MessagePad 2000 screen](images/game.png)

An orchard matching game for the Apple MessagePad 2000 and 2100 (Newton OS 2.1), and the Einstein emulator. About 98K.

Swap neighbours to line up three or more of a kind, and fill the three baskets before the swaps run out. The wind changes with each level, and pieces fall the way it blows: down, left, up or right. A line of four or more earns a gust (up to three), which clears a whole line along the wind.

Drag a piece towards its neighbour, or tap one and then the other. The game is saved when you close it, and it works with the screen turned either way.

## Installing

Download `Windfall.newtonpkg` and install it with Newton Connection, or any other package installer, on the internal store or a card. Tested on a real Newton and in Einstein.

## Building

- `makeart.py` draws the pictures and makes the sounds, and writes `art.newtonscript` (needs ImageMagick).
- `ntxbuild.sh Windfall.newtonproj` (Newton-Toolkit/Tools) builds `Windfall.newtonpkg`. NTX sometimes crashes while building; run it again.

The code, pictures and sounds were all made for this project.
