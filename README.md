# BB4Armada

Unofficial Bloodborne runtime and local AOT toolkit for ArmadaOS and Linux ARM64 handhelds.

**[Download the newest release](https://github.com/millee91/BB4Armada/releases)**

The release includes the Linux ARM64 runtime and the Windows AOT Rebuild tool, along with project and dependency source archives and SHA-256 files.

## Components

- [BB4Armada-Core](https://github.com/millee91/BB4Armada-Core) — Linux ARM64 runtime, online services, Vela launch profile and in-app runtime updater.
- [BB4Armada-Rebuild](https://github.com/millee91/BB4Armada-Rebuild) — Windows tool for local AOT compilation.

## Online play

BB4Armada supports two working community online servers:

- **The Hunter's Dream** — Discord account linking.
- **SuperMedo** — Discord account linking or a SuperMedo Online ID and password.

Both servers can be freely selected in the in-game online settings. Your server choice is saved, and switching servers takes effect on the next game launch. You can also switch between online and offline play. BB4Armada is an independent, unofficial client for these community services.

## In-app updates

When launched normally, BB4Armada checks the public GitHub releases for a newer runtime. It downloads the release, verifies its SHA-256 checksum, and switches to the updated runtime. Updates do not require a GitHub account or personal access token. The updater keeps the existing game, AOT, data and settings directories.

## Retroid Pocket 6 performance and Vela

All BB4Armada on-device testing has been carried out on a **Retroid Pocket 6 with 12 GB RAM**, running ArmadaOS (Qualcomm Snapdragon 8 Gen 2 / Adreno 740).

The Rebuild tool includes the **Retroid Pocket 6 optimized AOT profile** (O2, labeled `RP6 Optimized (O2)` in the current Windows tool) AOT compiler profile. Core also provides an optional Retroid Pocket 6 performance profile that uses 960×540 rendering and output, a 30 FPS target, live resolution, and a reduced graphics workload. It sets model detail to Lower (1) and disables chromatic aberration, depth of field, motion blur, SSAO, game anti-aliasing, dynamic shadows and screen-space reflections. The profile uses a separate settings file so the normal settings are preserved.

Other handhelds with Snapdragon 8 Gen 2 or equivalent silicon, such as the Retroid Pocket Nova (QCS8550 / Adreno 740), AYN Odin 2, Odin 2 Mini, Odin 2 Portal and AYN Thor (Base, Pro and Max), are expected to benefit from the same AOT compiler optimization when running a compatible ARM64 Linux environment. These are hardware-based expectations rather than device compatibility guarantees; firmware, drivers, cooling and OS support may differ.

The **Vela** launch profile requests a 960×540 scene and output and disables the game's internal upscaler so external Vela can handle upscaling and frame generation. Launch with `--vela` when using the Vela setup in Steam.

## Build tooling

- [Candidate tooling builds](https://github.com/millee91/BB4Armada/actions/workflows/candidate-builds.yml) checks official stable Bloodborne for Android releases every six hours. A new upstream revision is built for ARM64 and published as a BB4Armada pre-release only after all automated checks pass. Manual workflow runs produce test artifacts without publishing.
- The build uses a pinned ArmadaOS image and verifies the Retroid Pocket 6 FFmpeg ABI. Installed RPM versions are recorded for provenance. The finished archive is checked in a separate clean ARM64 container with no build packages installed. All packaged ELF files, including dynamically loaded libraries, must pass the dependency check. SHA-256 checksums are verified before publication.
- These checks cover packaging and library compatibility. Runtime behavior and external Vela integration depend on the target device and its drivers.
- [Offline tooling checks](https://github.com/millee91/BB4Armada/actions/workflows/offline-tooling-checks.yml) — updater and helper checks.
- [Publication audit](https://github.com/millee91/BB4Armada/actions/workflows/publication-audit.yml) — scans selected filenames and credential patterns in repository histories.

## Licenses

See [LICENSE-AUDIT.md](LICENSE-AUDIT.md) and the [license evidence workflows](https://github.com/millee91/BB4Armada/actions/workflows/license-evidence.yml) for license information and review records. Components retain their applicable upstream licenses and notices.

## Game files and credits

Users must supply their own lawfully obtained game files. No PKGs, game executable dumps, game assets, decryption keys or precompiled game-specific AOT libraries are distributed. AOT compilation runs locally on the user's PC. Do not upload game files or logs containing credentials to issues.

Thanks to ducvd89, kitocato and the Orbis contributors. This project is not affiliated with Sony or FromSoftware.
