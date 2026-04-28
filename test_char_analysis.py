#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

from backend import GoTamilUltimateEngine
engine = GoTamilUltimateEngine()

maram_singular = '\u0bae\u0bb0\u0bae\u0bcd'  # மரம्
maram_plural_expected = '\u0bae\u0bb0\u0bbe\u0ba8\u0bcd\u0b95\u0bb3\u0bcd'  # மரங்கள்

result = engine.fix_noun_predicate(maram_singular, 'NeutPlural')

# Use sys.stdout.buffer for binary output to avoid encoding issues
output = f"Input:    {repr(maram_singular)}\n"
output += f"Expected: {repr(maram_plural_expected)}\n"
output += f"Got:      {repr(result)}\n\n"

# Check char by char
output += "Input chars:\n"
for i, c in enumerate(maram_singular):
    output += f"  [{i}] U+{ord(c):04X}\n"

output += "\nExpected chars:\n"
for i, c in enumerate(maram_plural_expected):
    output += f"  [{i}] U+{ord(c):04X}\n"

output += "\nGot chars:\n"
for i, c in enumerate(result):
    output += f"  [{i}] U+{ord(c):04X}\n"

sys.stdout.buffer.write(output.encode('utf-8'))
