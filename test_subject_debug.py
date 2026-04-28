#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Debug subject detection"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test sentence: நேற்று வருவான् (past keyword + future tense)
sentence = '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd'

output = f"Debug Subject Detection\n"
output += f"=" * 60 + "\n\n"

# Parse with Stanza
doc = engine.nlp(sentence)

output += f"Sentence content: நேற்று வருவான्\n"
output += f"Expected: Should detect missing subject\n\n"

for sent in doc.sentences:
    output += f"Tokens:\n"
    for word in sent.words:
        output += f"  {word.text}: upos={word.upos}, feats={word.feats}\n"
    
    # Find subject like the code does
    output += f"\nSubject detection:\n"
    subject = None
    for word in sent.words:
        if word.upos in ['NOUN', 'PRON', 'PROPN'] and 'Case=Gen' not in str(word.feats):
            subject = word
            break
    
    if subject:
        output += f"  Found subject: {subject.text}\n"
    else:
        output += f"  No subject found\n"
    
    # Check for verbs
    all_verbs = [w for w in sent.words if w.upos in ['VERB', 'AUX']]
    output += f"\nVerbs found: {len(all_verbs)}\n"
    for v in all_verbs:
        output += f"  {v.text}: {engine.detect_tense(v.text)}\n"

sys.stdout.buffer.write(output.encode('utf-8'))
