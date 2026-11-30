# To cite

Running list of everything that needs a citation. Add entries as they come up; tick them off once cited.

Format: `- [ ] <what needs citing> — where it's used — source (if known)`

## Open

- [ ] Stable Diffusion / latent diffusion, incl. the SD 2 Depth2Image checkpoint used by Text2Tex — presentation-11.19 slides 3, 11, 13 (short cite only) — Rombach et al., "High-Resolution Image Synthesis with Latent Diffusion Models", CVPR 2022; checkpoint: Stability AI `stable-diffusion-2-depth`
- [ ] SDXL (RoomTex, RoomPainter backbone) — presentation-11.19 slides 5, 11, 13 (short cite only) — Podell et al., "SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis", ICLR 2024, arXiv:2307.01952
- [ ] ControlNet (depth conditioning in RoomTex, SceneTex, RoomPainter) — presentation-11.19 slides 5, 6, 8, 11, 13 (short cite only) — Zhang, Rao, Agrawala, "Adding Conditional Control to Text-to-Image Diffusion Models", ICCV 2023
- [ ] Variational Score Distillation (SceneTex objective) — presentation-11.19 slides 8, 13 (short cite only) — Wang et al., "ProlificDreamer", NeurIPS 2023, arXiv:2305.16213
- [ ] LoRA (SceneTex's trained critic copy) — presentation-11.19 slides 8, 11, 13 (short cite only) — Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models", ICLR 2022
- [ ] Multiresolution hash encoding (SceneTex texture field) — presentation-11.19 slides 7, 13 (short cite only) — Müller et al., "Instant Neural Graphics Primitives with a Multiresolution Hash Encoding", ACM TOG 41(4), SIGGRAPH 2022
- [ ] DDPM sampler (RoomPainter) — presentation-11.19 slides 9, 10, 13 (short cite only) — Ho et al., "Denoising Diffusion Probabilistic Models", NeurIPS 2020
- [ ] RePaint masking (RoomPainter stage 2) — presentation-11.19 slides 10, 13 (short cite only) — Lugmayr et al., "RePaint: Inpainting using Denoising Diffusion Probabilistic Models", CVPR 2022
- [ ] Telea inpainting (RoomTex sparse holes) — presentation-11.19 slides 6, 13 (short cite only) — Telea, "An Image Inpainting Technique Based on the Fast Marching Method", J. Graphics Tools 9(1), 2004
- [ ] Canny edge detector (RoomTex misalignment removal) — presentation-11.19 slides 6, 13 (short cite only) — Canny, "A Computational Approach to Edge Detection", IEEE TPAMI 1986
- [ ] GenRecon (code base, added as the `GenRecon/` submodule; Trellis.2 prior, projection-based conditioning, chunked scene generation) — project code — Schmid, von Lützow, Hladký, Dai, Nießner, "GenRecon: Bridging Generative Priors for Multi-View 3D Scene Reconstruction", arXiv:2605.23888, 2026; code: https://github.com/kasothaphie/GenRecon
- [ ] Trellis.2 (generative 3D prior used by GenRecon) — project code via `GenRecon/` — source not yet looked up
- [ ] Final venues of RoomTex and RoomPainter: Zotero only has the arXiv versions, so the slides cite arXiv — presentation-11.19 slides 5, 9, 13 — check the published versions and update the references

## Done

- [x] Text2Tex (method, γ strengths, view partitioning, automatic view selection) — presentation-11.19 slides 3, 4, 11–13 — Chen, Siddiqui, Lee, Tulyakov, Nießner, ICCV 2023, arXiv:2303.11396 (Zotero `chenText2TexTextdrivenTexture2023`)
- [x] RoomTex (panorama, empty-room refinement, iterative object texturing, misalignment removal, coloured point clouds) — presentation-11.19 slides 5, 6, 11–13 — Wang et al., arXiv:2406.02461, 2024 (Zotero `wangRoomTexTexturingCompositional2024`)
- [x] SceneTex (multiresolution texture field, cross-attention decoder with pixel = query and reference points = keys/values, VSD, 4,096 reference UVs, 5,000 views, 30k iterations) — presentation-11.19 slides 7, 8, 11–13 — Chen, Li, Lee, Tulyakov, Nießner, CVPR 2024, arXiv:2311.17261 (Zotero `chenSceneTexHighQualityTexture2023`)
- [x] RoomPainter (MVIS, MVRS, related-view attention, sync schedule, 6 / 9 / 12 cameras) — presentation-11.19 slides 9–13 — Huang et al., arXiv:2412.16778, 2025 (Zotero `huangRoomPainterViewIntegratedDiffusion2025`)
- [x] RoomPainter Fig. 2 reproduced — presentation-11.19 slide 14 (backup) — Huang et al. 2025, Fig. 2
- [x] SceneTex pipeline diagram (own diagram adapted from the paper) — presentation-11.19 slide 15 (backup) — Chen et al. 2024, Figs. 2 and 4
- [x] Run times: Text2Tex 8.5 min (whole room) / 70.75 min (per object), SceneTex 2,614.5 min, RoomPainter 46 min on one RTX A6000 — presentation-11.19 slides 10, 11 — Huang et al. 2025, Table 1
- [x] SceneTex ~20 h per scene on one RTX A6000 — presentation-11.19 slides 8, 11 — Chen et al. 2024, Sec. 4.1
- [x] RoomTex ~90 min per scene on 4× A100 — presentation-11.19 slide 11 — Wang et al. 2024, Appendix A
- [x] Inpainting-based methods suffer from seams, accumulated artifacts and loop-closure issues — presentation-11.19 slides 4, 12 — Chen et al. 2024 (SceneTex) Sec. 1; Huang et al. 2025 Secs. 2.2, 4.4
- [x] Text2Tex on rooms: whole-room variant leaves occluded regions blank; per-object variant loses style consistency across objects — presentation-11.19 slides 4, 11 — Huang et al. 2025 Secs. 4.1, 4.4 (Text2Tex-H / -C); Chen et al. 2024 Sec. 4.3
- [x] SceneTex gives blurry textures in occluded regions — presentation-11.19 slides 8, 11, 12 — Huang et al. 2025 Sec. 2.3; Wang et al. 2024 Sec. 4.1
- [x] Without cross-attention, large objects such as a carpet lose a coherent pattern — presentation-11.19 slide 7 — Chen et al. 2024 Sec. 4.4, Fig. 7
- [x] RoomTex is affected by accumulated errors in its inpainting framework — presentation-11.19 slide 6 — Wang et al. 2024, supplementary limitations
