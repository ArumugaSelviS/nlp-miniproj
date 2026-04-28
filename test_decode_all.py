#!/usr/bin/env python3

# Decode the results
tense_hex = 'e0aea8e0af87e0aeb1e0af8de0aeb1e0af8120e0aeb5e0aea8e0af8de0aea4e0aebee0aea9e0af8d2e'
multi_hex = 'e0aeb0e0aebee0aeaee0af81e0aeaee0af8d20e0ae9ae0af80e0aea4e0af88e0aea9e0af81e0aeaee0aea4e0af8de0aea4e0aebfe0ae95e0af8de0ae95e0af8120e0aeb5e0aea8e0af8de0aea4e0aebee0aea9e0af8d2e'

tense_result = bytes.fromhex(tense_hex).decode('utf-8')
multi_result = bytes.fromhex(multi_hex).decode('utf-8')

print("Tense Consistency Result:")
print(f"  {repr(tense_result)}")

print("\nMulti-Subject Agreement Result:")
print(f"  {repr(multi_result)}")
