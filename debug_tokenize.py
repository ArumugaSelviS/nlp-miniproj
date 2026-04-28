#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine

# Add debugging
import stanza

nlp = stanza.Pipeline(lang='ta', processors='tokenize,pos,lemma,depparse', verbose=False)

test1 = 'ராமும் சீதையும் வந்தான்'
print(f'Test 1 Input: {test1}')
print(f'Test 1 Input Length: {len(test1)}')
print(f'Test 1 Input Chars: {[c for c in test1]}')
print()

doc = nlp(test1)
print('Tokenization:')
for sent in doc.sentences:
    for i, word in enumerate(sent.words):
        print(f'  Word {i}: "{word.text}" (ID: {word.id}, POS: {word.upos})')
        print(f'    Char codes: {[hex(ord(c)) for c in word.text]}')
        
        # Check for um markers
        ends_with_um_tamil = word.text.endswith('ம्')
        ends_with_um_deva = word.text.endswith('उम्')
        
        if i < len(sent.words) - 1:
            next_is_um_tamil = sent.words[i+1].text == 'ம्'
            next_is_um_deva = sent.words[i+1].text == 'उम्'
        else:
            next_is_um_tamil = False
            next_is_um_deva = False
            
        print(f'    Ends with ம्: {ends_with_um_tamil}')
        print(f'    Ends with उम्: {ends_with_um_deva}')
        print(f'    Next is ம्: {next_is_um_tamil}')
        print(f'    Next is उम्: {next_is_um_deva}')
        
        # Check verb endings
        if word.upos == 'VERB':
            print(f'    Is VERB!')
            ends_1 = word.text.endswith('\u0BBE\u0BA9\u0BCD')  # ான्
            ends_2 = word.text.endswith('\u0BBE\u0BB3\u0BCD')  # ाள्
            ends_3 = word.text.endswith('\u0BA4\u0BC1')  # து
            print(f'    Ends with ான्: {ends_1}')
            print(f'    Ends with ाள्: {ends_2}')
            print(f'    Ends with து: {ends_3}')
        print()
