# RackMatch leads — updated 2026-12-20 04:56 UTC

## Sources
- reddit: ERROR HTTP Error 404: Not Found
- TomsHW-PSU: ERROR mismatched tag: line 77, column 2
- Level1Techs: ok, 30 items, 8 matches
- STH: ok, 20 items, 1 matches

## Threads (newest first)

- Thu, 17 Dec 2026 | Level1Techs | [Qwen4-35B-A3B Q4_K_M on an 8 GB RTX 3070: 49–57 tok/s in OpenCode and 60.6 tok/s with 126K input tokens](https://forum.level1techs.com/t/qwen4-35b-a3b-q4-k-m-on-an-8-gb-rtx-3070-49-57-tok-s-in-opencode-and-60-6-tok-s-with-126k-input-tokens/262211) | gpu
  > OpenCode is my coding harness of choice right now. It sends coding tasks to a large language model (LLM), uses tools to read files, apply edits, or run tests, and feeds the results back to the model. One thing I love about OpenCode is that I can swap in almost any LLM and keep the same MCP tools, skills, and permissions for CLI commands. Here’s my config . Lately, I’ve been playing with Qwen4 loca
- Thu, 17 Dec 2026 | Level1Techs | [Qwen4-35B → Qwen3.8-Flash-Next FP4 - Rust build 9 min → 3 min](https://forum.level1techs.com/t/qwen4-35b-qwen3-8-flash-next-fp4-rust-build-9-min-3-min/262191) | gpu
  > I Swapped my lab’s daily LLM on a single RTX PRO 6000: Qwen4-35B-A3B → NVIDIA’s Qwen3.8-Flash-Next FP4-Local Same card, same tests, back to back: Amateur radio questions (7 checks) • Qwen4-35B-A3B (Q8, llama.cpp): 5/7. It gave no answer for a 6-character grid’s lat/lon, and said 17 m and 12 m share 30 m’s 200 W limit (they don’t). • Qwen3.8-Flash-Next FP4: 7/7, including the exact centre of DN13jo
- Thu, 17 Dec 2026 | Level1Techs | [Looking for detailed shots of DGX VR NVL72](https://forum.level1techs.com/t/looking-for-detailed-shots-of-dgx-vr-nvl72/262198) | rack
  > I’m recreating the Vera Rubin NVL72 rack down to the smallest details for a personal 3D modeling project. Makes sense an ~$8M system doesn’t get unboxing videos, though reference photos and video are still surprisingly scarce. The official PDF and partner material have been useful so far, but I’m hunting for closer shots of the faceplates, rear MGX layout, fine details. Let me know if you’ve seen 
- Sun, 20 Dec 2026 | Level1Techs | [Unreal Editor on Arm](https://forum.level1techs.com/t/unreal-editor-on-arm/262307) | gpu
  > Turns out that Unreal Editor doesn’t natively support Windows on ARM, even though the engine can target the architecture for gaming. As such, I’ve had to dust off my Radeon RX 6400, with its meagre 4 GB of VRAM, to get my foot on the ladder. Of course, by the time I’m ready to fork out for a new GPU, Epic will probably announce native ARM support for the editor. At least I’m getting over 60 FPS on
- Sat, 19 Dec 2026 | STH | [My new favorite UPS. APC SMTL1500RM3UC](https://forums.servethehome.com/index.php?threads/my-new-favorite-ups-apc-smtl1500rm3uc.57011/) | ups
  > 
- Sat, 19 Dec 2026 | Level1Techs | [[Project] A cheap Qwen4-35B box: two $120 AMD MI25s in a Dell Precision 5820 (~200 tok/s code, 450+ tok/s Claude Code edits) with custom gfx900 HIP kernels and a 56-line AVFS kprobe](https://forum.level1techs.com/t/project-a-cheap-qwen4-35b-box-two-120-amd-mi25s-in-a-dell-precision-5820-200-tok-s-code-450-tok-s-claude-code-edits-with-custom-gfx900-hip-kernels-and-a-56-line-avfs-kprobe/262278) | gpu, psu
  > Sharing a fun surplus-enterprise-hardware rabbit hole that turned out way faster than expected. The Rig (~$600 base build) Host: Dell Precision 5820 Tower (Xeon W-2125, 64 GB ECC RDIMM, 950 W PSU + re-pinned 10-pin PDB GPU cable) GPUs: 2× AMD Instinct MI25 (16 GiB HBM2 each = 32 GiB @ 968 GB/s), flashed to Radeon Pro WX 9100, repasted across GPU die + HBM2 interposer with PTM7950 Cooling: Sealed P
- Sat, 19 Dec 2026 | Level1Techs | [Lingyao Quad V100 All In One Ebay Listing- what the heck is this thing?](https://forum.level1techs.com/t/lingyao-quad-v100-all-in-one-ebay-listing-what-the-heck-is-this-thing/262291) | psu
  > I was just perusing AI mini PCs on Ebay and came across this monstrosity: ebay.com Pardon Our Interruption... I looked on Youtube and searched the forum, but didn’t see anything about it. It looks like 4x V100s on one board, and two triple rads cooling them. The PSU is blurred out for some reason lol wonder why? Don’t these cards need a CPU? What the heck is this thing? lol 2 posts - 2 participant
- Sat, 19 Dec 2026 | Level1Techs | [Any chance of some tests on your 4xB70 rig with xe-serve Wendell?](https://forum.level1techs.com/t/any-chance-of-some-tests-on-your-4xb70-rig-with-xe-serve-wendell/262292) | gpu
  > I’ve tried xe-serve on a single B70 and performance seems much better on Qwen4 compared to llama.cpp using Vulkan. They are looking for some testing using a 4xB70 rig Wendell. It would be great to get your take on this interesting project. github.com/SergiioB/vllm-hf-int4-g16-xpu docs/COMMUNITY-TESTING.md main # Community Hardware Testing Guide (Arc Pro B50 / B60 / B65 / B70 & Multi-GPU) All offic
- Sat, 19 Dec 2026 | Level1Techs | [8x Pro 6000 or how i learned to vaporize my savings](https://forum.level1techs.com/t/8x-pro-6000-or-how-i-learned-to-vaporize-my-savings/262259) | gpu, psus
  > I’ve had a few folks asking about the details of my multi pro 6000 GPU setup so figured i’d share more massively. Right now i’m running the full FP8 version of DeepSeek v4.1 flash 1214 (200-400tk/s) but I have no brand loyalty and have run GLM 5.3 flagship, Inkling 2 small, Amazon Ergo, and Mistral 5 422b all in the last two weeks. This started as a project to run small open weight models on a dua
