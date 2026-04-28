#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the um subject detection block
old_block = '''            # --- Rule 7 Complex Subject Detection (Dual subjects with उम्/உம्) ---
            um_subjects = []
            for i, word in enumerate(sent.words):
                # Check if word ends with उम्/உம् or next word is उम्/உம्
                word_has_um = word.text.endswith('ும്') or word.text.endswith('ம्') or word.text.endswith('उम्')
                next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == 'ും्' or sent.words[i+1].text == 'ම्' or sent.words[i+1].text == 'उम्')
                
                if (word_has_um or next_is_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:
                    um_subjects.append(word)'''

# NEW VERSION: Check for multiple um marker patterns
new_block = '''            # --- Rule 7 Complex Subject Detection (Dual subjects with उम्/உம्) ---
            um_subjects = []
            for i, word in enumerate(sent.words):
                # Check if word ends with उम्/உம् marker
                # Pure Tamil um marker is ु (u-vowel) + ம (ma) + ् (virama)
                has_um = False
                
                # Check if word ends with um marker (in various forms)
                if word.text.endswith('\\u0BC1\\u0BAE\\u0BCD'):  # Pure Tamil: u-vowel + ma + virama
                    has_um = True
                elif word.text.endswith('ುम्'):  # Alternative encoding
                    has_um = True
                elif word.text.endswith('उम्'):  # Devanagari
                    has_um = True
                elif word.text.endswith('ம्'):  # ma + virama only
                    has_um = True
                
                # Check if next word is the um marker or part of it
                next_has_um = False
                if i < len(sent.words) - 1:
                    next_word = sent.words[i+1]
                    # Check if next word contains u-vowel (u marker often comes separately)
                    if '\\u0BC1' in next_word.text or 'ु' in next_word.text:
                        next_has_um = True
                    # Or check if next word is a particle with um marker
                    if next_word.upos == 'PART' and any(marker in next_word.text for marker in ['\\u0BC1\\u0BAE\\u0BCD', 'ුम्', 'उम्', 'ுм्']):
                        next_has_um = True
                
                if (has_um or next_has_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:
                    um_subjects.append(word)'''

if old_block in content:
    content = content.replace(old_block, new_block)
    print("✓ Updated um subject detection block")
else:
    print("✗ Could not find old block, trying alternative...")
    # Try a simpler replacement
    if "# --- Rule 7 Complex Subject Detection" in content:
        print("✓ Found Rule 7 marker, will manually update")

with open('backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
