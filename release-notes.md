## TreeFrogUI v2.1.0_a prerelease

### Changes since v2.0.0_g

- **Safer game saves.** PicoArch checks writes and replaces state and battery save files only after the new copy is ready. Failed writes preserve the previous save. Unreadable autosaves are protected, and manual slots stay separate from the automatic resume slot.
- **More responsive browsing.** Game grids reuse a bounded page of artwork and build it one tile at a time. List artwork waits for the selection to settle. The 3,000-game MIPS QEMU fixture showed roughly one tenth of the previous grid-render time.
- **Readable titles and controls.** Recents reserves room for playtime, game titles use a font-measured ellipsis, and Search fits alongside the other footer actions on narrower screens.
- **Settings survive restart.** Saved font size and decorative pill preferences take priority over theme defaults. Settings are replaced safely and failed saves show a message.
- **PCSX4ALL playtime.** Recents and Activity now include PS1 sessions from the default standalone emulator. Time spent in its menu is excluded.
- **Core options pagination.** Hidden options no longer create empty pages or cause a stale page count to overrun the menu buffer. Next and Previous wrap between visible pages.
- **Input recovery.** PicoArch drains SDL input bursts and retries rejected button edges. The reported long-session SF3000 display lag still needs hardware verification.
- **Integer scaling fallback.** The software fallback uses the same integer factor on both axes. The normal hardware scaling path is unchanged.
- **Quieter SD-card logging.** Routine gameplay logging is off by default. Create `log.txt` at the SD root to enable bounded diagnostics. Crash logs are still retained.

### Installation

Use the full ZIP for a clean card or to move from v2.0.0_g. Back up your saves and settings before testing. The included `update.zip` is cumulative from the supported v1.0.15 stable base and carries the v1 update guard.

MIPS QEMU and build checks cover save persistence, pagination, input recovery, scaling geometry, layout, settings, and activity records. Device-specific latency, physical-panel rendering, and live PCSX4ALL activity on R36SX v2.6 remain open for hardware testing.
