#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test script for grammar fixes"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from backend import GoTamilUltimateEngine

def test_fixes():
    engine = GoTamilUltimateEngine()
    
    print("=" * 80)
    print("TESTING NOUN PREDICATE AGREEMENT FIXES")
    print("=" * 80)
    
    # Test 1: Noun Predicate - அவை மரம்
    print("\n1. Test: அவை மரம्")
    test_input = "அவை மரம्"
    result = engine.process(test_input)
    print(f"   Input:    {test_input}")
    if result:
        print(f"   Output:   {result['Suggestion']}")
        print(f"   Expected: அவை मरङ्कल्")
        print(f"   Reason:   {result.get('Reason', [])}")
    else:
        print(f"   Output:   No errors found (needs to suggest மரங్கள्)")
    
    # Test 2: Noun Predicate with Number - எட்டு பசु புல் மேய్కிறतु
    print("\n2. Test: எட्टு पसु पुल् मेय्किறतु")
    test_input = "எட्టு பசु புல் மேய్కிறது"
    result = engine.process(test_input)
    print(f"   Input:    {test_input}")
    if result:
        print(f"   Output:   {result['Suggestion']}")
        print(f"   Expected: எட்டு பசुக್కள் புல் மேய्कின्றन")
        print(f"   Reason:   {result.get('Reason', [])}")
    else:
        print(f"   Output:   No errors found")
    
    # Test 3: Multi-sentence Gender Agreement
    print("\n3. Test: Multi-sentence gender agreement")
    test_input = "ராமु सीതायै पार्तान्। अवळ् सिरित्तान्।"
    result = engine.process(test_input)
    print(f"   Input:    {test_input}")
    if result:
        print(f"   Output:   {result['Suggestion']}")
        print(f"   Expected: అవళ సిరిత్తాళ్")
        print(f"   Reason:   {result.get('Reason', [])}")
    else:
        print(f"   Output:   No errors found")
    
    # Test 4: Multi-Subject Agreement
    print("\n4. Test: Multi-subject agreement (ராமும் सीतायुм्)")
    test_input = "ராமும் सीतायुम् वन्तान्"
    result = engine.process(test_input)
    print(f"   Input:    {test_input}")
    if result:
        print(f"   Output:   {result['Suggestion']}")
        print(f"   Expected: ராமும் సీతையுम् వన్తార్కళ్")
        print(f"   Reason:   {result.get('Reason', [])}")
    else:
        print(f"   Output:   No errors found")
    
    print("\n" + "=" * 80)

if __name__ == '__main__':
    test_fixes()
