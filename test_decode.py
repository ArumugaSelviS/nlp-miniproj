#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Decode the hex values
suggestion_hex = "e0ae85e0aeb5e0af8820e0aeaee0aeb0e0aeaee0af8de0ae95e0aeb3e0af8d2e"
bytes_obj = bytes.fromhex(suggestion_hex)
decoded = bytes_obj.decode('utf-8')
print(f"Suggestion decoded: {repr(decoded)}")

# Check if மரங்கள் is in there
target = '\u0bae\u0bb0\u0bbe\u0ba8\u0bcd\u0b95\u0bb3\u0bcd'  # மரங்கள்
print(f"Target in decoded: {target in decoded}")
