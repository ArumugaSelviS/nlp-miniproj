#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test all three rules"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

tests = [
    ("Tense Consistency", '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd'),
    ("Multi-Subject Agreement", '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0ba9\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'),
    ("Compound Joining", '\u0bb5\u0bbe\u0bb4\u0bc8 \u0baa\u0bb4\u0bae\u0bcd'),
]

output = ""
for name, sentence in tests:
    result = engine.process(sentence)
    output += f"\n{name}:\n"
    if result:
        output += f"  Detected: YES\n"
        output += f"  Suggestion hex: {result['Suggestion'].encode('utf-8').hex()}\n"
    else:
        output += f"  Detected: NO\n"

sys.stdout.buffer.write(output.encode('utf-8'))
