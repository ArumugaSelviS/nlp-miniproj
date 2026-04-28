#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from backend import GoTamilUltimateEngine

print("=" * 60)
print("Testing Tamil Grammar Checker - All 4 Rules")
print("=" * 60)

gc = GoTamilUltimateEngine()

tests = [
    ("ராமும் சீதையும் வந்தான்", "Multi-subject agreement"),
    ("ரகுவும் இராஜவும் வந்தான்", "Multi-subject (different names)"),
    ("எட்டு பசு புல் மேற்கிறது", "Numerical plural"),
    ("ஊரு அனுப்பும் போது", "Dative case")
]

for text, description in tests:
    print(f"\nTest: {description}")
    print(f"  Input:      {text}")
    result = gc.process(text)
    suggestion = result.get('Suggestion', 'No correction')
    print(f"  Suggestion: {suggestion}")
    if result.get('Reason'):
        print(f"  Reason:     {result['Reason']}")

print("\n" + "=" * 60)
