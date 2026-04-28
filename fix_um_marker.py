#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Read backend.py
with open('backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the um marker checks
# Line 512: word_has_um = word.text.endswith('ம्') or word.text.endswith('उम्')
# Should become: word_has_um = word.text.endswith('\u0BC1\u0BAE\u0BCD') or word.text.endswith('उम्') or word.text.endswith('ம्')

# Replace line 512
old_512 = "word_has_um = word.text.endswith('ம्') or word.text.endswith('उम्')"
new_512 = "word_has_um = word.text.endswith('\\u0BC1\\u0BAE\\u0BCD') or word.text.endswith('उम्') or word.text.endswith('ம्')"

if old_512 in content:
    content = content.replace(old_512, new_512)
    print(f"✓ Fixed line 512: word_has_um")
else:
    print(f"✗ Could not find line 512")

# Replace line 513
old_513 = "next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्')"
new_513 = "next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == '\\u0BC1\\u0BAE\\u0BCD' or sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्')"

if old_513 in content:
    content = content.replace(old_513, new_513)
    print(f"✓ Fixed line 513: next_is_um")
else:
    print(f"✗ Could not find line 513")

# Write back
with open('backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
