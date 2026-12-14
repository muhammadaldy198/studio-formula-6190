# studio-formula-6190

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/muhammadaldy198/studio-formula-6190/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard) [![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/muhammadaldy198/studio-formula-6190/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable AI image prompt formula for professional product photography with locked photographic decisions and simple fill-in slots.

## The Formula

> FORMULA: [PRODUCT: your item] [COLOR/MATERIAL: surface], white backdrop, softbox 45° left+fill right, eye-level 3/4 view, 85mm f/8, commercial sharp focus, soft shadow, --ar 1:1, --no hands text blur distortion
>
> EXAMPLE - Wireless earbuds case: matte black soft-touch plastic with metal logo, white backdrop, softbox 45° left+fill right, eye-level 3/4 showing ports, 85mm f/8, commercial sharp focus, soft shadow, --ar 1:1, --no hands text blur distortion

## Process

This formula locks every photographic decision into fill-in slots:
- **Product & Material**: [PRODUCT] [COLOR/MATERIAL] - describe your item and surface finish
- **Background**: white backdrop (seamless studio standard)
- **Lighting**: softbox 45° left+fill right (professional 2-light setup with natural shadows)
- **Camera Angle**: eye-level 3/4 view (classic product presentation angle)
- **Lens**: 85mm f/8 (commercial product photography standard for sharpness)
- **Style**: commercial sharp focus, soft shadow (clean professional aesthetic)
- **Format**: 1:1 aspect ratio
- **Exclusions**: no hands, text, blur, distortion

Simply swap [PRODUCT] and [COLOR/MATERIAL] to generate consistent professional product shots. All technical decisions are pre-locked for immediate use.

## Running

```bash
python3 main.py
```

Outputs the formula and example to `/output/entry.txt` and prints to stdout.

## Testing

```bash
python3 test_entry.py
```

Validates:
- Character count ≤ 780
- Word count < 120
- Contains all required photographic specifications (lighting, background, angle, lens, style)
- Contains example section
- Output file generation

## License

MIT License - Copyright 2026
