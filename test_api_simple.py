#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

sample_text = "தமிழ் நாட்டின் வரலாறு மிகவும் பழமையானது. இந்தியாவின் மிகப் பழமையான நாகரிகங்களில் ஒன்று தமிழ் நாகரிகம். தமிழ் மொழி உலகின் பழமையான மொழிகளில் ஒன்றாகக் கருதப்படுகிறது. தமிழ் மக்கள் விஞ்ஞானம் மற்றும் கலைகளில் பெரிய பங்கு வகித்துள்ளனர்."

print("Testing Summarization API")
print("=" * 70)
print("Sample Text:")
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
        print("SUCCESS!")
        print()
        print("Original sentences: " + str(result['original_sentences']))
        print("Summary sentences: " + str(len(result['summary_with_probabilities'])))
        print()
        print("Results:")
        for i, item in enumerate(result['summary_with_probabilities'], 1):
            prob = round(item['probability'] * 100, 1)
            print(str(i) + ". Probability: " + str(prob) + "%")
            print("   " + item['sentence'])
            print()
    else:
        print("Error: " + str(response.status_code))

except Exception as e:
    print("Error: " + str(e))
