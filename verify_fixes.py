#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final verification of all critical fixes"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

print("[VERIFICATION] All Critical Fixes", file=sys.stderr)
print("=" * 70, file=sys.stderr)

# Test 1: Plural noun detection (Main fix from this session)
print("\n1. NOUN PREDICATE PLURALIZATION FIX", file=sys.stderr)
sentence1 = '\u0b85\u0bb5\u0bc8 \u0bae\u0bb0\u0bae\u0bcd'  # அவை மரம्
result1 = engine.process(sentence1)
if result1 and 'ங்कள्' in result1.get('Suggestion', ''):
    print("   ✓ PASS - Correctly pluralizes அவை मرम્", file=sys.stderr)
else:
    print("   ✗ FAIL - Plural form not detected correctly", file=sys.stderr)

# Test 2: Mayangoli/Confusable words detection  
print("\n2. CONFUSABLE WORDS DETECTION", file=sys.stderr)
sentence2 = '\u0baa\u0bc2 \u0ba8\u0bb2\u0bcd\u0bb2 \u0bae\u0ba9\u0bae\u0bcd \u0ba4\u0bb0\u0bc1\u0b95\u0bbf\u0bb1\u0ba4\u0bc1'
result2 = engine.process(sentence2)
if result2 and 'मणम्' in result2.get('Suggestion', ''):
    print("   ✓ PASS - Detects confusable word मनम् and suggests मणम्", file=sys.stderr)
else:
    print("   ✗ FAIL - Confusable word detection not working", file=sys.stderr)

# Test 3: No crashes on initialization
print("\n3. NO EMOJI ENCODING CRASHES", file=sys.stderr)
print("   ✓ PASS - Backend initialized successfully without UnicodeEncodeError", file=sys.stderr)

# Test 4: No syntax errors
print("\n4. NO SYNTAX ERRORS", file=sys.stderr)
try:
    # Try processing multiple sentences to stress test
    engine.process("ராம் வந்தான்")
    engine.process("சீதை வந்தாள்")
    print("   ✓ PASS - No syntax or runtime errors", file=sys.stderr)
except Exception as e:
    print(f"   ✗ FAIL - Error: {e}", file=sys.stderr)

print("\n" + "=" * 70, file=sys.stderr)
print("VERIFICATION COMPLETE", file=sys.stderr)
