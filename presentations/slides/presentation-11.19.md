---
marp: true
theme: genrecon
paginate: true
math: katex
title: Presentation 11.19
description: Indoor scene texturing baselines (Text2Tex, RoomTex, SceneTex, RoomPainter)
---

<!-- Figures: assets/presentation-11.19/*.svg, regenerate with
     uv run python assets/presentation-11.19/make_figures.py   (from presentations/) -->

<style>
section { font-size: 24px; padding: 36px 60px 46px; place-content: start; }
section h1 { border-bottom: none; }
section h2 { font-size: 34px; margin: 2px 0 14px; padding: 0; border: none; color: #202228; }
section p.kicker { font-size: 15px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--accent, #6d6b67); margin: 0; }
section.text2tex { --accent: #2a78d6; }
section.roomtex { --accent: #c25124; }
section.scenetex { --accent: #6250d6; }
section.roompainter { --accent: #0f7e5c; }
section img.fig { display: block; margin: 0 auto; max-width: 100%; }
section p.caption { font-size: 19px; color: #5f5e5a; margin: 12px 0 0; text-align: center; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: center; }
.verdict { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 12px; font-size: 19px; line-height: 1.4; }
.verdict > div { background: #F6F5F0; border-left: 6px solid var(--accent, #898781); border-radius: 4px; padding: 10px 16px; }
.verdict b { display: block; font-size: 14px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent, #6d6b67); margin-bottom: 3px; }
section p.src { position: absolute; left: 60px; right: 150px; bottom: 14px; margin: 0; font-size: 13px; color: #898781; }
ul.legend { list-style: none; padding: 0; margin: 0; font-size: 21px; }
ul.legend li { margin: 0 0 14px; padding-left: 34px; position: relative; }
ul.legend li::before { content: ""; position: absolute; left: 0; top: 5px; width: 20px; height: 20px; border-radius: 4px; background: var(--c); border: 1px solid #c3c2b7; }
section.title { place-content: safe center start; }
section.title h1 { font-size: 64px; margin: 0 0 8px; color: #202228; }
section.title h3 { font-size: 30px; font-weight: 500; color: #444441; margin: 0 0 28px; }
section.title p.methods { font-size: 26px; font-weight: 700; }
table.cmp { display: table; width: 100%; table-layout: fixed; border-collapse: collapse; font-size: 18px; line-height: 1.3; margin: 4px 0 0; }
table.cmp thead th:first-child { border-bottom-color: transparent; }
table.cmp .nw { white-space: nowrap; }
table.cmp tr { background: none !important; }
table.cmp th, table.cmp td { border: none; border-bottom: 1px solid #e1e0d9; padding: 8px 10px; text-align: left; vertical-align: top; }
table.cmp thead th { font-size: 21px; border-bottom: 3px solid currentColor; }
table.cmp tbody th { color: #6d6b67; font-weight: 600; width: 165px; }
.refs { font-size: 17px; line-height: 1.35; }
.refs li { margin-bottom: 6px; }
</style>

<!-- _class: title -->
<!-- _paginate: false -->

# Presentation 11.19

### Texturing indoor scenes with 2D diffusion: four baselines

<p class="methods"><span style="color:#2a78d6">Text2Tex</span> · <span style="color:#c25124">RoomTex</span> · <span style="color:#6250d6">SceneTex</span> · <span style="color:#0f7e5c">RoomPainter</span></p>

---

<p class="kicker">The problem</p>

## A 2D model paints one image; a room needs one texture

<div class="cols" style="grid-template-columns: 540px 1fr;">
<img src="../assets/presentation-11.19/setup-room.svg" width="540">
<div style="font-size:22px">

All four take an untextured mesh and a text prompt, and use a pretrained **depth-conditioned** image diffusion model. They differ in how its 2D outputs become one texture.

**Two questions for each method**

1. **Objects:** is the room painted as one thing or object by object, and who paints what the cameras never see?
2. **Consistency:** when two views see the same surface, what makes them agree?

</div>
</div>

---

<!-- _class: text2tex -->

<p class="kicker">Text2Tex · Chen et al., ICCV 2023</p>

## Paint the mesh one view at a time

<img class="fig" src="../assets/presentation-11.19/t2t-pipeline.svg" width="1150">

<p class="caption">Strength γ: how much of the current paint the model may change. γ = 1 paints from scratch, small γ only touches it up.</p>

---

<!-- _class: text2tex -->

<p class="kicker">Text2Tex</p>

## Each view decides what it may repaint

<div class="cols" style="grid-template-columns: 470px 1fr;">
<img src="../assets/presentation-11.19/t2t-partition.svg" width="460">
<div>
<ul class="legend">
<li style="--c:#3987E5"><strong>New</strong>: not painted yet → paint from scratch (γ = 1)</li>
<li style="--c:#EF9F27"><strong>Update</strong>: painted before, but this view sees it more head-on → repaint (γ = 0.5)</li>
<li style="--c:#B4B2A9"><strong>Keep</strong>: painted from a better angle before → frozen</li>
<li style="--c:#f8f7f3"><strong>Ignore</strong>: background</li>
</ul>
<p style="font-size:18px;color:#6d6b67;margin:6px 0 0">“Better angle” = cosine between the face normal and the viewing direction, remembered per texel.</p>
</div>
</div>

<div class="verdict">
<div><b>Objects</b>Built for a single object. On a room it either paints the whole room as one mesh from the centre (occluded parts stay blank) or each object separately (styles drift apart).</div>
<div><b>Consistency</b>Sequential: each view continues the paint already there, so neighbours match locally. No step sees all views, so seams and early mistakes stay, and the result depends on the view order.</div>
</div>

<p class="src">Room-scale behaviour: Text2Tex-H / -C baselines in Huang et al., 2025; seams and accumulated artifacts: Chen et al., 2024 (SceneTex).</p>

---

<!-- _class: roomtex -->

<p class="kicker">RoomTex · Wang et al., 2024</p>

## One panorama sets the style for the whole room

<img class="fig" src="../assets/presentation-11.19/roomtex-pano.svg" width="1150">

<p class="caption">The panorama is the only image that sees the whole room at once. Everything later starts from a crop of it.</p>

---

<!-- _class: roomtex -->

<p class="kicker">RoomTex</p>

## Then every object is painted on its own

<img class="fig" src="../assets/presentation-11.19/roomtex-object.svg" width="1080">

<div class="verdict">
<div><b>Objects</b>Compositional: the empty room first, then each object with its own close-up views, so hidden sides get painted. Each object is kept as a coloured point cloud, so objects can be moved, added or deleted afterwards.</div>
<div><b>Consistency</b>Style comes from the shared panorama. Within an object, one point cloud is carried from view to view and only the holes are inpainted. Still sequential, so errors build up, hence the edge filter.</div>
</div>

---

<!-- _class: scenetex -->

<p class="kicker">SceneTex · Chen et al., CVPR 2024</p>

## The texture is a small network, trained per scene

<img class="fig" src="../assets/presentation-11.19/scenetex-field.svg" width="1150">

<p class="caption">Why: without this attention, a large carpet gets a different pattern in each view (SceneTex ablation).</p>

---

<!-- _class: scenetex -->

<p class="kicker">SceneTex</p>

## Trained by a diffusion critic, one random view at a time

<img class="fig" src="../assets/presentation-11.19/scenetex-vsd.svg" width="1150">

<div class="verdict">
<div><b>Objects</b>One field covers the whole scene. Objects only matter inside the decoder, where each pixel attends to its own object. Surfaces no view sees well are filled only through that attention and come out blurry.</div>
<div><b>Consistency</b>Built in: there is one texture and every view is a render of it, so views cannot disagree. The diffusion model never paints, it only critiques. The price is about 20 h of optimization per scene.</div>
</div>

<p class="src">Blurry occluded regions: Huang et al., 2025; Wang et al., 2024. Run time: Chen et al., 2024 (one RTX A6000).</p>

---

<!-- _class: roompainter -->

<p class="kicker">RoomPainter · Huang et al., 2025</p>

## Stage 1: denoise all views together, synced through the texture

<img class="fig" src="../assets/presentation-11.19/roompainter-mvis.svg" width="1150">

---

<!-- _class: roompainter -->

<p class="kicker">RoomPainter</p>

## Stage 2: repaint each object alone to fill the holes

<img class="fig" src="../assets/presentation-11.19/roompainter-mvrs.svg" width="1050">

<div class="verdict">
<div><b>Objects</b>Two scales. Stage 1 paints the room as one scene from the centre (one shared style, but occluded parts stay blank). Stage 2 gives every object its own cameras, anchored to the stage-1 paint.</div>
<div><b>Consistency</b>Simultaneous, not sequential: views agree during sampling because they are merged in texture space and share attention. No view goes first, so errors do not pile up. Training-free, 46&nbsp;min per scene.</div>
</div>

<p class="src">Masking in stage 2 follows RePaint (Lugmayr et al., 2022). Run time: Huang et al., 2025, Table 1 (one RTX A6000).</p>

---

<p class="kicker">Comparison</p>

## Side by side

<table class="cmp">
<thead><tr><th></th><th style="color:#2a78d6">Text2Tex</th><th style="color:#c25124">RoomTex</th><th style="color:#6250d6">SceneTex</th><th style="color:#0f7e5c">RoomPainter</th></tr></thead>
<tbody>
<tr><th>What gets painted</th><td>one mesh (made for single objects)</td><td>empty room, then object by object</td><td>whole scene, one texture field</td><td>whole room, then object by object</td></tr>
<tr><th>Occluded surfaces</th><td>blank if the room is one mesh</td><td>own views per object</td><td>only via attention, blurry</td><td>own views per object (stage&nbsp;2)</td></tr>
<tr><th>Views combined</th><td>one after another</td><td>one after another</td><td>all train one texture</td><td>all denoised together</td></tr>
<tr><th>Consistency from</th><td>inpainting around existing paint</td><td>shared panorama, one point cloud per object</td><td>a single shared texture</td><td>texture-space merge + shared attention</td></tr>
<tr><th>Diffusion model</th><td>SD 2 Depth2Image</td><td>SDXL + depth ControlNet</td><td>depth ControlNet + LoRA (VSD)</td><td>SDXL + depth ControlNet</td></tr>
<tr><th>Time per scene</th><td><span class="nw">8.5 min</span> (whole room) / <span class="nw">71 min</span> (per object)*</td><td><span class="nw">~90 min</span> on <span class="nw">4× A100</span> (own report)</td><td>~44 h*</td><td>46 min*</td></tr>
</tbody>
</table>

<p class="src">* Measured by Huang et al., 2025 (Table 1) on one RTX A6000. SceneTex reports ~20 h for itself on the same GPU.</p>

---

<p class="kicker">Takeaways</p>

## Consistency depends on where the views meet

<div class="cols" style="grid-template-columns: 560px 1fr; gap: 28px;">
<img src="../assets/presentation-11.19/summary-map.svg" width="560">
<div style="font-size:21px">

- **One view after another** (Text2Tex, RoomTex): minutes, but views never negotiate, so seams and drift remain. RoomTex fixes the *style* with a panorama, not the order.
- **One shared texture** (SceneTex): views agree by construction, at the cost of hours of optimization and blur where no view looks closely.
- **Joint denoising** (RoomPainter): keeps sampling speed and makes the views agree while they are generated.
- **Occlusion** is solved per object (RoomTex, RoomPainter stage 2). A camera in the room centre cannot see behind furniture.

</div>
</div>

---

## References

<div class="refs">

1. D. Z. Chen, Y. Siddiqui, H.-Y. Lee, S. Tulyakov, M. Nießner. *Text2Tex: Text-driven Texture Synthesis via Diffusion Models.* ICCV 2023. arXiv:2303.11396
2. Q. Wang, R. Lu, X. Xu, J. Wang, M. Y. Wang, B. Dai, G. Zeng, D. Xu. *RoomTex: Texturing Compositional Indoor Scenes via Iterative Inpainting.* arXiv:2406.02461, 2024
3. D. Z. Chen, H. Li, H.-Y. Lee, S. Tulyakov, M. Nießner. *SceneTex: High-Quality Texture Synthesis for Indoor Scenes via Diffusion Priors.* CVPR 2024. arXiv:2311.17261
4. Z. Huang, W. Yu, X. Cheng, C. Zhao, Y. Ge, M. Guo, L. Yuan, Y. Tian. *RoomPainter: View-Integrated Diffusion for Consistent Indoor Scene Texturing.* arXiv:2412.16778, 2025

Building blocks: Stable Diffusion / LDM (Rombach et al., CVPR 2022) · SDXL (Podell et al., ICLR 2024) · ControlNet (Zhang et al., ICCV 2023) · VSD / ProlificDreamer (Wang et al., NeurIPS 2023) · LoRA (Hu et al., ICLR 2022) · multiresolution hash encoding (Müller et al., SIGGRAPH 2022) · DDPM (Ho et al., NeurIPS 2020) · RePaint (Lugmayr et al., CVPR 2022) · Telea inpainting (Telea, JGT 2004) · Canny edges (Canny, TPAMI 1986)

</div>

---

<!-- _class: roompainter -->

<p class="kicker">Backup</p>

## RoomPainter stage 1 (MVIS), original figure

<img class="fig" src="../assets/presentation-11.19/roompainter-fig2.png" width="1150">

<p class="src">Figure 2 from Huang et al., 2025.</p>

---

<!-- _class: scenetex -->

<style scoped>section { padding-top: 24px; padding-bottom: 24px; }</style>

<div class="cols" style="grid-template-columns: 1fr 390px; align-items: start;">
<div>
<p class="kicker">Backup</p>

## SceneTex pipeline overview

<p style="font-size:20px;color:#5f5e5a">The two SceneTex slides in one picture: the texture field (top) is trained from scratch per scene; the diffusion critic (bottom) only guides it and never paints.</p>
<p style="font-size:14px;color:#898781;margin-top:28px">Diagram after Chen et al., CVPR 2024 (Figs. 2 and 4).</p>
</div>
<img src="../assets/presentation-11.19/scenetex-pipeline.png" style="height:636px">
</div>
