#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

test_input = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0ba9\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'

result = engine.process(test_input)
if result:
    suggestion = result['Suggestion']
    output = f"Input: {test_input}\nSuggestion: {suggestion}\n"
    sys.stdout.buffer.write(output.encode('utf-8'))
    
    # Check for mixed scripts
    has_devanagari = any(0x0900 <= ord(ch) <= 0x097F for ch in suggestion)
    has_tamil = any(0x0B80 <= ord(ch) <= 0x0BFF for ch in suggestion)
    output2 = f"Has Devanagari: {has_devanagari}\nHas Tamil: {has_tamil}\n"
    sys.stdout.buffer.write(output2.encode('utf-8'))
    
    # Show hex
    output3 = f"Suggestion hex: {suggestion.encode('utf-8').hex()}\n"
    sys.stdout.buffer.write(output3.encode('utf-8'))
else:
    sys.stdout.buffer.write(b"No error detected\n")
