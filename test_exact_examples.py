#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test the exact examples from the user"""

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

print("\n" + "="*80)
print("TEST 1: அவை மரம் -> Expected: அவை மரங்கள்")
print("="*80)
result = engine.process("அவை மரம்")
if result:
    print(f"Original: {result['Original']}")
    print(f"Suggestion: {result['Suggestion']}")
    print(f"Reason: {result['Reason']}")
else:
    print("No errors found")

print("\n" + "="*80)
print("TEST 2: எட்டு பசு புல் மேய்கிறது -> Expected: எட்டு பசுக்கள் புல் மேய்கின்றன")
print("="*80)
result = engine.process("எட்டு பசு புல் மேய்கிறது")
if result:
    print(f"Original: {result['Original']}")
    print(f"Suggestion: {result['Suggestion']}")
    print(f"Reason: {result['Reason']}")
else:
    print("No errors found")

print("\n" + "="*80)
print("TEST 3: ராமு சீதையை பார்த்தான். அவள் சிரித்தான் -> Expected: அவள் சிரித்தாள்")
print("="*80)
result = engine.process("ராமு சீதையை பார்த்தான். அவள் சிரித்தான்")
if result:
    print(f"Original: {result['Original']}")
    print(f"Suggestion: {result['Suggestion']}")
    print(f"Reason: {result['Reason']}")
else:
    print("No errors found")

print("\n" + "="*80)
print("TEST 4: ராமும் சீதையும் வந்தான் -> Expected: ராமும் சீதையும் வந்தார்கள்")
print("="*80)
result = engine.process("ராமும் சீதையும் வந்தான்")
if result:
    print(f"Original: {result['Original']}")
    print(f"Suggestion: {result['Suggestion']}")
    print(f"Reason: {result['Reason']}")
else:
    print("No errors found")
