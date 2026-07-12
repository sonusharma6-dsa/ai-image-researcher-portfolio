# Flux.1 & Stable Diffusion XL (SDXL) Prompt Engineering Guide
This guide details prompt engineering methodologies for the **Flux.1 (Schnell, Dev, Pro)** model family by Black Forest Labs and **Stable Diffusion XL (SDXL)**, focusing on text rendering, structural prompt formatting, and upscaling pipelines.

---

## 1. Flux.1 Prompting Methodology
Flux.1 is trained on rich natural language descriptions. Unlike older Stable Diffusion models that require "comma-separated tag salads," Flux.1 performs best with descriptive, grammatically correct English paragraphs.

### Text Rendering & Typography Control
Flux.1 has state-of-the-art text generation capabilities. Use double quotes to define exact text to render.

*   **Prompt Template:**
    ```text
    A high-quality [Format] of [Subject] holding a sign that says "[Text]" in a [Font Style] font. The background is a [Background details], captured with [Camera details].
    ```
*   **Applied Example: Cyberpunk Billboard**
    ```text
    A cinematic wide-angle photograph of a bustling futuristic cyberpunk street in Neo-Tokyo at night. In the center, a massive holographic billboard glows intensely, displaying the word "NEURAL-FLUX" in a bold, neon-pink, clean sans-serif typeface. Raindrops are falling through the holographic light beams, refracting cyan and magenta sparkles. Shot on Canon EOS R5, 24mm f/2.8 lens, wet pavement reflections.
    ```

### Flux.1 Parameters System (ComfyUI / WebUI)
*   **Steps:** `20 - 30` (Dev/Pro), `4 - 8` (Schnell)
*   **Guidance Scale (CFG):** `3.5` (Flux uses a modified guidance scale; values above 4.5 will cause oversaturation).
*   **Sampler:** `Euler`
*   **Scheduler:** `Simple` or `Beta`

---

## 2. Stable Diffusion XL (SDXL) Custom Prompting
SDXL relies on a dual-text encoder system (CLIP L and CLIP G). It requires structured prompts with positive tokens first, followed by style/medium modifiers.

### SDXL Positive Prompt Structure:
```text
(Core Subject:1.2), detailed setting, lighting conditions, photography style, lens specification, artist/platform style presets --n (Negative Prompts)
```

### Applied Example: Product Design Render
*   **Positive Prompt:** `A close-up studio shot of a sleek, matte-black electric espresso machine on a marble kitchen countertop. Subtle steam escaping from the portafilter, warm morning sunlight cutting through a window creating soft shadows. Shot on Phase One XF, 120mm lens, f/4, professional catalog photography, commercial design. Clean composition, sharp focus, 8k resolution.`
*   **Negative Prompt:** `ugly, deformed, low quality, duplicate, cartoon, 3d render, plastic texture, text, logo, watermark, oversaturated, chromatic aberration, sensor dust`

---

## 3. High-Fidelity Upscaling & Restoration Pipelines
To transform raw AI outputs into print-ready or professional web assets, use this multi-stage upscaling workflow:

### Stage 1: Latent Upscaling (ComfyUI Workflow)
1.  Generate image at base resolution (`1024x1024` for SDXL, `1024x1024` or `1280x720` for Flux).
2.  Pass the latent output through a **Latent Upscaler** (e.g., `Latent (bicubic)` at `1.5x` scale).
3.  Re-sample using `KSampler` with a low denoise factor (`0.30 - 0.40`) to add micro-details without altering the composition.

### Stage 2: ControlNet & Tile Upscaling
1.  Load the upscaled image into an **Ultimate SD Upscale** script.
2.  Use the **ControlNet Tile** model to preserve structural boundaries.
3.  Upscale model: **`RealESRGAN_x4plus`** or **`4x-UltraSharp`**.
4.  Denoise set to `0.25` for maximum structural retention.
