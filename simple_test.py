#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test 1: Multi-subject
test1 = 'ராமும் சீதையும் வந்தான்'
result1 = engine.process(test1)
if result1:
    print('Test 1 Input:  ராமும் சீதையும் வந்தான்')
    print('Test 1 Output:', result1['Suggestion'])
    print()

# Test 2: Another multi-subject
test2 = 'రకువும் ఇరాజవும் వంధాన్'
result2 = engine.process(test2)
if result2:
    print('Test 2 Input:  రకువום్ ఇరాజవום్ వంధాన్')
    print('Test 2 Output:', result2['Suggestion'])
    print()

# Test 3: Number agreement
test3 = 'எட்டு பசு புல் மேற்கிறது'
result3 = engine.process(test3)
if result3:
    print('Test 3 Input:  எட்டு பசு புல் மேற்கிறது')
    print('Test 3 Output:', result3['Suggestion'])
    print()

# Test 4: Dative case
test4 = 'நான் ஊர் சென்றேன்'
result4 = engine.process(test4)
if result4:
    print('Test 4 Input:  நான் ஊர் சென்றேன்')
    print('Test 4 Output:', result4['Suggestion'])
