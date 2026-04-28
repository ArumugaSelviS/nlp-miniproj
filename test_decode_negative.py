#!/usr/bin/env python3

# Decode the negative test result
hex_result = "e0aeb0e0aebee0ae9ce0af8d20e0aea8e0aea8e0af8de0aeb1e0aebee0ae9520e0aeb5e0aeb0e0af81e0ae95e0aebfe0aeb1e0aebee0aea9e0af8d2e"
result = bytes.fromhex(hex_result).decode('utf-8')
print(f"Result: {repr(result)}")
