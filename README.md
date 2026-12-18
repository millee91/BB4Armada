# BB4Armada

Unofficial Bloodborne integration project for ArmadaOS and Linux ARM64 handhelds.

## Components

- [BB4Armada-Core](https://github.com/millee91/BB4Armada-Core) — native runtime.
- [BB4Armada-Rebuild](https://github.com/millee91/BB4Armada-Rebuild) — local AOT toolkit.

## Roadmap

- Retroid Pocket 6 optimization and 540p profiles.
- Vela integration, folder-based releases and automatic updates.
- The Old Hunters support using user-provided game data.

## Status

Public project setup is in progress. The component forks have separate `armada-migration` branches for work under review:

- [Core migration branch](https://github.com/millee91/BB4Armada-Core/tree/armada-migration)
- [Rebuild migration branch](https://github.com/millee91/BB4Armada-Rebuild/tree/armada-migration)

The public updater uses anonymous GitHub release metadata and downloads; users do not need a personal access token. Rebuild's existing error handling and log output were reported working in the private test build, but that result does not validate the public fork.

No release is being published during migration. The [manual publication audit](https://github.com/millee91/BB4Armada/actions/workflows/publication-audit.yml) inspects public source snapshots for selected sensitive filenames and credential patterns, without building or releasing anything. This limited check does not replace full history, licensing, or provenance review.

## Game data and credits

Users must supply their own lawfully obtained game files. No PKGs, game executable dumps, game assets, decryption keys or precompiled game-specific AOT libraries are distributed. Do not upload game files or logs containing credentials to issues. All new code and dependencies must have documented redistribution rights; preserve upstream license and copyright notices.

Thanks to ducvd89, kitocato and the Orbis contributors. Components retain their upstream licenses. This project is not affiliated with Sony or FromSoftware.
