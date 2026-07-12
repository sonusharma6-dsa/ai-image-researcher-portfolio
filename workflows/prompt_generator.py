#!/usr/bin/env python3
"""
AI Prompt Engineering Automation Script
--------------------------------------
This script automates the generation of structured, optimized prompts for different
AI models (Midjourney, Flux, and SDXL) based on a simple input subject and creative presets.
It helps researchers and prompt engineers batch-test different configurations quickly.
"""

import json
import argparse
import sys

# Creative Presets
LIGHTING_PRESETS = {
    "cinematic": "cinematic dramatic lighting, volumetric light beams, deep shadows",
    "studio": "professional studio lighting, soft key light, rim lighting, clean background",
    "golden_hour": "warm golden hour sunlight, soft long shadows, organic glow",
    "cyberpunk": "high-contrast neon glowing violet and cyan accent lights, wet surface reflections"
}

CAMERA_PRESETS = {
    "hasselblad": "shot on Hasselblad H6D-100c, 85mm lens at f/1.8, razor-sharp focus",
    "sony": "shot on Sony A7R V, 90mm macro lens, shallow depth of field",
    "leica": "shot on Leica M11, 35mm lens, vintage analog film texture, fine grain",
    "architectural": "shot on Fujifilm GFX 100S, ultra-wide lens, architectural photography style"
}

STYLE_PRESETS = {
    "fashion": "high-fashion editorial look, clean styling, elegant composition",
    "product": "minimalist commercial product design advertisement look, premium presentation",
    "sci_fi": "retro-futuristic sci-fi aesthetic, detailed technical styling",
    "flat_vector": "flat vector graphic illustration, clean shapes, solid pastel background"
}

class PromptGenerator:
    def __init__(self, subject: str):
        self.subject = subject.strip()

    def generate_midjourney(self, lighting: str, camera: str, style: str, aspect_ratio: str = "16:9") -> str:
        light = LIGHTING_PRESETS.get(lighting, lighting)
        cam = CAMERA_PRESETS.get(camera, camera)
        sty = STYLE_PRESETS.get(style, style)
        
        prompt = f"{self.subject}, {sty}, {cam}, {light}, highly detailed skin textures, micro-details --ar {aspect_ratio} --style raw --stylize 250 --v 6.0"
        return prompt

    def generate_flux(self, lighting: str, camera: str, style: str) -> str:
        light = LIGHTING_PRESETS.get(lighting, lighting)
        cam = CAMERA_PRESETS.get(camera, camera)
        sty = STYLE_PRESETS.get(style, style)
        
        # Flux prefers natural language paragraph structure
        prompt = (f"A professional high-quality photo of {self.subject.lower()}. "
                  f"The scene has a {sty.lower()} look. "
                  f"It is captured with a camera setup: {cam.lower()}. "
                  f"The lighting is characterized by {light.lower()}. "
                  f"Extremely sharp focus, rich colors, and high fidelity textures.")
        return prompt

    def generate_sdxl(self, lighting: str, camera: str, style: str) -> str:
        light = LIGHTING_PRESETS.get(lighting, lighting)
        cam = CAMERA_PRESETS.get(camera, camera)
        sty = STYLE_PRESETS.get(style, style)
        
        # SDXL uses tag salads and positive weights, followed by negative prompt structure
        positive = f"({self.subject}:1.2), {sty}, {cam}, {light}, photorealistic, 8k resolution, award-winning composition"
        negative = "ugly, deformed, noisy, low quality, cartoon, 3d render, watermark, text, signature"
        
        return f"Positive: {positive}\nNegative: {negative}"

def main():
    parser = argparse.ArgumentParser(description="Automate prompt generation for AI Image Models.")
    parser.add_argument("subject", type=str, help="The core subject of the image (e.g. 'A futuristic electric motorcycle')")
    parser.add_argument("--lighting", type=str, default="cinematic", choices=list(LIGHTING_PRESETS.keys()), help="Lighting preset")
    parser.add_argument("--camera", type=str, default="hasselblad", choices=list(CAMERA_PRESETS.keys()), help="Camera gear preset")
    parser.add_argument("--style", type=str, default="product", choices=list(STYLE_PRESETS.keys()), help="Aesthetic style preset")
    parser.add_argument("--ar", type=str, default="16:9", help="Aspect ratio for Midjourney")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")

    args = parser.parse_args()

    generator = PromptGenerator(args.subject)
    
    mj = generator.generate_midjourney(args.lighting, args.camera, args.style, args.ar)
    flux = generator.generate_flux(args.lighting, args.camera, args.style)
    sdxl = generator.generate_sdxl(args.lighting, args.camera, args.style)

    if args.json:
        output = {
            "subject": args.subject,
            "presets": {
                "lighting": args.lighting,
                "camera": args.camera,
                "style": args.style
            },
            "models": {
                "midjourney_v6": mj,
                "flux_1": flux,
                "sdxl_1_0": sdxl
            }
        }
        print(json.dumps(output, indent=2))
    else:
        print("=" * 60)
        print(f"PROMPT AUTOMATION FOR SUBJECT: '{args.subject.upper()}'")
        print("=" * 60)
        print(f"\n[MIDJOURNEY v6 PROMPT]\n{mj}")
        print(f"\n[FLUX.1 PROMPT]\n{flux}")
        print(f"\n[SDXL 1.0 PROMPT SYSTEM]\n{sdxl}")
        print("=" * 60)

if __name__ == "__main__":
    main()
