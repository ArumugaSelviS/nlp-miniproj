#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Read backend.py
with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find lines 512 and 513 (0-indexed: 511 and 512)
print(f"Line 512: {repr(lines[511])}")
print(f"Line 513: {repr(lines[512])}")

# The current content uses ம् which is (U+0BAE, U+0BCD) = ம + ्
# We need to change it to ु + ம + ् which is (\u0BC1, \u0BAE, \u0BCD)

# Also need to handle வந்தான् which ends with (U+0BBE, U+0BA9, U+0BCD) = ா + न + ्
# Change from checking endswith('ம्') to endswith('\u0BC1\u0BAE\u0BCD')

if "word_has_um = word.text.endswith('ம्') or word.text.endswith('उम्')" in lines[511]:
    lines[511] = "                word_has_um = word.text.endswith('\\u0BC1\\u0BAE\\u0BCD') or word.text.endswith('उम्') or word.text.endswith('ம्')\n"
    print("✓ Fixed line 512")
elif "endswith('ம्')" in lines[511]:
    print(f"⚠ Line 512 contains ম् but in a different format:")
    print(f"  {repr(lines[511])}")
    # Try to manually fix
    lines[511] = lines[511].replace("word.text.endswith(' म्')", "word.text.endswith('\\u0BC1\\u0BAE\\u0BCD')")
    lines[511] = lines[511].replace("word.text.endswith('उम्')", "word.text.endswith('\\u0BC1\\u0BAE\\u0BCD') or word.text.endswith('उम्') or word.text.endswith('म्')")
    print(f"  Fixed to: {repr(lines[511])}")

if "next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्')" in lines[512]:
    lines[512] = "                next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == '\\u0BC1\\u0BAE\\u0BCD' or sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्')\n"
    print("✓ Fixed line 513")
elif "next_is_um" in lines[512]:
    print(f"⚠ Line 513 contains next_is_um but in a different format:")
    print(f"  {repr(lines[512])}")

# Write back
with open('backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("\nDone!")
print(f"\nNew Line 512: {repr(lines[511])}")
print(f"New Line 513: {repr(lines[512])}")
