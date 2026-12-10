# Standalone apps in TreeFrogUI

Most "systems" in TreeFrogUI are **libretro cores** (`.so`) run inside picoarch.
A few entries are **standalone binaries** run directly instead - pcsx4all (PS1)
and pico286 (DOS/PC). This doc explains how that path works and how to add a new
standalone app.

## Why standalone

A standalone app is a normal Linux executable in `cubegm/` that owns the
framebuffer, input and audio itself. Use it when an app isn't a libretro core,
or when a purpose-built binary beats the libretro build (pcsx4all vs
pcsx_rearmed on PS1).

Current standalone apps:

| Folder(s)        | Binary             | What it is                         |
|------------------|--------------------|------------------------------------|
| `ps1` `psx` `PS` | `cubegm/pcsx4all`  | PlayStation (preferred over pcsx_rearmed `.so`) |
| `pico286`        | `cubegm/pico286`   | DOS / PC (8086-286), boots FreeDOS |
| `lgpt`           | `cubegm/lgpt`      | LittleGPTracker (music tracker)    |
| `rockbox`        | `cubegm/rockbox.sh`| Rockbox music player               |
| `Ebook`          | `cubegm/ebook`     | Ebook/document reader (MuPDF - EPUB/MOBI/PDF) - [guide](../cores/ebook.md) |
| `FroggyReader`   | `cubegm/cores/froggyreader_libretro.so` | EPUB-only Libretro alternative in Apps - [guide](../cores/froggyreader.md) |
| `FroggyThemes`   | `cubegm/froggythemes.sh` | TreeFrogUI theme and icon-pack manager |
| `FroggyHWProbe`  | `cubegm/froggyhwprobe.sh` | Read-only hardware diagnostics and report viewer |
| `FroggyBenchmark`| `cubegm/froggybenchmark.sh` | Opt-in CPU and bounded RAM performance measurements |
| `videos`         | `cubegm/video_player` | Hardware-decoded MP4/MKV/AVI/MOV video player |
| `music`          | `cubegm/video_player` | Simple hardware-backed music player          |
| `images`         | `cubegm/image_viewer` | Native hardware-decoded JPG/PNG/BMP/GIF/WebP/TIFF image viewer |
| `psp`            | `cubegm/ppsspp`       | Optional standalone PPSSPP SF3000 port (falls back to libretro) |
| `nds`            | `cubegm/dsperate/run_sf3000.sh` | Nintendo DS via DSperate (experimental) |
| `roms/ports` | `Diablo 1.sh` | DevilutionX launcher; sets runtime paths before launching `cubegm/devilutionx` - [setup guide](https://github.com/tzubertowski/TreeFrogUI_PortsCollection/blob/main/docs/setup/diablo.md) |

## The launch contract

Everything hinges on one file: `/mnt/sdcard/cubegm/frogui_launch.txt`, written
by FrogUI when the user picks a game, then read by picoarch after FrogUI shuts
down. Do not move this back to `/tmp`: FrogUI and the outer launcher do not
necessarily share the same temporary filesystem on R36HD firmware.

**libretro core launch** - 2 lines:

```
<core_path>
<rom_path>
```

**standalone launch** - 3 lines, first line is the literal word `standalone`:

```
standalone
<binary_path>
<rom_path>
```

## Who does what

```
icube  (loop)                FrogUI core               picoarch
  │                             │                          │
  └─ picoarch frogui ───────────┤                          │
                                │ user picks game          │
                                │ write frogui_launch.txt  │
                                │ RETRO_ENVIRONMENT_SHUTDOWN
                                ▼                          │
                          (frogui exits) ─────────────────►│ reads launch file
                                                           │ line1 == "standalone"?
                                                           │   yes → execl(bin, bin, rom)
                                                           │   no  → execl(picoarch, core, rom)
                                                           ▼
                                                     standalone binary runs
                                                     (exits → back to icube loop → frogui)
```

- **icube** (`sdcard/cubegm/icube`) only ever loops `picoarch frogui`. It does
  **not** parse the launch file and needs **no** change for standalone apps.
- **FrogUI** (`frogui_libretro.c`) decides core-vs-standalone and writes the file.
- **picoarch** (`main.c`, ~line 1023-1069) reads the file on quit and `execl`s
  the next process. Standalone path:
  `execl(bin_path, bin_path, rom_path, NULL)` - replaces picoarch with the
  binary. When the binary exits, control returns to the icube loop, which
  relaunches FrogUI.

picoarch's standalone dispatch is **generic** - it execs whatever binary the
launch file names. So adding a new standalone app is purely a FrogUI + binary
job; picoarch and icube are untouched.

## How to add a new standalone app

All edits are in `FrogUI/frogui_libretro.c` (branch `treefrogui`), plus dropping the
built binary in staging.

1. **Define the binary path** (near the other `*_BIN` defines):

   ```c
   #define LGPT_BIN  SDCARD_BASE "/cubegm/lgpt"
   ```

2. **Map the ROM folder.** Either add a `console_mappings[]` row pointing at the
   binary (like `{"pico286", PICO286_BIN}`), or add a folder predicate when the
   binary should override a libretro fallback (like `is_ps1_folder`):

   ```c
   static bool is_lgpt_folder(const char *folder) {
       return folder && strcasecmp(folder, "lgpt") == 0;
   }
   ```

3. **Mark it standalone** so favorites/recent relaunch it correctly:

   ```c
   static bool is_standalone_bin(const char *name) {
       return name && (strcmp(name, PCSX4ALL_BIN) == 0 ||
                       strcmp(name, PICO286_BIN)  == 0 ||
                       strcmp(name, LGPT_BIN)     == 0);
   }
   ```

4. **Route the launch.** There are **three** dispatch sites - update all three or
   the app only launches from some entry points:
   - main A-button handler (browser)
   - favorites / recent-games handler
   - `search_launch`

   Each looks like:

   ```c
   if (is_ps1_folder(folder) && access(PCSX4ALL_BIN, F_OK) == 0)
       request_standalone_launch(PCSX4ALL_BIN, path);
   else if (is_pico286_folder(folder) && access(PICO286_BIN, F_OK) == 0)
       request_standalone_launch(PICO286_BIN, path);
   else if (is_lgpt_folder(folder) && access(LGPT_BIN, F_OK) == 0)   /* new */
       request_standalone_launch(LGPT_BIN, path);
   else
       request_game_launch(core, path);
   ```

5. **Drop the binary** in `sdcard/cubegm/<name>` (and any config/BIOS dirs it
   needs; PCSX4ALL uses `cubegm/cores/.pcsx4all/`, while
   `cubegm/.pcsx4all/` remains supported for old cards). Rebuild `release/`; a full
   `deploy.sh <device>` copies standalone binaries included by
   `build_release.sh`. For quick iteration, use a named payload when available,
   such as `deploy.sh r36sx pcsx4all`.

For the experimental SF3000 PPSSPP port, clone
`https://github.com/DevBobby-REP/PPSSPP-DATAFROGSF3000` with `clone_cores.sh`.
Its device-ready executable is optional: place it at `cubegm/ppsspp`; PSP
folders automatically use it when present and otherwise keep using the bundled
`ppsspp_libretro.so` fallback. The upstream project reports very low early
performance, so this is intentionally not enabled by default in releases.

6. Rebuild FrogUI (`frogui/make -f Makefile.sf3000 frogui_libretro.so`), deploy.

## What a standalone binary must do itself

picoarch hands the binary one argv: the ROM/project path. The binary owns:

- **Display** - use the hardware display driver, the firmware media plane (as
  the video/image viewers do), or the sysroot's SDL 1.2 (`libSDL-1.2`). Do not
  assume `/dev/fb0` reports the panel's logical geometry on these devices.
- **Input** - the gamepad. picoarch/FrogUI read cubevol's `/tmp/joy_key` shared
  memory; an SDL app can instead use SDL's joystick/keyboard. `hcprojector`
  (stock evdev owner) is not running. See `stock_r36sx.md`.
- **Audio** - ALSA (`libasound`) directly, or SDL_audio.
- **Return cleanly** - exit when the user quits so the icube loop returns to
  FrogUI.

## SF3000 porting checklist: input, audio and display

Use the working `pcsx4all`, PicoArch and DevilutionX ports as references. Do
not assume desktop SDL behaviour maps directly onto the firmware hardware.

### Input

- Keep SF2000 and SF3000 input implementations/configuration separate. Their
  button sources and bit mappings are not interchangeable.
- On SF3000-class devices, read the same shared key state used by the working
  ports (`/tmp/joy_key`) and map every physical button explicitly. Do not rely
  on an SDL joystick appearing.
- Edge-detect presses and releases; do not emit a held key as a new press on
  every poll.
- Implement the standard standalone exit chord, Start + Select, as an
  `SDL_QUIT`/clean application exit. Test D-pad, face buttons, shoulders,
  Start, Select and the exit chord on hardware before calling input complete.
- Never replace the known-working event loop wholesale just to add controls.
  Add the smallest input adapter at the platform boundary.

### Audio

- Load the device-selected driver path from `/tmp/tfdevice.env` (`TF_DRIVER`),
  not a hard-coded generic `driver.so`.
- Follow the proven driver lifecycle: `dlopen(..., RTLD_LAZY)`, resolve
  `sound_driver_init`, `sound_driver_playframe` and `sound_driver_deinit`, then
  initialize at 48 kHz stereo. Keep initialization, playback and deinit on the
  same audio thread because firmware driver state can be thread-local.
- If the engine produces 44.1 kHz audio, use a stateful resampler with phase
  carried between buffers. The PCSX4ALL SF3000 output module is the reference.
- Do **not** call `video_drivers_init()` to make audio work. It owns display
  state; doing so from an already-running SDL app produced four duplicated
  mini-screens and did nothing for audio.
- PicoArch releases its DAC and opens the speaker line before executing a
  standalone. SDL video/audio startup may mute that physical amp again. On the
  validated R36SX/R36HD board, reopen it only after SDL initialization by
  reading `/proc/device-tree/panel/speaker-output`, validating pin `0..31`,
  configuring GPIO_L as output and driving it LOW. Fail closed on every other
  board or missing/invalid device-tree data.
- An SDL audio replacement must preserve SDL locking semantics. SDL's audio
  lock is recursive: SDL_audiolib may finish a sample inside its callback,
  destroy the stream, and call `SDL_LockAudio()` again. A normal pthread mutex
  deadlocks the game; use a recursive mutex.
- Validate the whole path with a short diagnostic tone only while debugging,
  then remove it. A successful `sound_driver_playframe()` return proves only
  that the API accepted samples, not that the physical amplifier is live.

### Display and test discipline

- Keep audio and video driver initialization independent. Never initialize or
  tear down a second display backend underneath a working SDL framebuffer.
- Test in this order: boot, controls, enter gameplay, audio, run beyond sample
  completion, Start + Select exit, and return to FrogUI. Menu-only testing
  misses audio callback deadlocks and gameplay allocations.
- Capture runtime logs and process memory/context-switch counters on the SD.
  A process whose RSS stays stable while all context-switch counters stop is
  probably deadlocked, not out of memory.
- After every deployment: `sync`, unmount, remount, and compare SHA-256 hashes
  of the local and SD binaries. A successful copy command alone is not proof
  that the console will boot the new file.

## Video player

Drop ordinary video files into `roms/videos/`; no conversion step is required.
The player uses the stock firmware's `libffplayer` hardware decoder and accepts
MP4, MKV, AVI, MOV/M4V, MPEG/MPG, TS and WebM containers. Actual codec support
is determined by the firmware decoder.

Its MinUI-style controls are drawn as a transparent overlay and inherit the
active TreeFrogUI theme colors. A/Start pauses, Left/Right seeks 10 seconds,
L/R seeks 60 seconds, and B/Select returns to TreeFrogUI.

## Simple music player

Drop MP3, M4A, AAC, WAV, FLAC, OGG or Opus files into a folder below
`roms/music/`; each folder is an alphabetical playlist. A/Start pauses,
X/Y selects the previous/next track, Select cycles sequential, loop and random
modes, and B returns to TreeFrogUI. Playback mode persists between tracks.
ID3v1/ID3v2 title, artist and album metadata and standard embedded APIC JPEG
covers are displayed when present; the filename is used when title metadata is
missing. Codec support depends on the device firmware. Rockbox remains
available for advanced library use.

## Image viewer

Drop JPG/JPEG, PNG, BMP, GIF, TGA, ICO, WebP or TIFF images into
`roms/images/`. JPEG and PNG use the framebuffer renderer for deterministic
zooming and panning; the remaining formats use the firmware picture decoder.

L1/R1 browses adjacent images (or Left/Right while fitted), A switches between
Fit and Fill, X/Y zoom in and out up to 4x, and the D-pad pans a zoomed page.
Start toggles the themed controls; that visibility state is retained while
turning pages. B/Select returns to TreeFrogUI. The image, music and video apps
share the same rounded control panel, progress styling and theme colors.
