# Local generation setup (laptop)

- GPU: RTX 3050 Laptop 4GB, ComfyUI portable (CUDA 13 build), --lowvram
- Checkpoint: DreamShaper_8_pruned (SD1.5); base v1-5 also present
- IP-Adapter: ip-adapter_sd15.bin + CLIP-ViT-H-14 image encoder, ComfyUI_IPAdapter_plus node
- Test 2026-12-15: 512x768, 20 steps, about 23 seconds per image
- Face similarity vs approved reference: 0.40 (below the 0.70 acceptance line)
- Verdict: unlimited local drafts / pose trials; cloud generation still wins for final game images. Next improvement: FaceID / PLUS FACE preset.
- Server start: scheduled task FeiyinComfy runs run_comfy.bat (TQDM_DISABLE=1 to avoid log flush errors)
