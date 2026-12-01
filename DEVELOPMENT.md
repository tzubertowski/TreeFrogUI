# TreeFrogUI-Enhanced Development Guide

## 1. Repository ownership

The R36SX Enhanced ecosystem consists of three repositories:

- ROM Studio: Drakk3m/R36SX-Studio
- Enhanced frontend: Drakk3m/TreeFrogUI-Enhanced
- Runtime: Drakk3m/TreeFrogUI_picoarch

All repositories use main as their integration branch.

Follow the repository workflow and operator approval requirements defined in [AGENTS.md](AGENTS.md).

## 2. Architecture

ROM Studio SQLite is the canonical source of truth for library management, game metadata, player identity and achievement definitions.

Enhanced owns frontend presentation, navigation, game information, themes and achievement visualization.

PicoArch owns emulator execution, achievement evaluation and newly earned runtime progress.

The SD card is an offline interchange medium governed by a versioned contract.

See the [Achievement Data Contract](docs/contracts/achievements/v1/README.md).

## 3. Source layout

FrogUI source is integrated directly into the Enhanced repository root.

- frogui_libretro.c: main frontend implementation.
- Makefile: frontend build configuration.
- external/: external source submodules.
- fonts/: frontend font resources.
- lang/: translations.
- apps/: standalone applications.
- hijack/: stock firmware boot integration.
- diagnostics/: development diagnostics.
- tests/: automated regression tests.
- sdcard/: versioned SD resources and staging.
- docs/: technical documentation.

Generated frontend binaries belong in out/.

The frogui/ directory on the target SD remains part of the runtime layout.

## 4. Build environment

Use Linux or WSL2 with a compatible SF3000 MIPS32r2 little-endian hard-float cross-toolchain.

Initialize the external source dependencies:

```bash
git submodule update --init --recursive
```

The build environment supports these variables:

- WORK_ROOT
- TOOLCHAIN
- MIPS
- SYSROOT

See the [README build instructions](README.md#building-from-source) for workspace configuration.

Build the Enhanced frontend from the repository root:

```bash
./build_libretro.sh
```

Expected output:

```text
out/frogui_libretro.so
```

Do not use the legacy Makefile.sf3000 to build the Enhanced frontend.

The consolidated build configuration requires compilation and physical validation before production acceptance.

## 5. SD-card runtime layout

The relevant runtime paths are:

```text
SD/
|-- cubegm/
|   |-- cores/
|   |   `-- frogui_libretro.so
|   |-- picoarch
|   |-- picoarch_hi
|   `-- enhanced/
|       `-- ra/
|-- frogui/
|-- roms/
`-- log.txt
```

The log.txt file is optional and enables runtime logging.

This is a conceptual layout, not a complete installation manifest.

Preserve stock CubeGM compatibility and TreeFrogUI adapter semantics. Do not introduce Enhanced-only data into CubeGM exports.

## 6. Development guidelines

- Preserve accepted navigation and controller behavior.
- Maintain compatibility with existing system aliases.
- Preserve translation and artwork fallbacks.
- Avoid unnecessary allocations and filesystem operations during rendering.
- Maintain stable ROM and player identities.
- Preserve existing saves and runtime-owned achievement progress.
- Keep changes modular and reviewable.
- Do not assume that upstream device compatibility implies Enhanced acceptance.

## 7. Offline achievements

Use the versioned Achievement Data Contract.

Preserve the local-offline-v1 and sealed-v1 trust policies.

Official achievement definitions must not be publicly distributed without authorization.

Diagnostic and locally earned progress must never be submitted to official RetroAchievements services.

Preserve the accepted RA-K07 reference installation and the original diagnostic fixtures.

## 8. Validation

Distinguish the following acceptance levels:

1. Static analysis and syntax validation.
2. Host regression tests.
3. Sanitizer and memory-safety tests.
4. MIPS cross-compilation.
5. Emulator or QEMU validation.
6. Physical device acceptance.

Host or QEMU success does not constitute physical acceptance.

Use a separate test SD for physical validation. Back up existing binaries and configuration before replacing them.

Record the source commit, binary SHA-256, runtime version, device model and test results.

## 9. Release management

The inherited release workflows have been archived under:

docs/upstream/workflows/

They must not be reactivated without explicit operator approval.

Enhanced release artifacts must be traceable to their source commits and compatible PicoArch builds.

Do not publish a release based on an unverified upstream binary bundle.

The [inherited release guide](docs/dev/RELEASING.md) remains available as a historical reference.

## 10. Private test assets

Private ROMs, BIOS files and downloaded test assets must remain outside the repository.

The deployment scripts support:

- TEST_ROM_ROOT
- TEST_DOWNLOAD_ROOT
- TEST_STEAM_ROOT
- OPENBOR_GAMES

The default test-assets directory is located in the workspace, outside Enhanced.

Never include personal game collections, credentials, saves or private SD data in release packages.

Privileged deployment and SD operations require operator approval.

## 11. Historical documentation and licensing

The original development guide is preserved at:

[docs/upstream/FrogUI-DEVELOPMENT.md](docs/upstream/FrogUI-DEVELOPMENT.md)

Preserve all upstream contributor credits, copyright notices and applicable licenses.

See [LICENSE.md](LICENSE.md).
