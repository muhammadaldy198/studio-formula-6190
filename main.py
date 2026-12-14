#!/usr/bin/env python3
"""
Product Photo Prompt Formula Generator
Generates a reusable AI image prompt template for product photography
"""

import os

# The formula + example output
ENTRY_TEXT = """FORMULA: [PRODUCT: your item] [COLOR/MATERIAL: surface], white backdrop, softbox 45° left+fill right, eye-level 3/4 view, 85mm f/8, commercial sharp focus, soft shadow, --ar 1:1, --no hands text blur distortion

EXAMPLE - Wireless earbuds case: matte black soft-touch plastic with metal logo, white backdrop, softbox 45° left+fill right, eye-level 3/4 showing ports, 85mm f/8, commercial sharp focus, soft shadow, --ar 1:1, --no hands text blur distortion"""

def main():
    """Write the entry text to output directory"""
    output_dir = os.environ.get('OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, 'entry.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT)
    
    print(ENTRY_TEXT)
    print(f"\n✓ Written to {output_path}")
    print(f"✓ Characters: {len(ENTRY_TEXT)}")
    print(f"✓ Words: {len(ENTRY_TEXT.split())}")

if __name__ == '__main__':
    main()
