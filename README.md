# BB4Armada

**Native ARM64 Bloodborne compatibility runtime and local AOT toolkit for ArmadaOS and Linux ARM64 handhelds.**

BB4Armada adapts the upstream Bloodborne Android project for Linux/ArmadaOS handhelds using your own game files. The game-specific ARM64 AOT library is compiled locally on your PC.

## Download

- **[Latest stable release](https://github.com/millee91/BB4Armada/releases/latest)** — recommended for most players.
- [All releases and experimental prereleases](https://github.com/millee91/BB4Armada/releases) — newer candidates for testing.

Each complete release includes `bloodborne-linux-arm64.tar.gz`, `BB4Armada-Rebuild-windows-x86_64.zip`, corresponding project/dependency source archives and SHA-256 checksums.

## Features

- Native ARM64 runtime for ArmadaOS and compatible Linux handhelds.
- Retroid Pocket 6 optimized AOT compiler and optional low-GPU-load performance profile.
- Native 16:9, 4:3 and 16:10 display profiles with automatic detection or manual selection.
- 640×480 4:3 rendering with Vela upscaling support for Retroid Pocket Nova.
- External Vela upscaling and frame-generation integration; persistent 30/60 FPS limits.
- Online play via The Hunter's Dream and SuperMedo, with online/offline selection.
- Integrated runtime updates with checksum verification and rollback.
- Windows AOT Rebuild tool included in complete releases.

## Device compatibility

| Device | Status |
| --- | --- |
| Retroid Pocket 6 (12 GB, Snapdragon 8 Gen 2 / Adreno 740, ArmadaOS) | On-device tested |
| Retroid Pocket Nova (QCS8550 / Adreno 740) | Native 4:3 and Vela display profile implemented; Nova hardware testing pending |
| AYN Odin 2 / Mini / Portal and AYN Thor (Base / Pro / Max) | Expected to benefit from the same AOT optimization in a compatible ARM64 Linux environment; not device-tested |

Hardware similarity is not a compatibility guarantee. Firmware, drivers, cooling and OS support may differ. All BB4Armada on-device testing to date has been performed on the 12 GB Retroid Pocket 6.

## Quick start

1. Download the Linux runtime and the Windows Rebuild tool from the same stable release.
2. On your Windows PC, extract the Rebuild ZIP and run `bb-recomp.exe`. Supply your own lawfully obtained Bloodborne 1.09 game files (base game and update PKGs, or an already extracted game with the update merged). Follow the [Rebuild guide](https://github.com/millee91/BB4Armada-Rebuild#use-the-tool) to generate ARM64 AOT code locally.
3. Extract the Linux runtime archive on your ARM64 device. Place your extracted game files in `game/` and the generated AOT library in `aot/`, relative to the runtime folder (not inside an additional nested game folder). Keep the generated AOT metadata alongside the library.
4. Launch `bloodborne.sh` from the runtime folder, or add that launcher to Steam as a non-Steam game. Keep this launcher as the Steam target so runtime updates can be activated automatically.

Expected folder layout:

```text
bloodborne-linux-arm64/
├── bloodborne.sh
├── updater.py
├── game/
│   ├── eboot.bin
│   └── sce_module/
├── aot/
│   ├── libbbaot.so
│   └── libbbaot.json
└── data/
```

Run from a terminal in the runtime folder:

```bash
./bloodborne.sh
```

For Vela, install and configure Vela separately in your Steam/ArmadaOS environment. No proprietary game data or game-specific AOT output is included in the release.

## Performance and Vela

The Rebuild tool offers the `RP6 Optimized (O2)` AOT compiler profile. The optional runtime performance profile (`--rp6-performance`) creates a separate `data/bbport-rp6.ini`, keeping the regular settings file intact. It uses 960×540 output in the standard 16:9 configuration, live resolution, Lower (1) model detail and reduced graphics effects (chromatic aberration, depth of field, motion blur, SSAO, game anti-aliasing, dynamic shadows and screen-space reflections disabled).

The in-game menu (Insert or L3+R3) allows persistent 30/60 FPS limit selection. Restart the game to apply changes. A frame-rate limit is a target, not a guarantee of achieved FPS.

### Native aspect ratios and Vela

Select **Aspect ratio (next launch)** in the in-game settings: Auto (display), 16:9, 4:3 or 16:10. Automatic mode uses the available panel information and includes a Nova device-tree fallback. Camera, UI viewport and HUD placement are adapted to the selected aspect ratio.

| Aspect ratio | Vela scene and swapchain size |
| --- | --- |
| 16:9 | 960×540 |
| 4:3 (Nova profile) | 640×480 |
| 16:10 | 640×400 on a 1280×800 panel; otherwise 960×600 |

Enable **Vela at next launch** in the menu, or use `--vela` in your Steam launch setup. Vela mode uses a fixed native surface and disables the game's internal upscaler, allowing external Vela upscaling and frame generation to be configured separately. 4:3 may use GPU upscaling in Vela; NPU model availability depends on the external Vela setup. Vela's final output resolution is controlled by Vela and the display environment.

Native 4:3 with Vela detection has been verified on RP6. The Nova profile is implemented but has not yet been tested on Nova hardware; 16:10 profiles also await on-device validation.

Examples (run from the runtime directory or use the flags in your Steam launch setup):

```bash
./bloodborne.sh --vela --aspect=4:3
./bloodborne.sh --aspect=16:9 --native
./bloodborne.sh --rp6-performance
```

## Online play

BB4Armada supports two community online servers:

- **The Hunter's Dream** — Discord account linking.
- **SuperMedo** — Discord account linking or a SuperMedo Online ID and password.

Online play is the default when no offline preference has been set. Choose the server or switch between online and offline play in the in-game online settings. The saved server choice takes effect on the next launch. If the Discord sign-in browser remains open after login, close it manually.

BB4Armada is an independent, unofficial client for these community services. Availability and matchmaking depend on the selected server.

## In-app runtime updates

The standard launcher checks the public GitHub releases at startup. The updater can download newer runtime releases (including prereleases), verify the SHA-256 checksum and activate the updated runtime. No GitHub account or personal access token is required. If a graphical prompt is unavailable, the updater may install automatically.

The existing `game/`, `aot/`, `data/` and settings are preserved. AOT output is generated locally and is not included in runtime updates; a newer Rebuild Tool may be necessary if a future runtime needs additional AOT features.

To check manually or roll back to the previous installed runtime, exit the game and run from the runtime folder:

```bash
python3 updater.py --check-update
python3 updater.py --rollback
```

The updater currently has no stable-only channel selector. GitHub's Latest label identifies the stable release for manual downloads.

## Troubleshooting

- If the game fails to start after changing the aspect ratio, select 16:9 with `./bloodborne.sh --aspect=16:9 --native` and inspect `launch.log`. In-game aspect and Vela changes apply after restarting.
- For an AOT miss, review `app/logs/aot-misses.log` inside the active runtime (the updater may store active versions under `.bb-updates/versions/`). Use a matching release's Rebuild Tool if a new AOT build is required.
- Report problems with the runtime release tag, device, selected profile and relevant log excerpts. Never include credentials, game files or proprietary game-derived AOT output.

## Components

- [BB4Armada-Core](https://github.com/millee91/BB4Armada-Core) — Linux ARM64 runtime, online services, performance/display profiles and runtime updater.
- [BB4Armada-Rebuild](https://github.com/millee91/BB4Armada-Rebuild) — Windows tool for local AOT compilation.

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
