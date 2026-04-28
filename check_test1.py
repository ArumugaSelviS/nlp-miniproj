#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

# Read the test from simple_test.py
with open('simple_test.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the test1 line
import re
match = re.search(r"test1 = '([^']+)'", content)
if match:
    test1_str = match.group(1)
    print(f"Test1 string: {test1_str!r}")
    print(f"\nCharacter codes:")
    for i, c in enumerate(test1_str):
        print(f"{i}: {c!r} -> U+{ord(c):04X}")
