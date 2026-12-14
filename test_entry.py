#!/usr/bin/env python3
"""
Tests for Product Photo Prompt Formula entry
"""

import os
import sys
import tempfile

def test_entry():
    """Test the entry meets bounty requirements"""
    
    # Import and get the text
    sys.path.insert(0, os.path.dirname(__file__))
    import main
    
    text = main.ENTRY_TEXT
    
    # Test 1: Character count <= 780
    char_count = len(text)
    assert char_count <= 780, f"Character count {char_count} exceeds 780"
    print(f"✓ Character count: {char_count} <= 780")
    
    # Test 2: Word count < 120
    word_count = len(text.split())
    assert word_count < 120, f"Word count {word_count} exceeds 120"
    print(f"✓ Word count: {word_count} < 120")
    
    # Test 3: Contains required slot keywords
    text_lower = text.lower()
    required_keywords = {
        'lighting': ['lighting', 'light', 'softbox', 'lit'],
        'background': ['background', 'backdrop', 'surface'],
        'angle': ['angle', 'view', 'eye-level', '3/4'],
        'lens': ['lens', 'mm', 'f/'],
        'style': ['style', 'commercial', 'clean', 'sharp', 'focus']
    }
    
    for category, keywords in required_keywords.items():
        found = any(kw in text_lower for kw in keywords)
        assert found, f"Missing {category} keywords: {keywords}"
        print(f"✓ Contains {category} specification")
    
    # Test 4: Contains example marker
    example_markers = ['example', 'EXAMPLE', 'Example']
    has_example = any(marker in text for marker in example_markers)
    assert has_example, "No example section found"
    print(f"✓ Contains example section")
    
    # Test 5: Output file can be created
    with tempfile.TemporaryDirectory() as tmpdir:
        os.environ['OUTPUT_DIR'] = tmpdir
        main.main()
        output_path = os.path.join(tmpdir, 'entry.txt')
        assert os.path.exists(output_path), "Output file not created"
        with open(output_path, 'r') as f:
            content = f.read()
        assert content == text, "Output file content doesn't match"
        print(f"✓ Output file created successfully")
    
    print(f"\n✅ All tests passed!")
    print(f"   Characters: {char_count}/780")
    print(f"   Words: {word_count}/120")

if __name__ == '__main__':
    try:
        test_entry()
    except AssertionError as e:
        print(f"❌ Test failed: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)
