# AUREALIS OS – Local AI Hardware Plan

## Verified target device
- macOS Catalina 10.15.8
- Intel Core i7-3615QM, 2.30 GHz, 4 cores / 8 logical CPUs
- 8 GB RAM
- Intel HD Graphics 4000 (shared memory) and NVIDIA GeForce GT 650M (512 MB VRAM)
- 348 GB free disk at time of diagnostic

## Engineering decision
Start CPU-only. Do not assume modern GPU acceleration: 512 MB dedicated VRAM is insufficient for current local language models, and Catalina is too old for many current one-click runtimes. The first prototype should test a small, quantized 0.5B–1.5B parameter model with a compatible llama.cpp build only after confirming the compiler/toolchain can build on Catalina.

## Safety and performance gates
1. Confirm available memory, thermal behavior, and battery/power conditions.
2. Build or obtain a Catalina-compatible runtime from a trusted source; verify release compatibility and checksums.
3. Keep the inference API bound to 127.0.0.1 only.
4. Do not expose a model API to LAN or internet by default.
5. Cap context length and CPU threads; measure latency and memory before enabling background operation.
6. If the device swaps heavily, overheats, or becomes unresponsive, disable background inference.
7. Do not install an OS upgrade, kernel extension, unsigned driver, or privileged service as part of this phase.

## Current implementation state
The AUREALIS OS web shell is a local-first PWA foundation. It has a responsive navigation shell, local notes, local HTTPS app shortcuts, device/network indicators, and an offline app-shell cache. The KI-Zentrale is intentionally a non-executing placeholder until a tested local runtime is installed. No external model is called.

## Later milestones
- M1: PWA shell + offline cache + local data export.
- M2: Local model runtime proof-of-concept on the verified Mac.
- M3: Authenticated localhost bridge between the shell and runtime.
- M4: Optional desktop launcher and native wrappers.
- M5: Metaverse/3D workspace only after selecting an actual 3D engine and defining performance targets.
- M6: Cross-device sync only after explicit account, encryption, backup, and data-separation design.

## Explicit non-goals for this Mac
This 2012-era Intel Mac is not a GPU AI supercomputer. Do not promise large models, fast inference, autonomous terminal control, or modern 3D rendering on this hardware.
