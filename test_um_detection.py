#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine
import stanza

nlp = stanza.Pipeline(lang='ta', processors='tokenize,pos,lemma,depparse', verbose=False)

test1 = 'ராமும் சீதையும் வந்தான்'
print(f'Test 1 Input: {test1}')
print()

doc = nlp(test1)
for sent in doc.sentences:
    print(f'Tokens: {[w.text for w in sent.words]}')
    print()
    
    # Check um marker detection
    um_subjects = []
    for i, word in enumerate(sent.words):
        # Check the actual um marker
        tamil_um = '\u0BC1\u0BAE\u0BCD'  # ु + ම + ్
        
        word_has_um = word.text.endswith(tamil_um) or word.text.endswith('ம्') or word.text.endswith('उम्')
        next_is_um = False
        if i < len(sent.words) - 1:
            next_is_um = sent.words[i+1].text == tamil_um or sent.words[i+1].text == 'ம्' or sent.words[i+1].text == 'उम्'
        
        is_noun_like = word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']
        
        print(f'Word {i}: "{word.text}" (POS: {word.upos})')
        print(f'  Has um marker: {word_has_um}')
        print(f'  Next is um: {next_is_um}')
        print(f'  Is noun-like: {is_noun_like}')
        
        if (word_has_um or next_is_um) and is_noun_like:
            um_subjects.append(word)
            print(f'  ✓ Added to um_subjects')
        print()
    
    print(f'Total um_subjects: {len(um_subjects)}')
    print(f'Unique um_subject texts: {len(set(w.text for w in um_subjects))}')
    print()

# Now test the actual engine
engine = GoTamilUltimateEngine()
result = engine.process(test1)
if result:
    print(f'Engine Output: {result["Suggestion"]}')
    print(f'Reason: {result["Reason"][:100]}...')
