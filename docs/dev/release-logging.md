# Release logging and shutdown audit

The 2.0.0_f-era launcher copied up to 64 KiB from the RAM session log to the SD card every 50 game-loop polls, roughly every ten seconds. It also wrote launcher events throughout startup and transitions. Release builds use `NDEBUG`, which does not disable explicit logging or shell copies.

| Writer | Release behavior | Diagnostics with SD-root `log.txt` |
| --- | --- | --- |
| zhijack | Captures child output in `/tmp/treefrog_ui.log` and keeps the last crash tail per process type on the SD card, up to 256 KiB | Per-boot `zhijack.log` capped at 128 KiB and one 64 KiB session tail per process type at exit |
| PicoArch and libretro cores | Core errors go to the launcher capture. Routine trace and core chatter skip SD writes | `cubegm/logs/picoarch.log` and `cores.log` stop appending at 128 KiB. No per-record SD sync |
| FrogUI | Input diagnostics disabled | `frogui-input.log` records activation and launch events up to 128 KiB, with one previous session. Startup trace goes to the launcher capture |
| Bootstrap hijack | Trace disabled | Root `tfhijack.log` gets boot-only messages and is rotated at diagnostic boot |
| J2ME profiling | Automatic profile and process snapshot disabled | Process snapshot at launch. PicoArch memory profiling defaults to RAM. An explicit `PICOARCH_MEMORY_PROFILE` path remains available for development |

At diagnostic boot the launcher rotates capped logs, retaining up to five backups. Legacy oversized backups can still exceed the current cap. Session snapshots replace the prior file. Stock drivers and standalone binaries can emit their own output. The launcher captures stdout and stderr in RAM before copying bounded tails.

## Shutdown audit

Supported software shutdown calls `sync` before invoking the power GPIO helper. The launcher also syncs after the game exits. PicoArch writes saves to a temporary file and syncs before replacing the previous save. Abrupt physical power removal, interruption of FAT metadata updates, and settings or emulator config files opened directly for replacement remain separate risks. The historical fsck report does not establish a connection between logging and corruption.
