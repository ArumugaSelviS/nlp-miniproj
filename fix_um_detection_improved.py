#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the um_subjects loop and replace it with a better implementation
for i, line in enumerate(lines):
    if 'word_has_um = word.text.endswith' in line and i > 500 and i < 550:
        # Found the start of the um marker detection block
        # Find the end of the block (um_count = line)
        start = i - 1  # The "for i, word in enumerate" line
        end = i + 20
        for j in range(i, min(i+20, len(lines))):
            if 'um_count = ' in lines[j]:
                end = j + 1
                break
        
        # Build the code with proper character escaping
        u_vowel = '\u0BC1'  # Tamil u vowel
        u_letter = '\u0B89'  # Tamil letter u
        m_letter = '\u0BAE'  # Tamil ma
        virama = '\u0BCD'    # Virama
        deva_um = 'उम्'       # Devanagari um
        
        um_combo = u_vowel + m_letter + virama
        um_combo_alt = u_letter + m_letter + virama
        
        # Replace with better logic
        new_code = [
            "            um_subjects = []\n",
            "            for i, word in enumerate(sent.words):\n",
            f"                # Check if word ends with um marker (u-vowel + ma + virama)\n",
            f"                word_has_um = word.text.endswith('{um_combo}')\n",
            f"                if not word_has_um:\n",
            f"                    # Also check with Tamil letter U representation\n",
            f"                    word_has_um = word.text.endswith('{um_combo_alt}')\n",
            f"                if not word_has_um:\n",
            f"                    word_has_um = word.text.endswith('{deva_um}')\n",
            f"                \n",
            f"                # Check if next word is a particle containing um marker\n",
            f"                next_has_um = False\n",
            f"                if i < len(sent.words) - 1:\n",
            f"                    next_word = sent.words[i+1]\n",
            f"                    # Check if next word is PART and contains u-vowel or u-letter\n",
            f"                    if next_word.upos == 'PART':\n",
            f"                        # Check for both u-vowel and u-letter forms\n",
            f"                        if '{u_vowel}' in next_word.text or '{u_letter}' in next_word.text:\n",
            f"                            next_has_um = True\n",
            f"                \n",
            f"                if (word_has_um or next_has_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:\n",
            f"                    um_subjects.append(word)\n",
            f"            \n",
            f"            um_texts = [w.text for w in um_subjects]\n",
            f"            um_count = len(set(um_texts))\n",
        ]
        
        lines[start:end] = new_code
        print(f"✓ Replaced lines {start+1}-{end} with improved um detection")
        break

with open('backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Done!")
