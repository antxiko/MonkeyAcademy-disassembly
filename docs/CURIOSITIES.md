# Curiosities

## Findings

What turned up when taking it apart and cannot be seen by playing. Each item
with its address; what was measured in the emulator, with the measurement.

### The `?` never goes beyond what the first digit is worth

`ELIGE_INCOGNITA` (0x7253) picks the digit to cover by subtracting a random
0-15 from the **value** of the equation's first digit, and takes that as the
position. With a 9 in front the `?` can land on any of the first ten
positions; with a 1 in front, only in the first operand. Measured with 400
level-1 equations in the emulator: 0 exceptions, 238 of 400 with the `?` in
the first two positions and only 67 in the result. The digit that gets hidden
depends on the digit you can see.

### It does not carry Konami's hidden mark

Many of the house's cartridges hide their catalogue number and the title in katakana at the end of the ROM; **Manuel Pazos** ([@ManuelPazosMSX](https://twitter.com/ManuelPazosMSX)) found it. This one does not: the last byte with any content is at 0x7EE0, and behind it there are only 287 bytes of 0xFF padding. Nor is it somewhere else: all 16,384 positions were swept with a search that does find it in the cartridges of the series that carry it.

### Operands never end in 0 or 1

`OPERANDO` (0x6F45) rolls again until the units come out between 2 and 9. In
400 equations there is not one operand ending in 0 or 1: 3?+7, 82+6, 89+9?…
The result can.

### Division is generated backwards

For level 3 (`DIVISION`, 0x6EDE) no two numbers are divided: D and E are
chosen between 1 and 9, D × E is written, then the division sign, then D, and
the result is E. Division is always exact because it is built from the
quotient. And level 5 does a × ( b + c ) with the multiplication of 0x6EC1:
adding the number to itself b − 1 times, in BCD.

### A random choice of scripts, cancelled with a `xor a`

`GENERA_ECUACION` (0x6FBC) does `call AZAR / and 7 / xor a / call HL_MAS_A`:
it computes a random offset from 0 to 7 and throws it away before using it,
so every level always uses the first script of its table. The table at 0x7117
carries a second pointer per level for those offsets, and it points at the 0
that closes the script itself.

### The five levels are five scripts of three to five bytes

`0A 0E` (+ =), `0B 0E` (− =), `0D 0E` (÷ =), `0C 0E` (× =) and `0C 10 0A 11
0E` (× ( + ) =) at 0x712B: that is all that tells one level from another.
The rest —which operands, how many digits, whether there is a sign— the
generator decides on seeing the symbol. A `jp z,7117h` for symbol 0x0F,
which appears in no script, would jump into the table if it ever came up.

### The 22 sprites are in VRAM twice

INIT copies 0xC0 bytes from 0x56BF to 0x1800 and then 0x2C0 to 0x18C0
without reloading HL: `COPIA_A_VRAM` (0x4894) saves and restores it. The
first six sprites end up at 0-5 and the 22 again at 6-27, and the game uses
the second set: the monkey is pattern 0x18, the crab 0x30. Patterns 0-5 are
overwritten later by whichever sprite set is due (0x6044).

### The professor is the player's monkey, in red

Sprites 8 and 9 (0x7ED9) have the monkey's patterns 0x00 and 0x0C with
colours 6 and 15, and he walks with the same phases (0x7585, 0x758D). The
monkey that brings the answer by balloon on the third miss is the player
too: the climbing patterns mirrored (0xC8/0xCC), arms up holding the balloon,
in cyan and light red (0x6D76).

### The card's edge places itself

`PINTA_TARJETAS` (0x4F42) computes `8c + Y` in A —where the edge should go
according to how far the card has come down— and never uses it: it calls
`PINTA_BLOQUE` with the D it had. But since `PINTA_BLOQUE` (0x6906) returns D
advanced by as many rows as it painted, the edge lands right under the card
anyway. The calculation is redundant and the result is correct.

### Only the third crab jumps, so only it throws fruit

`ACTOR_ANDA_X` (0x616F) only lets type 3 set bit 4 —which for a crab is the
fire button— when the random byte at 0xE140 comes out zero. Since jumping is the only way to grab a
hanging fruit, a fruit carried by a crab always follows the sprite at 0xE0C8
(0x7371): actor 4's, which is type 3's. The code takes it for granted instead
of checking who carries it. And since the third crab does not enter play
until stage 10 (see below), before that no crab throws anything: in 900
measured seconds of stages 1 and 2 none jumped, although 0xE140 did come out
zero (9 times in 592 rolls). Forcing stage 10 from the emulator
(`tools/omsx_fase_forzada.tcl`) showed the whole thing: the third crab jumped
five times in eight seconds, grabbed a hanging fruit and threw it at the
monkey, who lost a life (the fruit's state, 0x42: thrown by a crab and
flying).

### Sound 0xA1 is silence

The three entries for 0xA1 in the table at 0x7A7B point at the same byte, a
0xFF at 0x7B1B: three mute tracks that shut the three channels. That is what
plays when the title starts and while the monkey is with the professor. And
0xA0 (losing a life) gets in over anything but is recorded as 0x20 (0x7929),
so afterwards whatever comes overrides it.

### The effects belong to the monkey

`SONIDO_DEL_ACTOR` (0x78F7): an effect requested from an actor only plays if
the actor is the monkey, with one exception, number 9, the crab dying. Crab
footsteps, jumps and falls make no sound.

### Up to stage 7 there is only one crab

`MONO_Y_CANGREJOS` (0x4850) computes stage/8 + 2 (capped at 4) and the loop
at 0x4860 calls `ACTOR_PASO` with that number in B, counting down to 1; and
`ACTOR_PASO` moves **actor number B** (IX = 0xE0B0 + 8·(B−1), 0x5F68). So it
is not how many times each crab moves but how many are in play: one up to
stage 7, two from stage 8 to 15 and all three from stage 16. One frame in four
(0xE272) only the monkey moves. It was first read the other way round
("stage/8 + 1 times per frame"); a measured game exposed it: in 1003 frames
of stage 1 the monkey took 1003 steps, the first crab 752 and the other two
zero. They wait hidden ((8 − stage mod 8) mod 8) × 16 + 17 frames: the `and 070h`
at 0x6592 keeps three bits, so the wait drops from 129 to 17 over eight
stages and starts over instead of decreasing steadily. From stage 32,
one (0x6585).

### READY can be hurried

READY (0x43EE) counts 15 seconds in BCD (0xE242) and starts only on reaching
zero, or earlier with any new button. And LEVEL SELECT (0x762F) waits 0x0F00
frames —64 seconds— and goes on with whatever level was set.

### The random generator reads the BIOS

`AZAR` (0x6F0D) takes a word from the system ROM at 0x0000-0x3FFF, using the
seed as the address, and mixes it with the seed and the R register. The BIOS
serves as a noise table. And the `daa` in the mix leaves the nibbles between
0 and 9: randomness comes out already in BCD.

### There are no credits

There are no initials or names in the binary: only the big KONAMI of tiles
0x16-0x2F, which rises at boot, and the small "©Konami 1984" (0x3A-0x3F),
written under the title and at the foot of the panel.

### Leftovers

A list-driven platform painter (0x664F → 0x6624 → 0x65F8) that does the same
as 0x6685 and nobody calls; eight position lists aligned with the eight
stages (0x67C2) that nothing points at, between the platforms and the fruit;
and 287 bytes of 0xFF at the end.

## Open questions

What the binary does not settle on its own. The whole cartridge is explained
byte by byte; this is what remains to be measured or decided.

### What the eight lists at 0x67C2 are

Between the platforms and the fruit there are eight lists of X positions
ending in 0xFF, one per stage, and no instruction in the trace points at
them. By their place and shape they look like an earlier layout of flowers
or fruit that went unused. No instruction that reads them has been found in
the trace.

### The cancelled random choice of scripts

`GENERA_ECUACION` computes a random offset from 0 to 7 to choose among
several scripts per level and discards it with a `xor a`. The offset tables
that remain are one byte long, so today there is one script per level.
Whether there were ever more, or whether the `xor a` is what left level 5
with its single five-symbol script, the binary does not say.

### How long a full game lasts

The stage (E051) is binary; `PINTA_FASE` (0x4A24) converts it to decimal for
display and resets it to 0 on reaching 100. The tables of platforms, cards
and fruit are indexed by (stage − 1) & 7, so the eight stages repeat. What
grows is how many crabs are in play (one up to stage 7, two from stage 8 to
15, all three from stage 16; 0x4850) and how little they wait hidden (from
stage 32, one frame). It remains to actually
play that far to see whether the game becomes unplayable before that or
whether the wrap to stage 0 has any effect the code does not show. One
measurement so far: a novice player's game, at levels 4 and 5, lasted 5 min
37 s from LEVEL SELECT to GAME OVER, with one stage cleared and 8,360 points
(replay in `work/omsx/partida`).

### The demo's fixed script against random crabs

`ESTADO_6_DEMO_MONTA` (0x42FF) puts digits 2 to 7 in cards 4 to 9, leaves 0
to 3 with digit 0, and the hidden digit is 2. The input script at 0x4B78
takes the demo to the right card, but what happens if the fruit or the crabs
—which are random— push it off course has not been checked: the script is
fixed and the crabs are not.
