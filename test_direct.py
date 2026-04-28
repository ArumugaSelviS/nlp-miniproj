#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test 1: Multi-subject "Raamum Seedhaiyum vandhaan"
test1 = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0baf\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'
result1 = engine.process(test1)
print(f'Test 1 input: {test1}')
if result1:
    print(f'Test 1 output: {result1.get("Suggestion", "?")}')
    print(f'Expected: ராமும் சீதையும் வந்தார्कள्')
else:
    print('Test 1: No result')

print()

# Test 2: "Raguvum Rajavum vandhaan"
test2 = '\u0bb0\u0b95\u0bc1\u0bb5\u0bc1\u0bae\u0bcd \u0b87\u0bb0\u0bbe\u0b9c\u0bb5\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'
result2 = engine.process(test2)
print(f'Test 2 input: {test2}')
if result2:
    print(f'Test 2 output: {result2.get("Suggestion", "?")}')
    print(f'Expected: रकुवुम् इराजवुम् वंधार्कल्')
else:
    print('Test 2: No result')

print()

# Test 3: Number agreement - "Ettu paasu pul meykkirathu"
test3 = '\u0b8e\u0b9f\u0bcd\u0b9f\u0bc1 \u0baa\u0b9a\u0bc1 \u0baa\u0bc1\u0bb2\u0bcd \u0bae\u0bc7\u0bb1\u0bcd\u0b95\u0bbf\u0bb1\u0ba4\u0bc1'
result3 = engine.process(test3)
print(f'Test 3 input: {test3}')
if result3:
    print(f'Test 3 output: {result3.get("Suggestion", "?")}')
    print(f'Expected: எட்டு பசுக்கள் புல் மேய்கின்றன')
else:
    print('Test 3: No result')

print()

# Test 4: Dative case - "Naan oor senren"
test4 = '\u0ba8\u0bbe\u0ba9\u0bcd \u0b8a\u0bb0\u0bcd \u0b9a\u0bc6\u0ba9\u0bcd\u0bb1\u0bc7\u0ba9\u0bcd'
result4 = engine.process(test4)
print(f'Test 4 input: {test4}')
if result4:
    print(f'Test 4 output: {result4.get("Suggestion", "?")}')
    print(f'Expected: நான் ஊருக்குச் சென்றேன्')
else:
    print('Test 4: No result')
