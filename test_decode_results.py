#!/usr/bin/env python3

# Decode Test 2
hex2 = "e0aeaae0af8220e0aea8e0aeb2e0af8de0aeb220e0aeaee0aea3e0aeaee0af8d20e0aea4e0aeb0e0af81e0ae95e0aebfe0aeb1e0aea4e0af812e"
result2 = bytes.fromhex(hex2).decode('utf-8')
print(f"Test 2 suggestion: {repr(result2)}")

# Decode Test 3
hex3 = "e0ae85e0aeb5e0af8820e0aeaee0aeb0e0ae99e0af8de0ae95e0aeb3e0af8d2e"
result3 = bytes.fromhex(hex3).decode('utf-8')
print(f"Test 3 suggestion: {repr(result3)}")
