#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and remove duplicate lines
# Looking for the duplicate "um_subjects = []" and "for i, word in enumerate(sent.words):"
new_lines = []
skip_next = False
for i, line in enumerate(lines):
    if skip_next:
        skip_next = False
        continue
    
    # Check for duplicate lines (lines 510-511 based on earlier output)
    if i >= 509 and i <= 511:  # Lines around 510-511
        if line.strip() == "um_subjects = []" and i < len(lines) - 1 and lines[i+1].strip() == "for i, word in enumerate(sent.words):":
            # This is the first occurrence, keep it
            new_lines.append(line)
            new_lines.append(lines[i+1])  # Add the for loop
            skip_next = True
            i += 1
            continue
    
    new_lines.append(line)

# Now write a corrected version
with open('backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the problematic section and fix it
# Replace the duplicate for loop
old_section = '''            # --- Rule 7 Complex Subject Detection (Dual subjects with उम्/उम्) ---
            um_subjects = []
            for i, word in enumerate(sent.words):
            um_subjects = []
            for i, word in enumerate(sent.words):'''

new_section = '''            # --- Rule 7 Complex Subject Detection (Dual subjects with उम्/उम्) ---
            um_subjects = []
            for i, word in enumerate(sent.words):'''

if old_section in content:
    content = content.replace(old_section, new_section)
    print("✓ Removed duplicate lines")

with open('backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed backend.py!")
