#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprehensive test of all grammar fixes"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

def hex_output(text):
    """Convert text to hex for binary output"""
    return text.encode('utf-8').hex() if isinstance(text, str) else text

output = "\n" + "=" * 70 + "\n"
output += "COMPREHENSIVE GRAMMAR TESTS\n"
output += "=" * 70 + "\n"

# Test 2: Confusable words (Mayangoli)
output += "\n[RULE 3: Confusable Words - MAYANGOLI]\n"
output += "Input: பூ நல్ல மனም் தरుकిறುთ\n"
sentence = '\u0baa\u0bc2 \u0ba8\u0bb2\u0bcd\u0bb2 \u0bae\u0ba9\u0bae\u0bcd \u0ba4\u0bb0\u0bc1\u0b95\u0bbf\u0bb1\u0ba4\u0bc1'
result = engine.process(sentence)
if result:
    output += f"✓ ERROR DETECTED\n"
    output += f"  Suggestion hex: {hex_output(result['Suggestion'])}\n"
else:
    output += "✗ NO ERROR FOUND\n"

# Test 3: Noun Predicate Agreement
output += "\n[RULE 11: Noun Predicate Agreement - PLURAL NOUN]\n"
output += "Input: అవ్ఞ్ మरम્\n"
sentence = '\u0b85\u0bb5\u0bc8 \u0bae\u0bb0\u0bae\u0bcd'
result = engine.process(sentence)
if result:
    output += f"✓ ERROR DETECTED\n"
    output += f"  Suggestion hex: {hex_output(result['Suggestion'])}\n"
else:
    output += "✗ NO ERROR FOUND\n"

# Test 4: Simple correct sentence - should not trigger errors
output += "\n[NEGATIVE TEST: Correct Sentence]\n"
output += "Input: ராज் நன्றாக வாழ்கிறான्\n"
sentence = '\u0bb0\u0bbe\u0b9c\u0bcd \u0ba8\u0ba8\u0bcd\u0bb1\u0bbe\u0b95 \u0bb5\u0bbe\u0bb4\u0bcd\u0b95\u0bbf\u0bb1\u0bbe\u0ba9\u0bcd'
result = engine.process(sentence)
if result:
    output += f"✗ ERROR DETECTED (should be none)\n"
    output += f"  Suggestion hex: {hex_output(result['Suggestion'])}\n"
else:
    output += "✓ NO ERROR FOUND (CORRECT)\n"

output += "\n" + "=" * 70 + "\n"
output += "END OF TESTS\n"
output += "=" * 70 + "\n"

sys.stdout.buffer.write(output.encode('utf-8'))
