# BB4Armada

Unofficial Bloodborne runtime and local AOT toolkit for ArmadaOS and Linux ARM64 handhelds.

**[Download the latest release](https://github.com/millee91/BB4Armada/releases/latest)**

The release includes the Linux ARM64 runtime and the Windows AOT Rebuild tool, along with project and dependency source archives and SHA-256 files.

## Components

- [BB4Armada-Core](https://github.com/millee91/BB4Armada-Core) — Linux ARM64 runtime.
- [BB4Armada-Rebuild](https://github.com/millee91/BB4Armada-Rebuild) — Windows tool for local AOT compilation.

## Included features

- In-game online server selection for The Hunter's Dream and SuperMedo.
- Public release checks and automatic runtime updates.
- Compatible and RP6 Optimized AOT profiles in the Windows tool.
- AOT compilation runs locally on the user's PC with the user's own game files.

## Build tooling

- [Candidate tooling builds](https://github.com/millee91/BB4Armada/actions/workflows/candidate-builds.yml) — manually compile Core and/or Rebuild into downloadable Actions artifacts. These builds do not publish releases.
- [Offline tooling checks](https://github.com/millee91/BB4Armada/actions/workflows/offline-tooling-checks.yml) — updater and helper checks.
- [Publication audit](https://github.com/millee91/BB4Armada/actions/workflows/publication-audit.yml) — scans selected filenames and credential patterns in repository histories.

## Licenses

See [LICENSE-AUDIT.md](LICENSE-AUDIT.md) and the [license evidence workflows](https://github.com/millee91/BB4Armada/actions/workflows/license-evidence.yml) for license information and review records. Components retain their applicable upstream licenses and notices.

## Game files and credits

Users must supply their own lawfully obtained game files. No PKGs, game executable dumps, game assets, decryption keys or precompiled game-specific AOT libraries are distributed. Do not upload game files or logs containing credentials to issues.

Thanks to ducvd89, kitocato and the Orbis contributors. This project is not affiliated with Sony or FromSoftware.
