#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the um marker detection - replace corrupted markers with pure Tamil codes
old_line1 = "word.text.endswith('उम्') or word.text.endswith('உம्')"
new_line1 = "word.text.endswith('\u0BAE\u0BCD') or word.text.endswith('उम्')"

old_line2 = "sent.words[i+1].text == 'उम्' or sent.words[i+1].text == 'உம्'"
new_line2 = "sent.words[i+1].text == '\u0BAE\u0BCD' or sent.words[i+1].text == 'उम्'"

old_line3 = "word.upos in ['PROPN', 'NOUN', 'PRON']:"
new_line3 = "word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:"

content = content.replace(old_line1, new_line1)
content = content.replace(old_line2, new_line2)
content = content.replace(old_line3, new_line3)

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed backend.py!')
