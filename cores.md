# SF3000 Core Mappings

Each ROM folder has a default libretro core or standalone emulator. Game-specific ports are distributed separately
by the [TreeFrogUI Ports Collection](https://github.com/tzubertowski/TreeFrogUI_PortsCollection/releases/latest).
Emulator systems retain their normal `roms/<system>/` folders.

---

## Games

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `openbor` | [OpenBOR](docs/cores/openbor.md), multiple user-supplied game/mod PAKs | `openbor_libretro.so` | [TreeFrogUI_openbor](https://github.com/tzubertowski/TreeFrogUI_openbor), legacy engine core |

## Nintendo

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `nes`, `NES`, `nesq` | NES (QuickNES default) | `quicknes_libretro.so` | [libretro/QuickNES_Core](https://github.com/libretro/QuickNES_Core) |
| `FC` | NES / Famicom | `fceumm_libretro.so` | [tzubertowski/libretro-fceumm](https://github.com/tzubertowski/libretro-fceumm) |
| `fds` | Famicom Disk System (needs `disksys.rom`) | `fceumm_libretro.so` | [tzubertowski/libretro-fceumm](https://github.com/tzubertowski/libretro-fceumm) |
| `nest` | NES (accurate) | `nestopia_libretro.so` | [libretro/nestopia](https://github.com/libretro/nestopia) |
| `snes`, `SFC` | SNES | `snes9x2005_plus_libretro.so` | [tzubertowski/snes9x2005](https://github.com/tzubertowski/snes9x2005) |
| `snes02` | SNES (2002) | `snes9x2002_libretro.so` | [tzubertowski/snes9x2002](https://github.com/tzubertowski/snes9x2002) |
| `snesz` | SNES (newer, compatibility-oriented alternative; slower than Snes9x 2005 on R36SX) | `snes9x-Z_libretro.so` | [andrezaiats/snes9x-Z](https://github.com/andrezaiats/snes9x-Z) |
| `pokket` | PocketStation (requires user-supplied `cubegm/bios/pocketstation.bin`) | `pokket_libretro.so` | [mentalfoundry/Pokket](https://github.com/mentalfoundry/Pokket) |
| `gb`, `dblcherrygb` | Game Boy | `gambatte_libretro.so` | [tzubertowski/libretro-gambatte](https://github.com/tzubertowski/libretro-gambatte) |
| `gbgb` | Game Boy | `gearboy_libretro.so` | [drhelius/Gearboy](https://github.com/drhelius/Gearboy) |
| `gbb` | GB (link cable) | `tgbdual_libretro.so` | [libretro/tgbdual-libretro](https://github.com/libretro/tgbdual-libretro) |
| `gba`, `GBA` | GBA | `gpsp_libretro.so` | [libretro/gpsp](https://github.com/libretro/gpsp) (upstream) |
| `gbac` | GBA (multicore) | `gpsp_multicore_libretro.so` | [tzubertowski/gpsp_multicore](https://github.com/tzubertowski/gpsp_multicore) |
| `gbav` | GBA | `vba_next_libretro.so` | [libretro/vba-next](https://github.com/libretro/vba-next) |
| `mgba`, `gbaf` | GBA (accurate) | `mgba_libretro.so` | [libretro/mgba](https://github.com/libretro/mgba) |
| `pokem` | Pokémon Mini | `pokemini_libretro.so` | [libretro/PokeMini](https://github.com/libretro/PokeMini) |
| `vb` | Virtual Boy | `red-viper-mipsel_libretro.so` if installed, otherwise `mednafen_vb_libretro.so` | [Red Viper setup](docs/cores/virtual-boy.md) |
| `gw` | Game & Watch | `gw_libretro.so` | [libretro/gw-libretro](https://github.com/libretro/gw-libretro) |

---

## PlayStation 1

| Folder | Emulator | Launch target | Source |
|---|---|---|---|
| `ps1`, `PS`, `psx` | PlayStation (default) | **PCSX4ALL** (`cubegm/pcsx4all`). Falls back to `pcsx_rearmed_libretro.so` if the executable is missing. | [TreeFrogUI_pcsx4all](https://github.com/tzubertowski/TreeFrogUI_pcsx4all) |
| `ps1r` | PCSX ReARMed (lightrec JIT) | `pcsx_rearmed_libretro.so` | [libretro/pcsx_rearmed](https://github.com/libretro/pcsx_rearmed) + `patches/pcsx_rearmed-sf3000-lightrec.patch` |
| `qpsx` | QPSX (experimental MIPS recompiler) | `qpsx_libretro.so` | [angree/sf2000-qpsx-playstation-emulator](https://github.com/angree/sf2000-qpsx-playstation-emulator) + `patches/qpsx-sf3000.patch` |

## Sega

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `sega`, `MD`, `SMS` | Mega Drive / Master System | `picodrive_libretro.so` | [libretro/picodrive](https://github.com/libretro/picodrive) |
| `32x` | Sega 32X (may run slow) | `picodrive_libretro.so` | [libretro/picodrive](https://github.com/libretro/picodrive) |
| `gpgx` | Mega Drive (accurate) | `genesis_plus_gx_libretro.so` |
| `segacd` | Sega CD / Mega CD (needs BIOS) | `genesis_plus_gx_libretro.so` | [libretro/Genesis-Plus-GX](https://github.com/libretro/Genesis-Plus-GX) |
| `gg`, `GG` | Game Gear | `gearsystem_libretro.so` | [drhelius/Gearsystem](https://github.com/drhelius/Gearsystem) |

---

## Atari

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `a26` | Atari 2600 | `stella2014_libretro.so` | [libretro/stella2014-libretro](https://github.com/libretro/stella2014-libretro) |
| `a5200` | Atari 5200 | `a5200_libretro.so` | [libretro/a5200](https://github.com/libretro/a5200) |
| `a78` | Atari 7800 | `prosystem_libretro.so` | [libretro/prosystem-libretro](https://github.com/libretro/prosystem-libretro) |
| `a800` | Atari 800/XL/XE | `atari800_libretro.so` | [libretro/libretro-atari800](https://github.com/libretro/libretro-atari800) |
| `lnx` | Atari Lynx | `handy_libretro.so` | [libretro/libretro-handy](https://github.com/libretro/libretro-handy) |
| `atari-st` | Atari ST | `castaway_libretro.so` | [angree/sf2000-atarist-emulator](https://github.com/angree/sf2000-atarist-emulator) |

---

## NEC / PC Engine

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `pce` | PC Engine / TurboGrafx-16 | `mednafen_pce_fast_libretro.so` | [libretro/beetle-pce-fast-libretro](https://github.com/libretro/beetle-pce-fast-libretro) |
| `pcesgx` | PC Engine SuperGrafx | `mednafen_supergrafx_libretro.so` | [libretro/beetle-supergrafx-libretro](https://github.com/libretro/beetle-supergrafx-libretro) |
| `pcfx` | PC-FX | `mednafen_pcfx_libretro.so` | [libretro/beetle-pcfx-libretro](https://github.com/libretro/beetle-pcfx-libretro) |
| `pc8800` | NEC PC-88 | `quasi88_libretro.so` | [libretro/quasi88-libretro](https://github.com/libretro/quasi88-libretro) |

> **PCE core (`pce`) resets or crashes on returning from the in-game menu?**
> Only seen on **some devices** (e.g. SF3000 HD), not universal. Turn on
> **Disable Soft Reset** in the core's options (`pce_fast_disable_softreset`,
> SELECT+START → Core Options). The default soft-reset button combo (RUN+SELECT)
> can fire spuriously on menu return and reset/crash the core; disabling it fixes this.

---

## SNK

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `ngpc` | Neo Geo Pocket / Color | `race_libretro.so` | [libretro/RACE](https://github.com/libretro/RACE) |
| `geolith` | Neo Geo AES/MVS | `geolith_libretro.so` | [libretro/geolith-libretro](https://github.com/libretro/geolith-libretro) |

---

## Bandai

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `wswan` | WonderSwan / Color | `mednafen_wswan_libretro.so` | [libretro/beetle-wswan-libretro](https://github.com/libretro/beetle-wswan-libretro) |
| `wsv` | Watara Supervision | `potator_libretro.so` | [libretro/potator](https://github.com/libretro/potator) |

---

## Home Computers

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `spec` | ZX Spectrum | `fuse_libretro.so` | [libretro/fuse-libretro](https://github.com/libretro/fuse-libretro) |
| `zx81` | ZX81 | `81_libretro.so` | [libretro/81-libretro](https://github.com/libretro/81-libretro) |
| `amstrad` | Amstrad CPC | `cap32_libretro.so` | [libretro/libretro-cap32](https://github.com/libretro/libretro-cap32) |
| `amstradb` | Amstrad CPC (CPC+) | `cap32_libretro.so` | [libretro/libretro-cap32](https://github.com/libretro/libretro-cap32) |
| `col` | ColecoVision | `gearcoleco_libretro.so` | [drhelius/Gearcoleco](https://github.com/drhelius/Gearcoleco) |
| `thom` | Thomson MO/TO | `theodore_libretro.so` | [Zlika/theodore](https://github.com/Zlika/theodore) |
| `xmil` | Sharp X68000 | `x68k_libretro.so` | [libretro/xmil-libretro](https://github.com/libretro/xmil-libretro) |
| `amiga` | Amiga | `uae_libretro.so` | [angree/sf2000-uae-amiga-emulator](https://github.com/angree/sf2000-uae-amiga-emulator) |
| `msx` | MSX | ❌ `bluemsx_libretro.so` | [tzubertowski/libretro-blueMSX](https://github.com/tzubertowski/libretro-blueMSX) |
| `c64v`, `c64sc` | Commodore 64 (VICE) | `vice_x64_libretro.so` | [libretro/vice-libretro](https://github.com/libretro/vice-libretro) |
| `c64`, `c64f`, `c64fc` | Commodore 64 (Frodo, default) | `frodo_libretro.so` | [tzubertowski/libretro-frodo](https://github.com/tzubertowski/libretro-frodo) |
| `vic20` | Commodore VIC-20 | ❌ `vice_xvic_libretro.so` | [libretro/vice-libretro](https://github.com/libretro/vice-libretro) |

> The VICE core includes the standard C64 and drive ROM data, so `.d64`, `.prg`,
> `.crt`, and `.t64` games need no separate BIOS setup. Optional JiffyDOS files
> belong in **`cubegm/bios/vice/`**. Both `c64v` and `c64sc` run the
> standard VICE x64 core; the separate cycle-exact x64sc build is not compiled.
> The **`c64`**, **`c64f`**, and **`c64fc`** folders use Frodo.

---

## PC / DOS Games

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `Quake` | Quake | `tyrquake_libretro.so` | [libretro/tyrquake](https://github.com/libretro/tyrquake) |
| `quake2` | Quake II (software renderer, heavy; data in `baseq2/`) | `vitaquake2_libretro.so` | [tzubertowski/treefrogui_vitaquake2](https://github.com/tzubertowski/treefrogui_vitaquake2) |
| `scummvm` | ScummVM adventures - 📖 [setup guide](docs/cores/scummvm.md) | `scummvm_libretro.so` | [TreeFrogUI_FroggyScummvm](https://github.com/tzubertowski/TreeFrogUI_FroggyScummvm) |
| `wolf3d` | Wolfenstein 3D | `ecwolf_libretro.so` | [libretro/ecwolf](https://github.com/libretro/ecwolf) |
| `prboom` | Doom / Doom II / Final Doom / Heretic / Hexen | `prboom_libretro.so` | [libretro/libretro-prboom](https://github.com/libretro/libretro-prboom) |
| `outrun` | Out Run (arcade) | `cannonball_libretro.so` | [libretro/cannonball](https://github.com/libretro/cannonball) |
| `m2k` | MAME 2000 (MAME 0.37b5 romset) | `mame2000_libretro.so` | [libretro/mame2000-libretro](https://github.com/libretro/mame2000-libretro) |
| `cps1` | Capcom CPS-1 (FB Alpha 2012) | `fbalpha2012_cps1_libretro.so` | [libretro/fbalpha2012_cps1](https://github.com/libretro/fbalpha2012_cps1) |
| `cps2` | Capcom CPS-2 (FB Alpha 2012) | `fbalpha2012_cps2_libretro.so` | [libretro/fbalpha2012_cps2](https://github.com/libretro/fbalpha2012_cps2) |
| `cps3` | Capcom CPS-3 (FB Alpha 2012, experimental: expect low fps) | `fbalpha2012_cps3_libretro.so` | [libretro/fbalpha2012_cps3](https://github.com/libretro/fbalpha2012_cps3) |
| `neogeo` | Neo Geo (FB Alpha 2012) | `fbalpha2012_neogeo_libretro.so` | [libretro/fbalpha2012_neogeo](https://github.com/libretro/fbalpha2012_neogeo) |
| `pico286` | DOS / PC (8086-286) - **standalone** binary, boots via FreeDOS | `pico286` (+ `cubegm/bios/x86BOOT.img`) | [xrip/pico-286](https://github.com/xrip/pico-286) + `patches/pico286-sf3000.patch` |

---

## Open-Source / Homebrew Games

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `cavestory` | Cave Story | `nxengine_libretro.so` | [libretro/nxengine-libretro](https://github.com/libretro/nxengine-libretro) |
| `flashback` | Flashback | `reminiscence_libretro.so` | [libretro/REminiscence](https://github.com/libretro/REminiscence) |
| `xrick` | Rick Dangerous | `xrick_libretro.so` | [libretro/xrick-libretro](https://github.com/libretro/xrick-libretro) |
| `jnb` | Jump 'n Bump | `jumpnbump_libretro.so` | [libretro/jumpnbump-libretro](https://github.com/libretro/jumpnbump-libretro) |
| `gong` | Pong clone | `gong_libretro.so` | [libretro/gong](https://github.com/libretro/gong) |
| `pico8` | PICO-8 (Picante8) | `picante8_libretro.so` | [MustardOS/picante8](https://github.com/MustardOS/picante8) |
| `fake08` | PICO-8 (Fake-08) | `fake08_libretro.so` | [tzubertowski/fake-08](https://github.com/tzubertowski/fake-08) (branch `sf3000`) |
| `retro8` | PICO-8 compat | `retro8_libretro.so` | [libretro/retro8](https://github.com/libretro/retro8) |
| `lowres-nx` | LowRes NX | `lowresnx_libretro.so` | [timoinutilis/lowres-nx](https://github.com/timoinutilis/lowres-nx) |
| `tic80` | TIC-80 fantasy console (.tic carts) | `tic80_libretro.so` | [nesbox/TIC-80](https://github.com/nesbox/TIC-80) |
| `arduboy` | Arduboy (default) | `ardens_libretro.so` | [tiberiusbrown/Ardens](https://github.com/tiberiusbrown/Ardens) + `patches/ardens-sf3000.patch` - fast custom AVR core, C++14 libretro target, built directly (no cmake) |
| `arduous` | Arduboy (alt, cycle-accurate) | `arduous_libretro.so` | [libretro/arduous](https://github.com/libretro/arduous) - simavr submodule, built directly (no cmake); much slower than Ardens |
| `chip8` | CHIP-8 | ❌ `jaxe_libretro.so` | [libretro/jaxe](https://github.com/libretro/jaxe) |
| `vapor` | VaporSpec | ❌ `vaporspec_libretro.so` | [libretro/vaporspec](https://github.com/libretro/vaporspec) |

---

## Misc / Other

| Folder | System | Core .so | Source |
|--------|--------|----------|--------|
| `int` | Mattel Intellivision | `freeintv_libretro.so` | [libretro/FreeIntv](https://github.com/libretro/FreeIntv) |
| `fcf` | Fairchild Channel F | `freechaf_libretro.so` | [libretro/FreeChaF](https://github.com/libretro/FreeChaF) |
| `o2em` | Odyssey² / Videopac | `o2em_libretro.so` | [libretro/libretro-o2em](https://github.com/libretro/libretro-o2em) |
| `vec` | Vectrex | `vecx_libretro.so` | [libretro/libretro-vecx](https://github.com/libretro/libretro-vecx) - software framebuffer build |
| `cdg` | CD+G Karaoke | `pocketcdg_libretro.so` | [libretro/libretro-pocketcdg](https://github.com/libretro/libretro-pocketcdg) |
| `gme` | Game Music Emu | `gme_libretro.so` | [libretro/libretro-gme](https://github.com/libretro/libretro-gme) |
| `Ebook` | Ebook / document reader (EPUB/MOBI/PDF/CBZ/FB2) - **standalone** binary, MuPDF - 📖 [guide](docs/cores/ebook.md) | `cubegm/ebook` | [tzubertowski/TreeFrogUI_ebook_reader](https://github.com/tzubertowski/TreeFrogUI_ebook_reader) |
| `j2me` | J2ME / MIDP 2.0 (`.jar` / `.jad`) | `j2me_libretro.so` | [Synaps33/FroggyKVM](https://github.com/Synaps33/FroggyKVM) - TreeFrogUI `sf3000` target |
| `nds` | Nintendo DS - **standalone**, experimental | `cubegm/dsperate/run_sf3000.sh` | [beebono/DSperate](https://github.com/beebono/DSperate) |

---

## Not mapped (built, no folder yet)

| Core .so | System | Source |
|----------|--------|--------|
| `snes9x2005_libretro.so` | SNES (alt build) | same as snes9x2005_plus |
| `snes9x2010_libretro.so` | SNES (accurate, heavier) - selectable in the per-game core picker | [libretro/snes9x2010](https://github.com/libretro/snes9x2010) |
| `mednafen_lynx_libretro.so` | Atari Lynx (alt, unused) | built but `lnx` folder uses `handy_libretro.so` instead |

---

## Notes

- Folders are case-sensitive on picoarch - match exactly
- Multiple folders can map to same core (e.g. `nes` and `FC` both → fceumm)
- ❌ cores not in `build/` - either missing dependency or not cloned
- FroggyKVM's `sf3000` target produces a Linux/MIPS `.so`; the upstream
  `sf2000` target still produces its separate static multicore archive.
