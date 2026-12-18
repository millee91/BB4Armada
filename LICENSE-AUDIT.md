# Third-party license review — 2026-12-18

**Status: source-level review performed; release approval pending artifact-level review.**
Scope: the Linux ARM64 Core and Windows x86_64 Rebuild candidate distributions, not the upstream Android APK or a user's own input/output files. No game content, generated AOT libraries, proprietary Lossless Scaling DLL or MAKO model is intended to be distributed. A passing inventory is not a legal opinion or a blanket certification.

## License decisions

- BB4Armada coordination scripts: GPL-2.0 (retain original license).
- Core: upstream components marked GPL-2.0-or-later retain those grants. Upstream explicitly distributes the combined app, which contains GPL-3.0-or-later online code and Apache-2.0 libraries, under GPL-3.0-or-later. Retain both license texts and original notices; do not relicense individual dependencies indiscriminately.
- Rebuild: GPL-3.0-or-later including upstream's additional GPLv3 section 7 terms on attribution, marking changes and branding. Orbis is a separate executable licensed MIT OR Apache-2.0; it does not change Rebuild's license. Preserve its own license and those of its compiled Rust dependencies.
- For GPL binaries, accompany each release with matching complete corresponding source, build scripts and patches (or another compliant distribution method), not just a generic upstream URL. Keep source downloads available with the binary downloads. Review Apache NOTICE, original copyright and applicable font terms. Do not remove upstream notices.

## Core inventory (source review)

| Component or dependency family | Declared license (verify resolved revision) | Distribution treatment |
|---|---|---|
| Upstream Core, shadPS4, BBSC and bloodborne_pc-derived code | GPL-2.0-or-later for upstream Core/shadPS4; verify individual vendored files | Compiled source, corresponding source and notices |
| THD / bbhost online backend | GPL-3.0-or-later according to upstream | Combined runtime GPLv3-or-later |
| FEX CPUID-derived code | MIT | Compiled excerpts, original notice |
| FidelityFX / FSR-Vulkan | MIT according to upstream FSR 3.1 notice | Verify pinned submodule, nested licenses and any FSR4 resources actually built |
| Qualcomm Snapdragon GSR | BSD-3-Clause per upstream | Embedded shaders, retain copyright |
| Dear ImGui, half | MIT | Compiled, original notices |
| DejaVu Sans font | DejaVu/Bitstream Vera terms; inspect actual font notice | Embedded font, preserve full notice |
| LibAtrac9 | MIT, exact source license verified | Retain original notice |
| sirit | BSD-3-Clause-style license, exact source notice verified | Retain original notice including placeholders verbatim |
| gcn/other vendored code | Individual source licenses; not yet verified at resolved revision | Inspect exact source and compiled use |
| Bloodframe/lsfg-vk | MIT per upstream | Source, original notice |
| DXVK dxbc, pe-parse, toml11, volk | zlib, MIT, MIT, MIT respectively per project notices | Preserve each nested license |
| miniz, Zydis, Zycore, fmt, magic_enum, robin-map | MIT or project-specific permissive notices; verify RPM metadata | Compiled or copied, preserve original notices |
| Boost | BSL-1.0 | Header/shared code, preserve license |
| Vulkan headers, VMA, SPIR-V, glslang | Apache-2.0/MIT/BSD and project-specific exceptions | Verify resolved package and actual compiled pieces |
| Protobuf, Abseil, utf8_range, re2, miniupnpc, nlohmann/json, cpp-httplib, OpenSSL | BSD-3-Clause, Apache-2.0, Apache-2.0, BSD-3-Clause, BSD-3-Clause, MIT, MIT, Apache-2.0 respectively; confirm resolved releases | Online code and optionally bundled RPM libraries, preserve notices |
| kitocato bionic libm shim | GPL-2.0 per kit notice | Separate shim, retain exact source and applicable license |
| FFmpeg, SDL3, glibc, Vulkan loader, driver, libstdc++ | Host libraries, exact versions and build flags from Armada; do not ship copies implicitly | Check final DT_NEEDED and archive; if copied, review the corresponding source and license obligations |
| MAKO learned model assets | CC BY-NC-4.0 per upstream | **Excluded from our runtime distribution**; separate model rights, attribution and noncommercial limits |
| Lossless Scaling proprietary DLL | Proprietary | **Excluded** |
| Vela | External integration | Not bundled; review separately if distribution ever changes |

## Rebuild inventory (source review)

| Component | Declared license | Distribution treatment |
|---|---|---|
| Rebuild + shared prepare | GPL-3.0-or-later; shared prepare GPL-2.0-or-later | Complete corresponding source, additional terms, About attribution |
| FEXCore 2609.1 (9fbdc00...) | MIT | Compiled frontend; preserve license |
| Berkeley SoftFloat 3e | BSD-3-Clause | Compiled helper and FEX, original notice |
| FEX fetched submodules | fmt MIT; xxHash BSD-2-Clause; unordered_dense MIT; range-v3 BSL-1.0; other submodules require exact revision review | Preserve all source notices, distinguish used/unused via build graph |
| LLVM/LLD 23.1.3, libc++, libc++abi, libunwind, compiler-rt | Apache-2.0 with LLVM exception (any legacy notices also retained) | Static libraries and builtins; keep full notices and corresponding source where applicable |
| llvm-mingw / mingw-w64 | Mixed; upstream NOTICES declares ZPL-2.1 / public domain for runtime and headers | Preserve exact toolchain notices and identify actual runtime components |
| SDL3 3.4.18, zlib 1.3.1 | Zlib | Static libraries; retain original notices |
| Dear ImGui f1cc2ae..., mimalloc 3.6.0 | MIT | Static/compiled code, original license |
| Android NDK r29 | Mixed licenses (AOSP and LLVM); upstream records LLVM license for builtins | Verify exact license of shipped libm link stub and builtins, retain NDK notices/source identity |
| Orbis CLI 0.6.0 | MIT OR Apache-2.0 | Standalone official exe, digest pinned; transitive Rust notices separately required |
| Legacy ps4-pkg-tool, Crypto++, zstd | Existing upstream notice covers alternate upstream builds; not intended for the Windows candidate | Verify actual archive; legacy upstream notices retained, not a claim of bundling |

## Exact upstream evidence

- Core baseline: [d9750900](https://github.com/millee91/BB4Armada-Core/tree/d9750900a6472eedc511748e1e640a8798533075), [upstream third-party notice](https://github.com/millee91/BB4Armada-Core/blob/d9750900a6472eedc511748e1e640a8798533075/tools/android/frontend/THIRD_PARTY_LICENSES.txt).
- [Rebuild upstream notices](https://github.com/millee91/BB4Armada-Rebuild/blob/main/NOTICES), [additional terms](https://github.com/millee91/BB4Armada-Rebuild/blob/main/ADDITIONAL_TERMS.md).
- [kitocato v0.4 notices](https://github.com/kitocato/bloodborne-linux-arm64/blob/v0.4/THIRD_PARTY.md), [Bloodframe pinned source](https://github.com/ducvd89/bloodframe/tree/f4ac713aef58d9403a136e179b3b0d163d85eb66).
- [Orbis 0.6.0 workspace manifest](https://github.com/Antti/orbis/blob/v0.6.0/Cargo.toml), [Windows packaging](https://github.com/Antti/orbis/blob/v0.6.0/scripts/release/package-windows.py) (includes the upstream root licenses, not a complete transitive notice bundle). [Exact CLI release dependency inventory workflow](https://github.com/millee91/BB4Armada/actions/workflows/license-evidence.yml).
- [GNU GPLv3](https://www.gnu.org/licenses/gpl-3.0.html), [Apache/GPL compatibility](https://www.apache.org/licenses/GPL-compatibility.html), [Apache license](https://www.apache.org/licenses/LICENSE-2.0), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## Actual candidate findings

The [Core candidate audit](https://github.com/millee91/BB4Armada/actions/runs/50264338253) verified archive checksums, enumerated its files and read ELF dynamic dependencies. The six copied Fedora RPM libraries all supplied original license files:

| Package | Exact version-release | RPM-declared license |
|---|---|---|
| zycore-c | 1.5.2-5.20250928gitba34692.fc44 | MIT |
| zydis | 5.0.0-3.20250928git5091440.fc44 | MIT |
| fmt | 11.2.0-4.fc44 | MIT |
| miniupnpc | 2.3.3-4.fc44 | LicenseRef-Callaway-BSD (inspect supplied text) |
| miniz | 3.1.1-1.fc44 | MIT AND Unlicense |
| protobuf | 3.19.6-20.fc44 | BSD-3-Clause |

The built archive has no bundled FFmpeg, OpenSSL, Vulkan loader, SDL3, glibc or GCC runtime libraries, although ELF links reference host copies. The generated source archive contained 38 license-name candidates (including two unrelated test fixture filenames). The revised license collector excludes executable/binary fixtures. It has not yet been used for a newly compiled archive.

[Strict Orbis audit](https://github.com/millee91/BB4Armada/actions/runs/50264237716): 118 resolved Windows CLI packages (including build dependencies), 12 distinct declared expressions. No restrictive copyleft or noncommercial license appeared in this graph. Most packages are MIT/Apache-2.0 alternatives; others are BSD-2/3-Clause, Zlib, 0BSD, Unlicense, Apache-2.0 with LLVM exception, and unicode-ident also requires Unicode-3.0. All 118 now have at least one original notice file. Initially number_prefix 0.4.0 was missing a standalone notice in its crate; the original MIT notice is preserved from [v0.4.0 LICENCE](https://github.com/ogham/rust-number-prefix/blob/v0.4.0/LICENCE). Legacy slash expressions are treated as the historical dual-license declarations, not as a new license. This is a declared-license and notice review, not a byte-for-byte reconstruction of the prebuilt binary.

The [second Core evidence job](https://github.com/millee91/BB4Armada/actions/runs/50264681410) extracted the exact source notices and confirmed LibAtrac9 (MIT), sirit (BSD-3-Clause-style), the FSR-Vulkan portability layer (MIT) and the embedded DejaVu font's Bitstream Vera/Arev and public-domain change notices. FSR-Vulkan's exact NOTICE distinguishes MIT FidelityFX SDK source subsets from AMD's proprietary signed DLLs and separately supplied FSR4 model/shader assets; the bundled project states those proprietary assets are excluded. Verify the per-file SDK 2.3 notices and actual asset/build settings before release. The evidence artifact contains the complete extracted notices.

## Release checklist — not yet signed off

- [x] Identify major direct dependencies and license families from source/packaging.
- [x] Extend Core and Rebuild packaging to capture original source-tree notices and inventory.
- [x] Add an independent, pinned Orbis Windows-target Cargo license evidence job; include the inventory in future Rebuild packages.
- [x] Review all 118 locked Windows CLI Cargo package license expressions; missing number_prefix 0.4.0 MIT notice restored from original tagged source. The second strict audit passed.
- [ ] Verify Orbis original executable's Rust standard library/toolchain notices and any build-produced code separately from Cargo's package graph.
- [ ] Complete pinned source/submodule and per-file license review, especially Core vendored code, embedded font and shaders, and FEX/NDK/mingw runtime.
- [ ] Review actual Core and Rebuild archive manifests and static/dynamic build link inputs against these inventories; check that no unreviewed content or model files are packaged.
- [ ] Confirm corresponding source completeness including all linked dependency source, precise revisions, patch/build scripts and availability; make any missing source available.
- [ ] Confirm final notices, LICENSE and attribution in package and About UI. No official release until all mandatory checks are resolved.

Evidence collection does not infer a license from an empty directory or grant rights to third-party assets. Re-run on dependency/version changes.
