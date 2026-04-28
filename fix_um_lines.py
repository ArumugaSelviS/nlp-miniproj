#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Line 512: Fix the word_has_um check
old_512 = "word_has_um = word.text.endswith('उम्') or word.text.endswith('உம्')"
new_512 = "word_has_um = word.text.endswith('\u0BAE\u0BCD') or word.text.endswith('उम्')"

# Line 513: Fix the next_is_um check  
old_513 = "next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == 'उम्' or sent.words[i+1].text == 'உம्')"
new_513 = "next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == '\u0BAE\u0BCD' or sent.words[i+1].text == 'उम्')"

content = content.replace(old_512, new_512)
content = content.replace(old_513, new_513)

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed lines 512-513!')
