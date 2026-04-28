#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

sample_text = "தமிழ் நாட்டின் வரலாறு மிகவும் பழமையானது. இந்தியாவின் மிகப் பழமையான நாகரிகங்களில் ஒன்று தமிழ் நாகரிகம். தமிழ் மொழி உலகின் பழமையான மொழிகளில் ஒன்றாகக் கருதப்படுகிறது. தமிழ் மக்கள் விஞ்ஞானம் மற்றும் கலைகளில் பெரிய பங்கு வகித்துள்ளனர். தமிழ் சாहित्य மிகவும் சமृद्ध மற்றும் பல சிறப்பான நூல்களை கொண்டுள்ளது. பழந்தமிழ் செவ்வியலில் சங்கம் இலக்கியம் மிகவும் பிரசிद்ধமாக உள்ளது. தமிழ் இணையாக ஒரு அற்புதமான மொழியாக நிறைய மக்களால் கொண்டாடப்படுகிறது. இன்றும் தமிழ் கலை மற்றும் பண்பாடு உலகம் முழுவதில் மதிக்கப்பட்டுள்ளது."

print("=" * 70)
print("SUMMARIZATION TEST - EXTRACTIVE METHOD")
print("=" * 70)
print()
print("INPUT TEXT (8 sentences):")
print("-" * 70)
print(sample_text)
print()

try:
    response = requests.post(
        'http://localhost:5000/api/summarize',
        json={'text': sample_text},
        timeout=60
    )
    
    if response.status_code == 200:
        result = response.json()
        print("=" * 70)
        print("RESULTS")
        print("=" * 70)
        print()
        print("Original sentences: " + str(result['original_sentences']))
        print("Summary sentences: " + str(len(result['summary_with_probabilities'])))
        print("Compression ratio: ~40%")
        print()
        print("SUMMARY OUTPUT WITH PROBABILITIES:")
        print("-" * 70)
        
        for i, item in enumerate(result['summary_with_probabilities'], 1):
            prob = round(item['probability'] * 100, 1)
            prob_bar = "[" + "=" * int(prob/5) + "-" * (20-int(prob/5)) + "]"
            print()
            print(str(i) + ". Probability: " + str(prob) + "% " + prob_bar)
            print("   " + item['sentence'])
        
        print()
        print("=" * 70)
        
    else:
        print("Error: " + str(response.status_code))

except Exception as e:
    print("Error: " + str(e))
