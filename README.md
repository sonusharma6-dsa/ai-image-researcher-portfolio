# AI Image Generator & Researcher Portfolio
Welcome to my AI Prompt Engineering and Design Research Portfolio! This repository showcases advanced prompting structures, contemporary design style analyses, color palette research, and custom automation workflows designed to produce commercial-grade visual assets using generative AI models.

---

## 📂 Portfolio Directory Structure

*   📁 **[prompts/](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/prompts/)** - Production-ready prompting systems and guides:
    *   [Midjourney v6 Cinematic Guide](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/prompts/midjourney_photorealistic.md) - Deep dive into camera parameters, lighting tokens, and aspect ratio controls.
    *   [Flux.1 & SDXL Guide](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/prompts/stable_diffusion_flux.md) - Natural language prompting, typography control, and latent upscaling pipelines.
    *   [Commercial Platforms Guide](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/prompts/Leonardo_and_others.md) - Prompt systems for Ideogram 2.0, Leonardo AI, Adobe Firefly, and DALL-E 3 bypass techniques.
*   📁 **[research/](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/research/)** - Design research and visual composition documentation:
    *   [AI Visual Design & Composition Case Study](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/research/case_study_design_trends.md) - Structural compositions (Rule of Thirds, Diagonals), lighting styles, and HSL palettes.
*   📁 **[workflows/](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/workflows/)** - Custom automation scripts for prompt builders:
    *   [prompt_generator.py](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/workflows/prompt_generator.py) - Python script to generate variations of prompts across multiple architectures.
*   📁 **[resume/](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/resume/)** - Tailored professional resume documents:
    *   [Markdown Resume](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/resume/resume.md) - Plain text version ready for ATS systems.
    *   [Sleek HTML Resume](file:///c:/Users/HP/OneDrive/Attachments/ai-image-researcher-portfolio/resume/resume.html) - Visually stunning web page styled with modern typography, print-optimized for PDF export.

---

## ⚡ Quickstart: Automated Prompt Builder

You can use the built-in python utility to quickly construct structured prompts for different models (Midjourney, Flux, SDXL) using optimized visual presets.

### Run CLI Script:
```bash
python workflows/prompt_generator.py "A retro-futuristic mechanical watch floating over lava" --lighting cyberpunk --camera sony --style product
```

### Run and Output as JSON:
```bash
python workflows/prompt_generator.py "A sleek titanium smart-ring on sand" --json
```

---

## 🛠️ Core AI Tech Stack & Toolset
*   **Image Generation Engines:** Midjourney v6, Flux.1 (Schnell, Dev, Pro), Stable Diffusion XL (SDXL)
*   **Prompt Engineering Techniques:** Aspect ratio steering, style controls, negative prompt structures, token weighting, typography rendering
*   **Post-processing & Upscaling:** ComfyUI node workflows, Automatic1111, RealESRGAN, 4x-UltraSharp, ControlNet Tile upscaling
*   **Design & Automation:** Python, Git/GitHub, Photoshop, Photopea, HSL/HEX color theory
