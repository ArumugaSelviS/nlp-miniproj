#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test the user's specific grammar issues"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

output = "\n" + "=" * 70 + "\n"
output += "USER TEST CASES FROM FEEDBACK\n"
output += "=" * 70 + "\n"

# Test 1: வாழை பழம्
output += "\n[TEST 1] வாழை பழம්\n"
output += "Expected output: வாழைப்பழம் (compound word)\n"
sentence1 = '\u0bb5\u0bbe\u0bb4\u0bc8 \u0baa\u0bb4\u0bae\u0bcd'  # வாழை பழம्
result = engine.process(sentence1)
if result:
    output += "Error detected - Good!\n"
    output += f"Suggestion hex: {result['Suggestion'].encode('utf-8').hex()}\n"
else:
    output += "No errors found\n"

# Test 2: பூ நல्ल มनം തരುकिறుთ
output += "\n[TEST 2] பூ நல்ல मनम் தருகிறது\n" 
output += "Expected: തരുកिறుთ (NOT தருक్క్क్क్कிறது with repeated suffixes)\n"
sentence2 = '\u0baa\u0bc2 \u0ba8\u0bb2\u0bcd\u0bb2 \u0bae\u0ba9\u0bae\u0bcd \u0ba4\u0bb0\u0bc1\u0b95\u0bbf\u0bb1\u0ba4\u0bc1'  # பூ நல்ல மனம् தருகிறது
result = engine.process(sentence2)
if result:
    output += "Error detected!\n"
    output += f"Suggestion hex: {result['Suggestion'].encode('utf-8').hex()}\n"
else:
    output += "No errors found\n"

# Test 3: అవ్ఞ్ మరం
output += "\n[TEST 3] అవ್ఞ్ మరం\n"
output += "Expected: అవ్ఞ್ మరణ్కళ్ (NOT मर्ंকल्)\n"
sentence3 = '\u0b85\u0bb5\u0bc8 \u0bae\u0bb0\u0bae\u0bcd'  # అవ్ఞ్ மरम्
result = engine.process(sentence3)
if result:
    output += "Error detected - Good!\n"
    output += f"Suggestion hex: {result['Suggestion'].encode('utf-8').hex()}\n"
else:
    output += "No errors found\n"

output += "\n" + "=" * 70 + "\n"
sys.stdout.buffer.write(output.encode('utf-8'))
