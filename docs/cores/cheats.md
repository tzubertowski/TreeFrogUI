# Using cheat codes

PicoArch loads RetroArch format `.cht` files when a game starts. Place the file in the system's PicoArch cheats folder and use the game's filename without its ROM extension.

For `roms/gba/Advance Wars.gba`, for example, save the cheat file as:

```text
picoarch/gba/cheats/Advance Wars.cht
```

Create the `cheats` folder if it is missing. For games directly inside a system folder, match that folder name under `picoarch/`. Each game needs its own `.cht` file. PicoArch reads the file at game launch, so restart the game after adding or editing it.

During gameplay, press **SELECT + START**, open **Cheats**, then toggle the codes you want. Back out of the Cheats menu to apply the selected codes. The Cheats menu only appears when PicoArch successfully loads a cheat file for that game.

Menu toggles apply to the current session. To set the default for future sessions, edit the corresponding `cheat0_enable`, `cheat1_enable`, or other enable field in the file to `true` or `false`.

If **Cheats** is unavailable, check the folder, filename, and `.cht` extension. If a code appears but has no effect, check that it matches the game's region and revision and that the core supports that code format.

This applies to games launched with PicoArch. Standalone emulators have their own cheat support, if any.
