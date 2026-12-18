# BB4Armada

Unofficial Bloodborne runtime and local AOT toolkit for ArmadaOS and Linux ARM64 handhelds.

**[Download the latest release](https://github.com/millee91/BB4Armada/releases/latest)**

The release includes the Linux ARM64 runtime and the Windows AOT Rebuild tool, along with project and dependency source archives and SHA-256 files.

## Components

- [BB4Armada-Core](https://github.com/millee91/BB4Armada-Core) — Linux ARM64 runtime, online services, Vela launch profile and in-app runtime updater.
- [BB4Armada-Rebuild](https://github.com/millee91/BB4Armada-Rebuild) — Windows tool for local AOT compilation.

## Online play

The in-game online menu lets you select **The Hunter's Dream** or **SuperMedo**, sign in to the selected service, and switch between online and offline play. The selected server and online preference are stored locally. The Hunter's Dream uses Discord account linking; SuperMedo supports its own sign-in options.

## In-app updates

When launched normally, BB4Armada checks the public GitHub releases for a newer runtime. It downloads the release, verifies its SHA-256 checksum, and switches to the updated runtime. Updates do not require a GitHub account or personal access token. The updater keeps the existing game, AOT, data and settings directories.

## RP6 performance and Vela

The Rebuild tool includes the **RP6 Optimized (O2)** AOT compiler profile. Core also provides an optional RP6 performance profile that uses 960×540 rendering and output, a 30 FPS target, live resolution, and a reduced graphics workload. It sets model LOD to 2 and disables chromatic aberration, depth of field, motion blur, SSAO, game anti-aliasing, dynamic shadows and screen-space reflections. The profile uses a separate settings file so the normal settings are preserved.

The **Vela** launch profile requests a 960×540 scene and output and disables the game's internal upscaler so external Vela can handle upscaling and frame generation. Launch with `--vela` when using the Vela setup in Steam.

## Build tooling

- [Candidate tooling builds](https://github.com/millee91/BB4Armada/actions/workflows/candidate-builds.yml) — manually compile Core and/or Rebuild into downloadable Actions artifacts. These builds do not publish releases.
- [Offline tooling checks](https://github.com/millee91/BB4Armada/actions/workflows/offline-tooling-checks.yml) — updater and helper checks.
- [Publication audit](https://github.com/millee91/BB4Armada/actions/workflows/publication-audit.yml) — scans selected filenames and credential patterns in repository histories.

## Licenses

See [LICENSE-AUDIT.md](LICENSE-AUDIT.md) and the [license evidence workflows](https://github.com/millee91/BB4Armada/actions/workflows/license-evidence.yml) for license information and review records. Components retain their applicable upstream licenses and notices.

## Game files and credits

Users must supply their own lawfully obtained game files. No PKGs, game executable dumps, game assets, decryption keys or precompiled game-specific AOT libraries are distributed. AOT compilation runs locally on the user's PC. Do not upload game files or logs containing credentials to issues.

Thanks to ducvd89, kitocato and the Orbis contributors. This project is not affiliated with Sony or FromSoftware.
