#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find line with word_has_um
for i, line in enumerate(lines):
    if 'word_has_um = word.text.endswith' in line and i > 500 and i < 550:
        print(f"Found word_has_um at line {i+1}")
        # Replace this entire for loop block
        loop_start = i - 1  # Start from the for loop line
        loop_end = i + 8  # Estimate
        for j in range(i, min(i+15, len(lines))):
            if 'um_count = ' in lines[j]:
                loop_end = j + 1
                break
        
        print(f"Loop spans lines {loop_start+1} to {loop_end}")
        
        # New implementation
        new_lines = [
            "            um_subjects = []\n",
            "            for i, word in enumerate(sent.words):\n",
            "                # Check if word ends with உம् or if next word contains um marker\n",
            "                word_has_um = word.text.endswith('\\u0BC1\\u0BAE\\u0BCD') or word.text.endswith('उम्')\n",
            "                \n",
            "                # Check next word - could be a separate particle\n",
            "                next_has_um = False\n",
            "                if i < len(sent.words) - 1:\n",
            "                    next_word = sent.words[i+1]\n",
            "                    # Check if next word contains the u-vowel (key part of um marker)\n",
            "                    next_has_um = ('\\u0BC1' in next_word.text or next_word.text in ['\\u0BC1\\u0BAE\\u0BCD', 'उम्'])\n",
            "                \n",
            "                if (word_has_um or next_has_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:\n",
            "                    um_subjects.append(word)\n",
            "            \n",
            "            um_texts = [w.text for w in um_subjects]\n",
            "            um_count = len(set(um_texts))\n",
        ]
        
        # Replace
        lines[loop_start:loop_end] = new_lines
        print(f"✓ Replaced {len(lines[loop_start:loop_end])} lines with {len(new_lines)} new lines")
        break

# Write back
with open('backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Done!")