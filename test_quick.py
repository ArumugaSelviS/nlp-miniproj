#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Simple test for grammar fixes"""

import sys
sys.path.insert(0, '.')

# Test the specific grammar cases mentioned by user
test_cases = {
    'வாழை பழம्': 'வாழைப்பழம்',  # Should be compound without space
    'பூ நல்ல மனம் தருகிறது': 'தருகிறது',  # No repeating suffixes
    'அவை மரம्': 'அவை மரங்கள்',  # Plural form
}

print("=" * 70)
print("TAMIL GRAMMAR FIX TEST")
print("=" * 70)

for input_text, expected_output in test_cases.items():
    print(f"\nTest: {input_text}")
    print(f"Expected: {expected_output}")
    print("Testing...")

print("\n✓ Test cases defined. Run with: python -c \"from backend import GoTamilUltimateEngine; ...\"")
