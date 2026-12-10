# NES / Famicom

← [back to README](../../README.md)

NES games run on one of these cores, chosen by the folder the ROM is in:

| Folder | Core |
|---|---|
| `FC`, `fds` | FCEUmm (`fceumm_libretro.so`) |
| `nes`, `NES`, `nesq` | QuickNES (`quicknes_libretro.so`), the fast default |
| `nest` | Nestopia (`nestopia_libretro.so`), the accurate one |

## Custom color palette (FCEUmm)

FCEUmm can load your own palette from a `.pal` file. It works for games that run on FCEUmm: the `FC` and `fds` folders, and any game you switch to FCEUmm yourself (in the file list, press SELECT on the game or folder to open the core picker and choose FCEUmm). QuickNES, the default for the `nes` folder, only offers built-in palette presets: its **Color Palette** option has no **Custom** value and does not read `nes.pal`.

1. Rename your palette file to **`nes.pal`** and copy it to **`cubegm/bios/`** on the SD card. FCEUmm looks for exactly that name in the system folder, and TreeFrogUI's system folder is `cubegm/bios/`.
2. Start a game on FCEUmm, open the menu (`SELECT + START`), then **Options**, then **Emulator options**.
3. Set **Color Palette** to **Custom**.

The file must hold at least 64 colors of three bytes each (red, green, blue), which is 192 bytes. FCEUmm reads the first 192 bytes and ignores the rest, so a longer file with extra emphasis palettes also works, using only its first 64 colors. If `nes.pal` is missing, **Custom** shows the normal default palette.

The palette file is read when a game is loaded, so after you add or replace `nes.pal`, start the game again.

There is one palette file for the whole core. To switch between several palettes, either keep them under other names and rename the one you want to `nes.pal` (then restart the game), or pick one of the built-in presets in the same **Color Palette** option.
