#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test with PURE Tamil only"""

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

tests = [
    ("அவை மரம்", "அவை மரங்கள்", "Noun predicate agreement"),
    ("எட்டு பசு புல் மேய்கிறது", "எட்டு பசுக்கள் புல் மேய்கின்றன", "Number agreement with noun and verb"),
    ("ராமு சீதையை பார்த்தான். அவள் சிரித்தான்", "அவள் சிரித்தாள்", "Multi-sentence gender agreement"),
    ("ராமும் சீதையும் வந்தான்", "ராமும் சீதையும் வந்தார்கள்", "Multi-subject agreement"),
]

for input_text, expected_part, description in tests:
    print(f"\n{'='*70}")
    print(f"TEST: {description}")
    print(f"{'='*70}")
    print(f"Input:    {input_text}")
    print(f"Expected: {expected_part}")
    
    result = engine.process(input_text)
    if result:
        print(f"Output:   {result['Suggestion']}")
        print(f"Reason:   {result['Reason'][0] if result['Reason'] else 'N/A'}")
    else:
        print(f"Output:   No errors found")
