# AI Visual Design & Composition Research Case Study
This document showcases research methodologies used to conceptualize, define, and execute AI-generated visual content for marketing campaigns, advertisements, and digital assets. It details design trends, composition principles, and tool-benchmarking matrices.

---

## 1. Core Visual Design Trends (2026)
Before generating assets, we analyze contemporary design aesthetics to align visuals with modern audience preferences.

### A. Glassmorphism & High-Tech Minimalist
*   **Aesthetic Description:** Transparent, frosted-glass textures, bright pastel gradients, soft ambient backlighting, and floating UI cards.
*   **Use Cases:** Software landing pages, SaaS ads, fintech promotions.
*   **Color Palette:**
    *   Primary: `#FF007A` (Neon Pink)
    *   Secondary: `#7B2CBF` (Electric Purple)
    *   Background: `#0A0E1A` (Deep Slate Blue)
    *   Accent: `#00F5D4` (Teal Glow)
*   **Composition:** Central asymmetrical balance with high depth-of-field blur.

### B. Brutalist Neo-Retro
*   **Aesthetic Description:** Flat shadows, high contrast, raw textures, bold typography, mismatched frames, and vintage halftone printing patterns.
*   **Use Cases:** Streetwear branding, event posters, social media banners.
*   **Color Palette:**
    *   Primary: `#FF5733` (Terracotta)
    *   Secondary: `#FDFEFE` (Cream)
    *   Accent: `#1B263B` (Raw Indigo)
*   **Composition:** Dutch angles, geometric grid layouts, high saturation.

---

## 2. Advanced Composition & Lighting Principles
To guide AI image generators toward high-quality layouts, we inject classic photography and painting composition methods into the prompts.

```
       RULE OF THIRDS                DYNAMIC DIAGONAL
     +-----+-----+-----+           +-----------------+
     |     |     |     |           | \             / |
     |  o  |     |  o  |           |   \         /   |
     +-----+-----+-----+           |     \     /     |
     |     |     |     |           |       \ /       |
     +-----+-----+-----+           |       / \       |
     |  o  |     |  o  |           |     /     \     |
     |     |     |     |           |   /         \   |
     +-----+-----+-----+           | /             \ |
    (Focus points marked 'o')     (Diagonals guide the eye)
```

### Composition Methods:
1.  **Rule of Thirds:** Placing critical subjects at the intersections of a 3x3 grid (uses prompt terms: *off-center composition, asymmetrical balance, wide shot*).
2.  **Dynamic Diagonal:** Drawing lines from corners to guide the viewer’s eye (uses prompt terms: *diagonal leading lines, low-angle shot, perspective lines*).
3.  **Rembrandt Lighting:** Single side light source creating a small triangle of light on the shadow side of the face (uses prompt terms: *Rembrandt lighting, high-contrast shadows, chiaroscuro*).
4.  **Volumetric Lighting:** Light passing through particles like dust or fog (uses prompt terms: *god rays, volumetric light, misty atmosphere*).

---

## 3. AI Image Generation Models Benchmark
We select models based on project objectives to optimize turnaround time and image quality:

| Model | Strong Suits | Weaknesses | Best Use Cases |
| :--- | :--- | :--- | :--- |
| **Flux.1 (Dev/Pro)** | Text rendering, prompt adherence, realistic hands | High GPU compute cost, large file size | Typography design, UI mockups, posters |
| **Midjourney v6** | Hyperrealistic skin textures, cinematic lighting | Poor exact text rendering | Fashion campaigns, cinematic advertisements |
| **SDXL (Custom)** | Fully customizable (LoRAs, ControlNets) | Out-of-box face and text distortions | Custom brand models, localized character assets |
| **Ideogram 2.0** | Perfect text layout, flat vectors, logos | Poor organic textures (like hair, water) | Logos, marketing flyers, text-heavy graphics |
```
