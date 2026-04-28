#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'rb') as f:
    content = f.read()

# Find the line "word_has_um = word.text.endswith('ம्')"
# The ம् part in Tamil UTF-8 is: ம (U+0BAE = E0 AE AE) + ् (U+0BCD = E0 AF 8D)

# But we need to add detection for \u0BC1\u0BAE\u0BCD (ु + ம + ्)
# In UTF-8: U+0BC1 = E0 AF 81, U+0BAE = E0 AE AE, U+0BCD = E0 AF 8D

# Let me first just add the additional check
# Original: word.text.endswith('ம्')
# New: word.text.endswith('\u0BC1\u0BAE\u0BCD') or word.text.endswith('ம्')

# The character \u0BC1 is ு which in UTF-8 is: E0 AF 81
# The character \u0BAE is ம which in UTF-8 is: E0 AE AE  
# The character \u0BCD is ् which in UTF-8 is: E0 AF 8D

# So the pattern we're looking for in UTF-8 is:
# word.text.endswith followed by (\' then 3 two-byte UTF-8 sequences

# Let me just do a more direct replacement
with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Line 512 (index 511)
if 'word_has_um' in lines[511]:
    # Replace the line with the updated version
    old_line = lines[511]
    # Change from: word.text.endswith('ம्') or word.text.endswith('उम्')
    # To: word.text.endswith('\u0BC1\u0BAE\u0BCD') or word.text.endswith('ம्') or word.text.endswith('उम्')
    
    # Use the actual character
    tamil_um_marker = '\u0BC1\u0BAE\u0BCD'  # ु + ம + ्
    
    lines[511] = f"                word_has_um = word.text.endswith('{tamil_um_marker}') or word.text.endswith('ம्') or word.text.endswith('उम्')\n"
    print(f"✓ Updated line 512")

# Line 513 (index 512)
if 'next_is_um' in lines[512]:
    tamil_um_marker = '\u0BC1\u0BAE\u0BCD'  # ु + ம + ्
    lines[512] = f"                next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == '{tamil_um_marker}' or sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्')\n"
    print(f"✓ Updated line 513")

with open('backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Done!")
