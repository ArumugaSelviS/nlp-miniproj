#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
import requests
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Give the server a moment to start
time.sleep(2)

tests = [
    ('ராமும் சீதையும் வந்தான்', 'வந்தார்', 'Multi-subject agreement'),
    ('ரகுவும் இராஜவும் வந்தான்', 'வந்தார்', 'Multi-subject (different names)'),
    ('எட்டு பசு புல் மேற்கிறது', 'பசுக்கள்', 'Numerical plural'),
    ('நான் ஊர் சென்றேன்', 'ஊருக்குச்', 'Dative case'),
]

print("=" * 60)
print("Testing Tamil Grammar Checker API")
print("=" * 60)

for i, (test_input, expected_word, rule_name) in enumerate(tests, 1):
    try:
        response = requests.post(
            'http://localhost:5001/check_grammar',
            json={'text': test_input},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            suggestion = data.get('Suggestion', 'ERROR')
            found = expected_word in suggestion
            
            print(f"\nTest {i}: {rule_name}")
            print(f"  Input:    {test_input}")
            print(f"  Expected: ...{expected_word}...")
            print(f"  Output:   {suggestion}")
            print(f"  Status:   {'✓ PASS' if found else '✗ FAIL'}")
        else:
            print(f"\nTest {i}: {rule_name}")
            print(f"  Error: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"\nTest {i}: {rule_name}")
        print(f"  Error: {str(e)}")

print("\n" + "=" * 60)
