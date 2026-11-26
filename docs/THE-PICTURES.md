# What the cartridge draws

Each of these pictures is a routine of the cartridge replayed outside it: the tiles are loaded the way the ROM loads them and then whatever paints them is called, with its own pointers and its own video addresses. Under each caption is the address of the routine that draws it.

![0x4C77 — the title, painted one pixel row at a time into tiles 0xB8-0xFF from the drawing at 0x4CD0, with the three colour bands of 0x4C5F; the KONAMI of 0x6C42 and the menu of 0x6B99](imagenes/titulo.png)

*0x4C77 — the title, painted one pixel row at a time into tiles 0xB8-0xFF from the drawing at 0x4CD0, with the three colour bands of 0x4C5F; the KONAMI of 0x6C42 and the menu of 0x6B99*

![0x7595 — LEVEL SELECT: PLAYER n and the five lines of 0x75D0, each with its key. It comes up at the start and after every stage cleared](imagenes/level_select.png)

*0x7595 — LEVEL SELECT: PLAYER n and the five lines of 0x75D0, each with its key. It comes up at the start and after every stage cleared*

![0x49B4 — stage 1: the platforms of 0x6705, the ten cards of 0x50AE tucked in (edge only), the fruit of 0x6806, the flowers of 0x6B42 and the panel; on top, the demo's equation in the symbols of 0x7207](imagenes/fase_1.png)

*0x49B4 — stage 1: the platforms of 0x6705, the ten cards of 0x50AE tucked in (edge only), the fruit of 0x6806, the flowers of 0x6B42 and the panel; on top, the demo's equation in the symbols of 0x7207*

![0x6685 — stage 3, with the green bar: the platform tile is 0x05 + (stage / 2) & 3, four colours taking turns](imagenes/fase_3.png)

*0x6685 — stage 3, with the green bar: the platform tile is 0x05 + (stage / 2) & 3, four colours taking turns*

![0x6685 — stage 6, blue. The eight stages are indexed by (stage − 1) & 7 and repeat; what changes afterwards is the crabs' speed](imagenes/fase_6.png)

*0x6685 — stage 6, blue. The eight stages are indexed by (stage − 1) & 7 and repeat; what changes afterwards is the crabs' speed*

![0x6685 — stage 8, yellow, the last distinct one](imagenes/fase_8.png)

*0x6685 — stage 8, yellow, the last distinct one*

![0x5040 — the ten 3x2 card blocks with their digit, and below one tucked in (only the edge of 0x5082), one open with the edge under it, and one half way down](imagenes/tarjetas.png)

*0x5040 — the ten 3x2 card blocks with their digit, and below one tucked in (only the edge of 0x5082), one open with the edge under it, and one half way down*

![0x7207 — the nineteen equation symbols in 2x2 blocks: the digits, plus, minus, times, divide, equals, a blank, the brackets and the question mark](imagenes/simbolos.png)

*0x7207 — the nineteen equation symbols in 2x2 blocks: the digits, plus, minus, times, divide, equals, a blank, the brackets and the question mark*

![0x5156 — the tiles decompressed by RLE in the first third, plus the twelve of 0x5EFF at 0xB8-0xC3](imagenes/tiles.png)

*0x5156 — the tiles decompressed by RLE in the first third, plus the twelve of 0x5EFF at 0xB8-0xC3*

![0x40C3 — the 64 sprites as INIT leaves them: the 22 of 0x56BF twice, their mirrors from 38, the monkey facing left at 32-37 and the face, the apple and the card at 60-63](imagenes/sprites.png)

*0x40C3 — the 64 sprites as INIT leaves them: the 22 of 0x56BF twice, their mirrors from 38, the monkey facing left at 32-37 and the face, the apple and the card at 60-63*
