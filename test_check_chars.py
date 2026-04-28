#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

# Check what characters are used in the check
tamil_m_devanagari_virama_check = 'ம्'  # This is how it's written in source
tamil_m_tamil_virama_check = '\u0BAE\u0BCD'

print(f"String in source 'ம्':")
for i, c in enumerate(tamil_m_devanagari_virama_check):
    print(f"  [{i}] U+{ord(c):04X}")

print(f"\nString 'மTamil_virama':")
for i, c in enumerate(tamil_m_tamil_virama_check):
    print(f"  [{i}] U+{ord(c):04X}")

# The input we're testing
maram = '\u0bae\u0bb0\u0bae\u0bcd'
print(f"\nTest input 'মরम्':")
for i, c in enumerate(maram):
    print(f"  [{i}] U+{ord(c):04X}")

# Check which condition matches
print(f"\nmaram.endswith('ம्'): {maram.endswith(tamil_m_devanagari_virama_check)}")
print(f"maram.endswith(U+0BAE U+0BCD): {maram.endswith(tamil_m_tamil_virama_check)}")

# The real condition that should be checked
if maram.endswith('\u0BAE\u0BCD'):  # Tamil m + Tamil virama
    print("\nCorrect check! It's Tamil m + Tamil virama")
    result = maram[:-2] + '\u0B95\u0BB3\u0bcd'  # Remove m+virama, add kkal
    print(f"Result: {repr(result)}")
    print("Result chars:")
    for i, c in enumerate(result):
        print(f"  [{i}] U+{ord(c):04X}")
