# PCSX4ALL playtime

FrogUI uses the same absolute ROM path for Recents and playtime. PCSX4ALL starts a monotonic timer after the disc has loaded. The timer stops while the emulator menu is open. An explicit exit or a normal return from emulation records active seconds in `frogui/standalone_sessions.txt`. A successful session under one second displays as one second. Startup failures and crash exits leave no new record. The date comes from the device wall clock at exit.

FrogUI combines these records with the existing PicoArch totals for Recents and with the session ledger for Activity. This also covers a game played with both PCSX4ALL and a libretro core over time. Libretro ports use the existing PicoArch writer. Standalone scripts require their own gameplay start and exit signals before they can use the standalone ledger.

Build PCSX4ALL from the updated source and package it with the updated FrogUI. Set `TREEFROG_PCSX4ALL_BIN` to the absolute path of the new binary when running `build_release.sh` or `build_local_bundle.sh`. With the variable unset, release packaging continues to use the binary from its staging directory.

Run `sh tests/test_standalone_activity.sh` in FrogUI after building it. The test uses disposable storage under MIPS QEMU and checks short and repeated sessions, paused time, short-write rollback, and legacy and current libretro totals.
