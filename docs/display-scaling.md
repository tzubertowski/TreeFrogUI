# Display scaling

TreeFrogUI keeps display scaling on the hardware path: the display controller resizes the game frame, so the choice does not cost CPU time.

## Aspect ratio menu

Open it with **SELECT + START → Options → Audio and video → Aspect ratio**.

| Device | Choices |
|---|---|
| R36SX family | Integer, Native, 4:3, 16:9, 3:2, 5:4, 8:7, 16:10, Fill |
| SF3000 family (SF3000, SF3000 HD, SF3100, SF3500), from v2.0.0_g | Integer, Native, 4:3, 16:9, 3:2, 5:4, 8:7, 16:10, Fill |
| GB350 | Integer, Native, Fill |

**Native** uses the aspect ratio the emulator core reports for the game (3:2 for a Game Boy Advance game, for example). **Integer** uses the largest whole-number multiple of the game frame that fits the screen. The game is centered, with bars where the picture does not fill the panel.

## Older builds

Before v2.0.0_g the SF3000 family went through the stock display driver, which only offers a fit mode and a fill mode, so in practice only Fill changed the picture, and later builds trimmed the menu to Integer, Native and Fill so that it did not list choices that did nothing. One build also drew Integer on the CPU, and audio stutter with Integer was reported on some systems (NES, GBA, Mega Drive). If you see either problem, update to the current release.

## If the ratios seem to do nothing

The frontend falls back to the stock fit when it cannot open the display viewport (for example on an HDMI output, or when the display area is not exactly the panel). The menu then still lists every ratio, but only Fill changes the picture. [Turn logging on](../README.md#troubleshooting--logs) and look for a line starting with `Game display fallback`; if you find one, please include it in your report.

## Notes for developers

See `TODO_RAW_HCGE_VIEWPORT.md` and `HCGE_NEAREST_TODO.md` in the picoarch repository for the hardware-level notes. The raw viewport note describes an older approach; the current frontend sets the viewport through the framebuffer scale and position controls. The remaining hardware-only work is sharp (nearest) scaling.
