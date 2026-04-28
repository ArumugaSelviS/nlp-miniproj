#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test three critical grammar rules"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

output = "\n" + "=" * 80 + "\n"
output += "TAMIL GRAMMAR RULE TESTS - Three Critical Rules\n"
output += "=" * 80 + "\n"

# Rule 1: Compound Word Joining (Sandhi)
output += "\n[RULE: Compound Word Joining - SANDHI]\n"
sentence1 = '\u0bb5\u0bbe\u0bb4\u0bc8 \u0baa\u0bb4\u0bae\u0bcd'  # வாழை பழம्
output += f"Input: வாழை பழம् (two words)\n"
output += f"Expected: வாழைப्पழम् (compound with vallinam doubling)\n"
result1 = engine.process(sentence1)
if result1:
    suggestion1 = result1.get('Suggestion', '')
    output += f"Output bytes: {suggestion1.encode('utf-8').hex()}\n"
    output += f"Status: DETECTED\n"
else:
    output += f"Status: NOT DETECTED\n"

# Rule 2: Tense Consistency 
output += "\n[RULE: Tense Consistency - KALA VAZHU]\n"
sentence2 = '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd'  # நேற்று வருவான్
output += f"Input: நேற्रु वरुवान (past keyword + future tense)\n"
output += f"Expected: нेष्रu वंधान (past tense)\n"
result2 = engine.process(sentence2)
if result2:
    suggestion2 = result2.get('Suggestion', '')
    reason2 = result2.get('Reason', '')
    output += f"Output bytes: {suggestion2.encode('utf-8').hex()}\n"
    output += f"Status: DETECTED\n"
else:
    output += f"Status: NOT DETECTED\n"

# Rule 3: Multi-Subject Plural Agreement
output += "\n[RULE: Multi-Subject Plural Agreement]\n"
sentence3 = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0ba9\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'  # ராமும் சீதையும் வந்தான்
output += f"Input: रामुम् सीतायुम् वंधान (two subjects + singular verb)\n"
output += f"Expected: रामुम् सीतायुम् वंधारकल (two subjects + plural verb)\n"
result3 = engine.process(sentence3)
if result3:
    suggestion3 = result3.get('Suggestion', '')
    reason3 = result3.get('Reason', '')
    output += f"Output bytes: {suggestion3.encode('utf-8').hex()}\n"
    output += f"Status: DETECTED\n"
else:
    output += f"Status: NOT DETECTED\n"

output += "\n" + "=" * 80 + "\n"
output += "END OF TESTS\n"
output += "=" * 80 + "\n"

sys.stdout.buffer.write(output.encode('utf-8'))
