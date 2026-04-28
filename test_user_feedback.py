#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test the user's specific grammar issues"""

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

print("\n" + "=" * 70)
print("USER TEST CASES FROM FEEDBACK")
print("=" * 70)

# Test 1: வாழை பழம्
print("\n[TEST 1] வாழை பழம्")
print("Expected output: வாழைப்பழம् (compound word)")
result = engine.process("வாழை பழம्")
if result:
    print(f"Output: {result['Suggestion']}")
    print(f"Reason: {result['Reason'][0] if result['Reason'] else 'N/A'}")
else:
    print("No errors found")

# Test 2: பூ நல்ல மனம் தருகிறது
print("\n[TEST 2] பூ நல்ல மனம் தருகிறது") 
print("Expected: தருகிறது (NOT தருக्क्क्क्कிறது with repeated suffixes)")
result = engine.process("பூ நல்ல மனம் தருகிறது")
if result:
    print(f"Output: {result['Suggestion']}")
    print(f"Reason: {result['Reason'][0] if isinstance(result['Reason'], list) else result['Reason']}")
else:
    print("No errors found")

# Test 3: அவை மரம्
print("\n[TEST 3] அவை மரம्")
print("Expected: அவை மரங்கள् (NOT மरमङ्कल्)")
result = engine.process("அவை மரம्")
if result:
    print(f"Output: {result['Suggestion']}")
    print(f"Reason: {result['Reason'][0] if isinstance(result['Reason'], list) else result['Reason']}")
else:
    print("No errors found")

print("\n" + "=" * 70)
