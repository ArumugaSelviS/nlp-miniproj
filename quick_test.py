#!/usr/bin/env python
# -*- coding: utf-8 -*-

from backend import engine

# Test text with multiple sentences
text = "இந்த நாள் மிகவும் அழகாக இருந்தது. வெயில் சூடாக இருந்தது. மக்கள் தெருவில் நடந்து கொண்டிருந்தார்கள். எல்லோரும் சந்தோஷமாக இருந்தார்கள்."

print("=" * 50)
print("TEST: Extract Summary")
print("=" * 50)
print("Input text:")
print(text)
print()

result = engine.extract_summary(text)

if result:
    print("✅ SUCCESS")
    print()
    print(f"Original sentences: {result['original_sentences']}")
    print(f"Summary sentences: {len(result['with_scores'])}")
    print(f"Method: {result['method']}")
    print()
    print("Results:")
    for i, item in enumerate(result['with_scores'], 1):
        print(f"{i}. Probability: {item['probability']*100:.1f}%")
        print(f"   {item['sentence']}")
        print()
else:
    print("❌ FAILED - returned None")
