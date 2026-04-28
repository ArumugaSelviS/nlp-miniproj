#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

test1 = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0baf\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'

doc = engine.nlp(test1)

for sent in doc.sentences:
    all_verbs = [w for w in sent.words if w.upos in ['VERB', 'AUX']]
    
    print(f'Sentence: {sent.text}')
    print(f'Words:')
    for w in sent.words:
        print(f'  - {w.text!r} (POS: {w.upos}, id: {w.id})')
    
    print()
    print(f'All verbs: {[v.text for v in all_verbs]}')
    print()
    
    # Check for um_subjects (multi-subject detection)
    um_subjects = []
    for i, word in enumerate(sent.words):
        word_has_um = word.text.endswith('\u0BAE\u0BCD')  # ம् (Tamil marker)
        print(f'Word {i}: {word.text!r}')
        print(f'  Ends with um (म्): {word_has_um}')
        print(f'  POS: {word.upos}')
        
        next_is_um = i < len(sent.words) - 1 and sent.words[i+1].text == '\u0BAE\u0BCD'
        
        if (word_has_um or next_is_um) and word.upos in ['PROPN', 'NOUN', 'PRON']:
            um_subjects.append(word)
            print(f'  -> Added to um_subjects')
        print()
    
    print(f'um_subjects found: {[w.text for w in um_subjects]}')
    print(f'um_subjects count: {len(um_subjects)}')
    
    if len(um_subjects) >= 2:
        print('MULTI-SUBJECT RULE WOULD TRIGGER!')
        # Check the verb ending
        for verb in all_verbs:
            print(f'  Verb: {verb.text!r}')
            ends_with_aan = verb.text.endswith('\u0BBE\u0BA9\u0BCD')
            ends_with_aal = verb.text.endswith('\u0BBE\u0BB3\u0BCD')
            ends_with_tu = verb.text.endswith('\u0BA4\u0BC1')
            print(f'    Ends with aan: {ends_with_aan}')
            print(f'    Ends with aal: {ends_with_aal}')
            print(f'    Ends with tu: {ends_with_tu}')
            
            if ends_with_aan or ends_with_aal or ends_with_tu:
                current_tense = engine.detect_tense(verb.text)
                plural_verb = engine.conjugate_verb(verb.text, current_tense, 'Plural', current_tense)
                print(f'    Would conjugate to: {plural_verb!r}')
