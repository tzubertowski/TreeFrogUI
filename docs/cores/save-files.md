# Save files and save states

← [back to README](../../README.md)

## PicoArch save states

For Libretro games launched through PicoArch, save states are stored on the SD
card in:

```text
/mnt/sdcard/picoarch/<ROM-folder>/<ROM-name>.st<slot>
```

The folder is the ROM's **immediate parent folder**, and the filename is the
ROM name without its extension. For example, `roms/gb/Pokemon.gbc` uses:

```text
/mnt/sdcard/picoarch/gb/Pokemon.st0
/mnt/sdcard/picoarch/gb/Pokemon.st1
...
```

If the parent folder includes a tag in parentheses, PicoArch uses that tag. For example, `roms/Game Boy Advance (gba)/Game.gba` uses `picoarch/gba/Game.st9`. Games with the same tag and filename stem share saves, even if you change cores.

Manual save states use `.st0` through `.st7`. Turn on **Auto-save/autoload** in Gameplay settings to save to `.st9` when you open the pause menu or exit normally. PicoArch tries to restore that slot whenever you launch the game. **Quick Resume** separately controls whether the device opens the last game at boot.

In-game battery saves use `.sav` and work independently of Auto-save/autoload. PicoArch loads battery data before restoring a state. Back up both types of files. A `.bmp` file is only a preview.

Exit the game and wait for the launcher before switching off. Cutting power during gameplay can lose progress since the last save.

### If a game starts from the beginning

Check Auto-save/autoload, the ROM name and folder, your choice of core and the free space on the card. PicoArch needs room for a new copy while it replaces the previous save.

If PicoArch reports a protected file, it could not read the complete save or the core rejected the state. It leaves that file alone. Back up the entire game save folder before trying the original core. To start a new autosave, move the incompatible `.st9` somewhere safe while the game is closed. Keep your `.sav` in place.

J2ME is an exception: its battery saves are in
`/mnt/sdcard/saves/j2me/`. Its PicoArch save states still use the normal
`picoarch/j2me/` folder.

## Ebook reading progress

The standalone **Ebook** app stores progress beside each book, in a hidden
`.positions` directory. For `roms/Ebook/Novel.pdf`, for example, progress is
in `roms/Ebook/.positions/Novel.pdf.pos`. Back up that directory with the
books.

The alternative [FroggyReader EPUB app](froggyreader.md) stores its library
settings and reading position in
`/mnt/sdcard/picoarch/epub/epub_reader/reader.cfg`. It does not support
PicoArch save states.
