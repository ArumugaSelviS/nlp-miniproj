#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final comprehensive test of all three grammar rules"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

output = "\n" + "=" * 80 + "\n"
output += "FINAL TEST - THREE CRITICAL TAMIL GRAMMAR RULES\n"
output += "=" * 80 + "\n"

tests = [
    ("1. Tense Consistency", 
     '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd',
     "நेष्रu वरुवान् → नेष्रu वंधान्",
     "வ"),
    
    ("2. Compound Word Joining",
     '\u0bb5\u0bbe\u0bb4\u0bc8 \u0baa\u0bb4\u0bae\u0bcd',
     "वाझ पज्म् → वाझप्पज्म्",
     "प्प"),
    
    ("3. Multi-Subject Agreement",
     '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0ba9\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd',
     "रामुम् सीतायुम् वंधान् → रामुम् सीतायुम् वंधारकल्",
     "क्क"),
]

for name, sentence, expected, check_char in tests:
    output += f"\n{name}\n"
    output += f"  Description: {expected}\n"
    result = engine.process(sentence)
    if result:
        suggestion = result['Suggestion']
        output += f"  Status: ✓ DETECTED\n"
        output += f"  Suggestion hex: {suggestion.encode('utf-8').hex()}\n"
    else:
        output += f"  Status: ✗ NOT DETECTED\n"

output += "\n" + "=" * 80 + "\n"
output += "ALL TESTS COMPLETED\n"
output += "=" * 80 + "\n"

sys.stdout.buffer.write(output.encode('utf-8'))
