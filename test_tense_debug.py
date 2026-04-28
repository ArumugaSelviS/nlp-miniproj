#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Debug tense consistency detection"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test sentence: நேற்று வருவான् (past keyword + future tense)
sentence = '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd'

output = f"Testing Tense Consistency Detection\n"
output += f"=" * 60 + "\n\n"

# Parse with Stanza to see what we get
doc = engine.nlp(sentence)
output += f"Tokens in sentence:\n"
for sent in doc.sentences:
    for i, word in enumerate(sent.words):
        output += f"  [{i}] text='{word.text}' upos={word.upos} lemma={word.lemma}\n"

output += f"\n"

# Test detect_tense function
for sent in doc.sentences:
    for word in sent.words:
        if word.upos in ['VERB', 'AUX']:
            tense = engine.detect_tense(word.text)
            output += f"Tense of '{word.text}': {tense}\n"

output += f"\n"

# Test full process
output += f"Full process result:\n"
result = engine.process(sentence)
if result:
    output += f"Error detected!\n"
    output += f"Suggestion bytes: {result['Suggestion'].encode('utf-8').hex()}\n"
    reason = result.get('Reason', '')
    if isinstance(reason, list):
        reason = reason[0] if reason else ''
    output += f"Reason bytes: {reason.encode('utf-8').hex() if reason else 'N/A'}\n"
else:
    output += f"No error detected\n"

sys.stdout.buffer.write(output.encode('utf-8'))
