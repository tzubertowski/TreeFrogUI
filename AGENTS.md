# R36SX Enhanced agent instructions

## Repository ownership and workflow

- R36SX Enhanced: Drakk3m/TreeFrogUI-Enhanced
- PicoArch: Drakk3m/TreeFrogUI_picoarch
- ROM Studio: Drakk3m/R36SX-Studio
- All three repositories use main as their integration branch.
- FrogUI source is integrated directly into Enhanced. It is no longer a nested frogui submodule.
- Use the operator's canonical local checkout. Do not assume machine-specific paths.
- Use at most one temporary feature branch per repository at a time.
- Obtain explicit operator approval before merging into main.
- Delete feature branches after successful integration.
- Preserve accepted versions using Git tags and reproducible release artifacts.
- Never force-push main or discard unique commits.
- Inspect and preserve modified, untracked, generated and unpublished work before switching branches.
- Never reset or clean existing user work merely to make a checkout tidy.
- Record any temporary stash or isolated checkout used for recovery.

## Architecture

- Preserve compatibility with stock R36SX firmware.
- Do not modify the kernel or firmware without explicit approval.
- ROM Studio SQLite is the canonical source of truth.
- Studio owns player identity, profile selection, game associations, metadata and achievement definitions.
- PicoArch owns achievement evaluation and newly earned runtime progress.
- FrogUI owns presentation.
- The SD card is an offline interchange medium, not an identity authority.
- Preserve CubeGM and TreeFrogUI adapter semantics.
- Do not assume CubeGM supports Enhanced runtime features.
- Do not copy ROM bytes into a PC content store.
- Follow the authoritative versioned Achievement Contract.

## Offline achievements

- Use rcheevos for achievement condition evaluation.
- Preserve local-offline-v1 and sealed-v1 trust policies.
- Prioritize correctness, compatibility, reliability and performance.
- Do not introduce unnecessary anti-cheat mechanisms.
- Never submit local or diagnostic progress to official RetroAchievements services.
- Do not distribute official executable achievement definitions without authorization.
- Preserve the accepted RA-K07 NES/FCEUmm reference installation.
- Preserve the original achievement laboratory and Treasure Trail regression fixtures.
- Maintain exact ROM identity, compatible core memory mappings, progress integrity and idempotent imports.
- Never overwrite device-owned progress during Studio export.

## FrogUI development

- Preserve existing system aliases and friendly labels.
- Preserve theme artwork fallbacks, translations and shared pill animation.
- Preserve accepted navigation, rendering and controller behavior.
- Do not replace current integration source with an older feature snapshot.
- Validate performance and memory consumption on the target hardware.
- Distinguish host, QEMU and physical acceptance results.

## Build and release management

- Treat docs/dev/RELEASING.md as an inherited release-process reference.
- The upstream publication workflows are archived in docs/upstream/workflows/.
- Do not reactivate them without explicit operator approval and verified Enhanced build provenance.
- Verify that release scripts match the consolidated repository layout.
- Start fresh release notes for every minor or major release.
- Document all user-facing changes against the actual previous release.
- Include clearly labeled incremental changes for CPG releases.
- Preserve the v1.0.x prerelease base policy until explicitly revised.
- Reject release archives with an unknown base_version.
- Reuse validated core bundles when compiled components have not changed.
- Rebuild only affected binaries when practical.
- Run build_local_bundle.sh only when a full rebuild is required or no valid bundle exists.
- Update affected payload files and bundle checksums.
- Keep comparison ZIPs in release/artifact/.
- Keep current staging and release archives in release/latest/.
- Do not manually edit or commit generated release content.
- Run release tests and archive integrity checks before reporting readiness.
- Do not publish releases or trigger remote release workflows without explicit operator approval.
- Never package personal ROMs, BIOS files, saves, screenshots, credentials or private SD data.
- Preserve configuration backup behavior for intentionally replaced files.

## SD-card operations

- Obtain approval before destructive or privileged operations.
- Use the supported mounting and authorization mechanisms on the operator's machine.
- Preserve existing SD contents and runtime progress.
- Prefer cloned test cards for physical acceptance.
- Synchronize writes and safely unmount before device testing.
- Provide controller-based diagnostics when interactive shell access is unavailable.

## Documentation and commit hygiene

- Do not hard-wrap Markdown prose or list items unnecessarily.
- Keep contributor credits, upstream attribution and source-fork links current.
- Preserve relevant licenses.
- Keep commits focused and reviewable.
- Document architectural decisions, limitations and outstanding blockers.
- Never report physical acceptance based solely on host or QEMU tests.
