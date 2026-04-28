#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Remove duplicate lines 510-511
# Looking for:
# Line 510: "            um_subjects = []"  
# Line 511: "            for i, word in enumerate(sent.words):"

# Find and remove the first occurrence of these two lines (keeping the second)
found_first = False
i = 0
while i < len(lines):
    if (lines[i].strip() == "um_subjects = []" and 
        i + 1 < len(lines) and 
        lines[i + 1].strip().startswith("for i, word in enumerate(sent.words)") and
        i > 500):  # Make sure we're in the right location
        
        if not found_first:
            # Remove lines i and i+1
            print(f"Removing duplicate lines at {i+1}-{i+2}")
            del lines[i:i+2]
            found_first = True
            # Don't increment i, check this position again
        else:
            # This is the second occurrence, keep it
            i += 1
    else:
        i += 1

with open('backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Done!")
