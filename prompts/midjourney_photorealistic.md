# Midjourney v6 Prompt Engineering Portfolio
This directory contains production-ready, highly optimized prompt templates for Midjourney v6. These prompts leverage advanced camera gear terms, precise lighting parameters, composition keywords, and v6 specific parameters to yield commercial-grade, photorealistic visuals.

---

## 1. Cinematic & Commercial Photography Prompt System

### Prompt Template:
```text
[Subject Description], captured in [Shot Type] with [Camera Model], [Lens details], [Lighting Setup], [Color Grading/Vibe], [Time of Day/Location], highly detailed skin texture, micro-details --ar [Aspect Ratio] --style raw --stylize [Value] --v 6.0
```

### Applied Example 1: Editorial Portrait for Fashion Campaign
*   **Prompt:** `A high-fashion editorial portrait of a model wearing a structured emerald green satin blazer, dramatic high collar, sharp jawline, high-contrast cheekbones, captured in a medium close-up, shot on Hasselblad H6D-100c, 85mm lens at f/1.8, cinematic Rembrandt lighting, warm golden highlights and deep velvet green shadows, editorial vogue style --ar 4:5 --style raw --stylize 250 --v 6.0`
*   **Design Intent:** Targets upscale retail marketing. The combination of Hasselblad H6D-100c, 85mm f/1.8 lens, and Rembrandt lighting guarantees high-fidelity fabric textures and realistic skin pore rendering without plastic "AI smoothing."

### Applied Example 2: Commercial Product Photography (Tech/Luxury)
*   **Prompt:** `A sleek, minimalist luxury smartwatch floating in mid-air over a dark volcanic sand landscape, neon cyan and violet accent lights reflecting on the metallic titanium bezel and sapphire glass screen, macro close-up shot, shot on Sony A7R V, 90mm macro lens, volumetric mist background, futuristic cybernetic vibe, ultra-sharp focus --ar 16:9 --style raw --stylize 300 --v 6.0`
*   **Design Intent:** Created for product advertisements. Volumetric mist combined with macro reflections creates a premium depth-of-field effect.

---

## 2. Advanced Midjourney Parameters Guide

| Parameter | Syntax | Recommended Range | Purpose |
| :--- | :--- | :--- | :--- |
| **Aspect Ratio** | `--ar <x>:<y>` | `16:9`, `4:5`, `1:1`, `9:16` | Sets the visual canvas size matching target channels (e.g., Instagram reels vs. web banners). |
| **Style Raw** | `--style raw` | N/A | Bypasses Midjourney's default aesthetic tuning to yield more natural, photographic results. |
| **Stylize** | `--stylize <n>` | `50` - `500` (Default: `100`) | Controls how strongly Midjourney applies its artistic aesthetic. Lower values = closer to prompt; Higher values = more stylized. |
| **Chaos** | `--chaos <n>` | `10` - `50` | Introduces variation in the 4-grid generation to explore highly diverse compositions. |
| **Weird** | `--weird <n>` | `0` - `1000` | Introduces eccentric and quirky qualities to the generated images. |

---

## 3. High-Performance Camera & Lighting Reference Dictionary
Use these vocabulary tokens within prompts to control camera properties and lighting setups:

### Camera Gear Tokens
*   `Hasselblad H6D-100c` (Ultra-fine details, commercial look)
*   `Sony A7R V with Sony FE 85mm f/1.4 GM` (Soft bokeh, clean portraiture)
*   `Leica M11, 35mm Summilux lens` (Street photography, classic vintage film texture)
*   `Fujifilm GFX 100S` (Medium format richness, landscape and architectural photography)

### Lighting Tokens
*   `Rembrandt Lighting` (Dramatic 45-degree light creating a small triangle of light on the shadowed cheek)
*   `Volumetric Lighting` (Light beams visible through haze or mist, creating atmospheric depth)
*   `Cinematic Rim Light` (High-contrast backlighting highlighting the outline of the subject)
*   `Golden Hour (Soft light, warm temperature)` or `Blue Hour (Deep blue tones, moody ambient light)`
