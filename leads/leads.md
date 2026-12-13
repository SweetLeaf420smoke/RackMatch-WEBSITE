# RackMatch leads — updated 2026-12-13 00:06 UTC

## Sources
- reddit: ERROR HTTP Error 404: Not Found
- TomsHW-PSU: ERROR mismatched tag: line 77, column 2
- Level1Techs: ok, 30 items, 7 matches
- STH: ok, 20 items, 2 matches

## Threads (newest first)

- Sat, 12 Dec 2026 | STH | [Asrock rack stuck at "29" during post](https://forums.servethehome.com/index.php?threads/asrock-rack-stuck-at-29-during-post.56931/) | rack
  > 
- Sat, 12 Dec 2026 | Level1Techs | [trata-MixedGPU: one model on NVIDIA + AMD cards at once (CUDA + HIP), for Strata users with mixed rigs](https://forum.level1techs.com/t/trata-mixedgpu-one-model-on-nvidia-amd-cards-at-once-cuda-hip-for-strata-users-with-mixed-rigs/261998) | gpu
  > If you run Strata on a system with both NVIDIA and AMD cards, you k can’t mix CUDA with HIP GPUs to split a model. I wanted to use the VRAM of all my cards and created a fork that allows to do that: Strata-MixedGPU . So this might be interesting for people with a mixed GPU system who want strata to use all GPUs and VRAM. This is not a competing fork. I want to contribute it to the main project if 
- Sat, 12 Dec 2026 | Level1Techs | [Summer-Desktop (workstation/homeserver semi-replacement) purchase decision](https://forum.level1techs.com/t/summer-desktop-workstation-homeserver-semi-replacement-purchase-decision/262005) | power draw, psu
  > I haven’t been paying attention to the hardware market for a while now and I’ll need some help finding a system that can meet these requirements: Targeting a 7-10w idle power draw, but less than half as much would be ideal. $520 is the hard limit, including PSU, adapters and storage. I will likely be spending a large chunk of that on a SATAII ssd, because I already have one available for a mirror.
- Sat, 12 Dec 2026 | Level1Techs | [Powering SAS drives with SATA adapters](https://forum.level1techs.com/t/powering-sas-drives-with-sata-adapters/262012) | power cable, psu
  > Greetings! I just upgraded my Proxmox server with 4x 10TB Seagate Exos SAS drives, and an accompanying LSI 9300-16I HBA card. I learned that SAS drives won’t power on from a normal SATA power cable, even with a SATA to SAS adapter. Here is how I solved it. HBA: ebay.com Pardon Our Interruption... I used these adapters so that I could use my normal SATA power from my BeQuiet 850w modular PSU: the M
- Fri, 11 Dec 2026 | STH | [[FS] [US-FL]: Ryzen/4090 Complete PC, DGX Spark (GX10), misc](https://forums.servethehome.com/index.php?threads/fs-us-fl-ryzen-4090-complete-pc-dgx-spark-gx10-misc.56957/) | 4090
  > 
- Fri, 11 Dec 2026 | Level1Techs | [Profiling and tuning llama.cpp & whisper.cpp Vulkan shaders on AMD RDNA 2/3, Intel Arc, and APUs](https://forum.level1techs.com/t/profiling-and-tuning-llama-cpp-whisper-cpp-vulkan-shaders-on-amd-rdna-2-3-intel-arc-and-apus/261952) | gpu
  > I have been profiling ggml-vulkan ( llama.cpp and whisper.cpp ) on Linux with GGML_VK_PERF_LOGGER=1 and RADV_DEBUG=shaderstats to find where consumer non-NVIDIA GPUs lose speed compared to CUDA and ROCm, then turning those findings into small, validation-clean patches for upstream. Docs, GPU guides, and patches are up on the vk-evolve site and GitHub repo . Measured results so far (AMD RX 6800 XT 
- Fri, 11 Dec 2026 | Level1Techs | [Lian Li Edge 1300W & Silverstone RM61-312 backplane power issue?](https://forum.level1techs.com/t/lian-li-edge-1300w-silverstone-rm61-312-backplane-power-issue/261939) | psu, psus
  > Earlier this year I started building my new Unraid server. Current Unraid box has 5x12TB exos drives. I have 5x28TB exos that I’m adding to my Unraid, so I bought a new case–the RM61-312 which has 12 hotswap bays on front (3 rows of 4 drives each). Each row is a separate backplane powered by two 4-pin molex connectors, and there are three 80mm fans that also get their power from the backplanes. Ca
- Fri, 11 Dec 2026 | Level1Techs | [GPU prices are going down in Germany](https://forum.level1techs.com/t/gpu-prices-are-going-down-in-germany/261928) | gpu
  > Graphics card prices are falling in Germany, what do you think is happening? Is Jensen personally working overtime at customs, or is demand in the data center sector declining? 9 posts - 8 participants Read full topic
- Fri, 11 Dec 2026 | Level1Techs | [Bosgame M5 Max](https://forum.level1techs.com/t/bosgame-m5-max/261942) | 5090, gpu
  > I recently got Bosgame M5 Max for 6 grand. Partly finance it by selling 5090 that I bought when it was released. Installed Qwen4 with llama via Vulkan to test, here are Qwen4-35B-A3B on Strix Halo (Ryzen AI Max+ PRO 495, 192 GB): llama.cpp Vulkan, ~40 tok/s at Q8 with MTP Hardware / OS AMD Ryzen AI Max+ PRO 495 (Radeon 8065S iGPU, gfx1151), 192 GB unified memory Debian 13 (trixie), kernel 7.3.4 fr
