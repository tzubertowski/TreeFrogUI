# PlayStation 1

← [back to README](../../README.md)

Put PlayStation disc images in `roms/ps1/` to use the bundled standalone **PCSX4ALL**. The folder determines which emulator launches by default.

| ROM folder on the SD card | Default emulator |
|---|---|
| `roms/ps1/`, `roms/PS/`, `roms/psx/` | **PCSX4ALL** (`cubegm/pcsx4all`). If the executable is missing, TreeFrogUI uses PCSX ReARMed. |
| `roms/ps1r/` | **PCSX ReARMed** (`pcsx_rearmed_libretro.so`, lightrec JIT) |
| `roms/qpsx/` | **QPSX** (`qpsx_libretro.so`, experimental) |

**Where is PCSX4ALL in the core picker?** It runs through **Default (auto)** in the first three folders. A saved game assignment takes priority over an assignment on its containing folder. To restore PCSX4ALL, highlight each item you assigned, press **SELECT**, and choose **Default (auto)**.

## BIOS

Use a real PlayStation BIOS in `cubegm/bios/` for PCSX4ALL and PCSX ReARMed. For example, both recognize a valid `scph5501.bin`. The built-in HLE BIOS can cause graphical glitches or memory-card save problems in some games, including Harvest Moon.

PCSX4ALL filename matching is case-insensitive. `scph1001.bin`,
`SCPH5501.BIN`, `scph7001.bin` and other regional PS1 BIOS dumps work. Its
auto-detection accepts any regular file that is exactly 512 KiB, regardless of
extension, and prefers a filename beginning with `scph` when a folder contains
multiple candidates.

Old cards are also supported. PCSX4ALL checks these legacy locations after
`cubegm/bios/`:

- `cubegm/cores/.pcsx4all/`
- `cubegm/cores/.pcsx4all/bios/`
- `cubegm/.pcsx4all/`
- `cubegm/.pcsx4all/bios/`

> [!NOTE]
> **PCSX4ALL now uses the BIOS automatically.** If a valid BIOS is present it
> switches HLE off on its own at launch - no menu steps. The old "turn HLE off
> in Core Settings" dance is gone; it was only needed because the file wasn't
> being found. If you ever want to force HLE, delete the BIOS from `cubegm/bios/`.

**Speed toggles:** for heavy 3D games (e.g. Tekken 3) that don't run full speed, open the PCSX4ALL menu with **`SELECT + L`** and turn on **Pixel Skip** and/or **Interlace** - they trade a little image quality for a real speed boost.

### Hi-Res Fix (for games that freeze or go black)

A few games switch into a **hi-resolution video mode** (480 lines) that the
display driver can't present directly - the screen freezes or goes black while
the game keeps running underneath. Known cases: **Colin McRae Rally 2.0**,
**Worms Armageddon**.

If a game does that, open the PCSX4ALL menu (**`SELECT + L`**) and turn **Hi-Res
Fix** to **On**. It scales those hi-res frames down to something the driver can
show, at a small per-frame CPU cost.

It's **Off by default** because most games never use hi-res mode and the fix
isn't free - leaving it off keeps every normal game running at full speed. Only
flip it on for the specific games that need it (the setting is saved per the
PCSX4ALL config, so it persists once set).

PCSX4ALL is a standalone emulator with its own menu and hotkeys, separate from the shared in-game shortcuts.
