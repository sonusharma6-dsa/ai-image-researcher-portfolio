# Commercial Platforms & Specialized AI Tools Prompting
This guide outlines prompt engineering guidelines for commercial AI image platforms: **Ideogram 2.0**, **Leonardo AI**, **Adobe Firefly**, and **DALL-E 3 (ChatGPT)**.

---

## 1. Ideogram 2.0 (Typography & Graphic Design)
Ideogram 2.0 excels at rendering precise text, layout design, and vector assets. It is highly suited for poster design, logos, and advertising creatives.

### Applied Example: Event Poster Design
*   **Prompt:** `A vintage-inspired travel poster for "MARS EXPLORATION CO.". The poster features a clean vector illustration of a retro-futuristic rocket ship launching from red sand towards a large glowing moon in a dark starry sky. Bold typography at the top reads "JOIN THE MISSION" in an Art Deco font. At the bottom, clean text reads "DAILY FLIGHTS | DEPARTING 2050". Harmonious color palette of terracotta red, cream white, and navy blue, flat vector design, screen-print texture.`
*   **Best Parameters:** Style: `Design` or `Poster`, Aspect Ratio: `9:16`, Text rendering: Enabled.

---

## 2. Leonardo AI (Custom Finetuned Models & Presets)
Leonardo AI is famous for its custom finetuned models (e.g., *Leonardo Diffusion XL*, *Vision XL*) and its rendering engine *Alchemy*.

### Prompting Strategy: Preset Steerage
*   **Prompt:** `A detailed cinematic shot of a futuristic concept hypercar parked inside a concrete brutalist showroom, warm neon orange highlights reflecting on the glossy carbon-fiber body panels, floor-to-ceiling windows showing a rainy cyberpunk city skyline, dramatic shadows, volumetric lighting, photorealistic industrial design --ar 16:9`
*   **Recommended Settings:**
    *   **Model:** `Leonardo Vision XL` (excellent for realism and product designs)
    *   **Preset (Alchemy):** `Cinematic` or `Product Design`
    *   **Contrast:** `High` (adds depth and contrast in metallic reflections)
    *   **Prompt Guidance (CFG):** `7.0` (standard for balancing prompt adherence and image quality)

---

## 3. Adobe Firefly (Commercial Safety & Vector Integration)
Adobe Firefly is built for graphic designers who need copyright-safe assets that integrate smoothly with Illustrator and Photoshop. It is excellent for generating flat graphics, patterns, and isolated objects.

### Applied Example: Seamless Vector Pattern (Illustrator Ready)
*   **Prompt:** `A seamless vector pattern of tropical monstera leaves and hibiscus flowers, flat design, clean shapes, vibrant pastel colors (coral, soft teal, light yellow), isolated on a solid white background, high-contrast, commercial graphic design style.`
*   **Firefly Presets:** Style: `Graphic`, Effects: `Flat Design`, Exclude: `shading, shadows, realistic gradients`.

---

## 4. DALL-E 3 (ChatGPT - Visual Storytelling & Rapid Ideation)
DALL-E 3 is highly descriptive and converts simple commands into rich narratives. To get the best out of DALL-E 3 without letting the system rewrite your prompt into a generic style, use the following bypass instruction:

### Bypass & Steerage Technique:
*   **Prompt:** `Create a high-resolution, professional studio photograph of a ceramic mug filled with hot dark coffee on a wooden desk. Rising steam, minimalist composition, shallow depth of field. I want you to use this exact prompt description as the image prompt without adding any extra details, embellishments, or descriptive adjectives.`
*   **Why this works:** Prevents ChatGPT from expanding your prompt and adding generic "AI look" modifiers (like "perfect reflection," "magical sparkles").
