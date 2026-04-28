#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Debug noun predicate"""

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test direct function - use unicode escapes
print("Testing fix_noun_predicate:")
word_maram = '\u0bae\u0bb0\u0bae\u0bcd'  # மரம்
print(f"Input: word with Tamil characters, target_png: NeutPlural")
result = engine.fix_noun_predicate(word_maram, 'NeutPlural')
print(f"Output length: {len(result)}")
print(f"Output bytes: {result.encode('utf-8').hex()}")
print()

# Check get_png_info
print("Testing get_png_info:")
class FakeWord:
    def __init__(self, text, upos, feats):
        self.text = text
        self.upos = upos
        self.feats = feats

word = FakeWord('\u0b85\u0bb5\u0bc8', 'PRON', 'Gender=Neut|Number=Plur')  # அவை
png = engine.get_png_info(word)
print(f"PNG result: {png}")
print()

# Test with actual sentence
sentence = '\u0b85\u0bb5\u0bc8 \u0bae\u0bb0\u0bae\u0bcd'  # அவை மரம्
print("Testing full processing...")
result = engine.process(sentence)
if result:
    print(f"Error found!")
    print(f"Suggestion bytes: {result['Suggestion'].encode('utf-8').hex()}")
    reason = result['Reason']
    if isinstance(reason, list) and len(reason) > 0:
        reason = reason[0]
    print(f"Reason bytes: {reason.encode('utf-8').hex() if isinstance(reason, str) else 'N/A'}")
else:
    print(f"No error found")
