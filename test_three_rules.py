#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test three critical grammar rules"""
import sys

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

def test_case(name, sentence_unicode, expected_contains):
    """Test a single case"""
    result = engine.process(sentence_unicode)
    if result:
        suggestion = result.get('Suggestion', '')
        reason = result.get('Reason', '')
        status = "✓ PASS" if expected_contains in suggestion else "✗ FAIL"
        return f"{status}: {name}\n  Expected: {expected_contains}\n  Got: {repr(suggestion)[:80]}"
    else:
        return f"✗ FAIL: {name} - No error detected (expected one)"

print("\n" + "=" * 80)
print("TAMIL GRAMMAR RULE TESTS - Three Critical Rules")
print("=" * 80)

# Rule 1: Compound Word Joining (Sandhi)
print("\n[RULE: Compound Word Joining - SANDHI]")
sentence1 = '\u0bb5\u0bbe\u0bb4\u0bc8 \u0baa\u0bb4\u0bae\u0bcd'  # வாழை பழம्
print(f"Test 1: Compound word joining")
print(f"Input: வாழை பழम् (two words)")
print(f"Expected: வாழைप्पழम् (compound)")
result1 = engine.process(sentence1)
if result1:
    suggestion1 = result1.get('Suggestion', '')
    # Check if it contains ப्प (vallinam doubling after ai)
    print(f"Output: {repr(suggestion1)}")
    print(f"Status: {'✓ DETECTED' if 'ப्' in suggestion1 or 'ப्ப' in suggestion1 else '✗ NOT DETECTED'}")
else:
    print(f"Status: ✗ NO ERROR DETECTED")

# Rule 2: Tense Consistency 
print("\n[RULE: Tense Consistency - KALA VAZHU]")
print(f"Test 2: Past keyword + Future tense (ERROR)")
sentence2 = '\u0ba8\u0bc7\u0bb1\u0bcd\u0bb1\u0bc1 \u0bb5\u0bb0\u0bc1\u0bb5\u0bbe\u0ba9\u0bcd'  # நேற்று வருவான్
print(f"Input: நेற्রु वरुवान् (past keyword + future tense)")
print(f"Expected: नеष्रु वंधान् (past tense)")
result2 = engine.process(sentence2)
if result2:
    suggestion2 = result2.get('Suggestion', '')
    reason2 = result2.get('Reason', '')
    print(f"Output: {repr(suggestion2)}")
    print(f"Reason: {repr(reason2)[:100]}")
    # Check if it suggests past tense verb (वंधान्, वंधान्)
    print(f"Status: {'✓ DETECTED' if 'வந்' in suggestion2 else '✗ NOT DETECTED'}")
else:
    print(f"Status: ✗ NO ERROR DETECTED")

# Rule 3: Multi-Subject Plural Agreement
print("\n[RULE: Multi-Subject Plural Agreement]")
print(f"Test 3: Multiple subjects + singular verb (ERROR)")
sentence3 = '\u0bb0\u0bbe\u0bae\u0bc1\u0bae\u0bcd \u0b9a\u0bc0\u0ba4\u0bc8\u0ba9\u0bc1\u0bae\u0bcd \u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'  # ராமும் சீதையும் வந்தான्
print(f"Input: रामुम् सीതायुम् वंधान् (two subjects + singular verb)")
print(f"Expected: रामुम् सीतायुम् वंधारकल् (two subjects + plural verb)")
result3 = engine.process(sentence3)
if result3:
    suggestion3 = result3.get('Suggestion', '')
    reason3 = result3.get('Reason', '')
    print(f"Output: {repr(suggestion3)}")
    print(f"Reason: {repr(reason3)[:100]}")
    # Check if it suggests plural verb (वंधारकल्)
    print(f"Status: {'✓ DETECTED' if 'ர்கள்' in suggestion3 or 'கள्' in suggestion3 else '✗ NOT DETECTED'}")
else:
    print(f"Status: ✗ NO ERROR DETECTED")

print("\n" + "=" * 80)
print("END OF TESTS")
print("=" * 80)
