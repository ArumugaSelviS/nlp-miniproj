#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test 1: Multi-subject
test1 = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0baf\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'
result1 = engine.process(test1)
print(f'Test 1: {test1}')
if result1:
    print(f'  Output: {result1["Suggestion"]}')
    print(f'  Reason: {result1["Reason"][:70]}...')
else:
    print('  No result')

print()

# Test 2: Another multi-subject
test2 = '\u0bb0\u0b95\u0bc1\u0bb5\u0bc1\u0bae\u0bcd \u0b87\u0bb0\u0bbe\u0b9c\u0bb5\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'
result2 = engine.process(test2)
print(f'Test 2: {test2}')
if result2:
    print(f'  Output: {result2["Suggestion"]}')
    print(f'  Reason: {result2["Reason"][:70]}...')
else:
    print('  No result')

print()

# Test 3: Number agreement
test3 = '\u0b8e\u0b9f\u0bcd\u0b9f\u0bc1 \u0baa\u0b9a\u0bc1 \u0baa\u0bc1\u0bb2\u0bcd \u0bae\u0bc7\u0bb1\u0bcd\u0b95\u0bbf\u0bb1\u0ba4\u0bc1'
result3 = engine.process(test3)
print(f'Test 3: {test3}')
if result3:
    print(f'  Output: {result3["Suggestion"]}')
    print(f'  Reason: {result3["Reason"][:70]}...')
else:
    print('  No result')

print()

# Test 4: Dative case
test4 = '\u0ba8\u0bbe\u0ba9\u0bcd \u0b8a\u0bb0\u0bcd \u0b9a\u0bc6\u0ba9\u0bcd\u0bb1\u0bc7\u0ba9\u0bcd'
result4 = engine.process(test4)
print(f'Test 4: {test4}')
if result4:
    print(f'  Output: {result4["Suggestion"]}')
    print(f'  Reason: {result4["Reason"][:70]}...')
else:
    print('  No result')
