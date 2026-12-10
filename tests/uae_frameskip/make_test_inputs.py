#!/usr/bin/env python3
"""Writes the two inputs the frameskip test needs: kick13.rom and boot.adf.

Both are made of bytes written for this test; there is no Commodore, Cloanto or game code.

kick13.rom (256 KB, loaded by the core as "Kickstart 1.3"): initial SSP 0x00080000,
initial PC 0x00F80008, then hand-assembled 68000 code that starts Paula audio channel 0
on an 8-byte square wave in chip RAM and loops forever changing COLOR00 ($DFF180) every
iteration. The colour changes make every drawn frame differ from the previous one, so a
test can tell a drawn frame from a repeated one.

boot.adf: 880 KB blank disk with a DOS header (never read by the test ROM, but the core
wants a disk path).

usage: make_test_inputs.py OUTPUT_DIR
"""
import os
import struct
import sys

# (hex words, assembly)
PROGRAM = [
    ("41F9 00DF F000", "lea     $dff000,a0"),
    ("23FC 007F 7F00 0000 1000", "move.l  #$007F7F00,$1000      wave bytes 00 7F 7F 00"),
    ("23FC 0081 8100 0000 1004", "move.l  #$00818100,$1004      wave bytes 00 81 81 00"),
    ("217C 0000 1000 00A0", "move.l  #$1000,$a0(a0)        AUD0LC"),
    ("317C 0004 00A4", "move.w  #4,$a4(a0)            AUD0LEN (words)"),
    ("317C 00C8 00A6", "move.w  #200,$a6(a0)          AUD0PER"),
    ("317C 0040 00A8", "move.w  #64,$a8(a0)           AUD0VOL"),
    ("317C 8201 0096", "move.w  #$8201,$96(a0)        DMACON set: DMAEN + AUD0EN"),
    ("5240", "loop: addq.w #1,d0"),
    ("3140 0180", "      move.w d0,$180(a0)       COLOR00"),
    ("60F8", "      bra.s  loop"),
]
CODE = bytes.fromhex("".join(words.replace(" ", "") for words, _ in PROGRAM))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    rom = bytearray(262144)
    rom[0:4] = struct.pack(">I", 0x00080000)
    rom[4:8] = struct.pack(">I", 0x00F80008)
    rom[8:8 + len(CODE)] = CODE
    with open(os.path.join(out, "kick13.rom"), "wb") as f:
        f.write(rom)
    adf = bytearray(901120)
    adf[0:4] = b"DOS\x00"
    with open(os.path.join(out, "boot.adf"), "wb") as f:
        f.write(adf)


if __name__ == "__main__":
    main()
