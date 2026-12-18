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

The component migration branches have been integrated into the public default branches ([Core master](https://github.com/millee91/BB4Armada-Core/tree/master) and [Rebuild main](https://github.com/millee91/BB4Armada-Rebuild/tree/main)).

The public updater uses anonymous GitHub release metadata and downloads; users do not need a personal access token. The public Windows GUI persists diagnostic output locally even on failed runs.

## Candidate builds

- [Candidate tooling builds](https://github.com/millee91/BB4Armada/actions/workflows/candidate-builds.yml) — manually compile Core and/or Rebuild; generates downloadable Actions artifacts and checksums, without publishing a release.
- [Offline tooling checks](https://github.com/millee91/BB4Armada/actions/workflows/offline-tooling-checks.yml) — updater tests and helper syntax.
- [Publication audit](https://github.com/millee91/BB4Armada/actions/workflows/publication-audit.yml) — selected filenames and credential patterns in cloned Git histories.

The candidate build workflow does not use a private checkout or custom GitHub secret. The public binaries have not yet been device-validated. The history check does not prove redistribution rights or review submodule histories; dependency and online transport review remains necessary before a verified release. Private game-code variants are not part of this source migration.

## Third-party licenses

See [LICENSE-AUDIT.md](LICENSE-AUDIT.md) and [license evidence workflows](https://github.com/millee91/BB4Armada/actions/workflows/license-evidence.yml). Source-level review and portions of the artifact review have been completed, including the 118 Windows CLI Cargo packages used by Orbis; outstanding release checklist items are tracked there. No official binary release should be published before the checklist is resolved.

## Game data and credits

Users must supply their own lawfully obtained game files. No PKGs, game executable dumps, game assets, decryption keys or precompiled game-specific AOT libraries are distributed. Do not upload game files or logs containing credentials to issues. All new code and dependencies must have documented redistribution rights; preserve upstream license and copyright notices.

Thanks to ducvd89, kitocato and the Orbis contributors. Components retain their upstream licenses. This project is not affiliated with Sony or FromSoftware.
