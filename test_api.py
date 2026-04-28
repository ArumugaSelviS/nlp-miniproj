#!/usr/bin/env python
# -*- coding: utf-8 -*-

import json
import requests

# Sample Tamil paragraph
sample_text = """
தமிழ் நாட்டின் வரலாறு மிகவும் பழமையானது. இந்தியாவின் மிகப் பழமையான நாகரிகங்களில் ஒன்று தமிழ் நாகரிகம். 
தமிழ் மொழி உலகின் பழமையான மொழிகளில் ஒன்றாகக் கருதப்படுகிறது. தமிழ் மக்கள் விஞ்ஞானம் மற்றும் கலைகளில் 
பெரிய பங்கு வகித்துள்ளனர். தமிழ் சாहित்য மிகவும் সমृद्ध மற்றும் பல சிறப்பான நூல்களை கொண்டுள்ளது. 
பழந்தமிழ் செவ்வியலில் சங்கம் இலக்கியம் மிகவும் பிரசிद்ధமாக உள்ளது. தமிழ் இணையாக ஒரு அற்புதமான மொழியாக நிறைய 
மக்களால் கொண்டாடப்படுகிறது. இன்றும் தமிழ் கலை மற்றும் பண்பாடு உலகம் முழுவதில் மதிக்கப்பட்டுள்ளது.
"""

print("=" * 70)
print("TESTING SUMMARIZATION WITH SAMPLE PARAGRAPH")
print("=" * 70)
print()
print("📝 Sample Text (8 sentences):")
print("-" * 70)
print(sample_text.strip())
print()
print("=" * 70)
print("🔄 Sending to API...")
print("=" * 70)
print()

try:
    response = requests.post(
        'http://localhost:5000/api/summarize',
        json={'text': sample_text},
        timeout=60
    )
    
    if response.status_code == 200:
        result = response.json()
        
        print(f"✅ SUCCESS!")
        print()
        print(f"📊 Statistics:")
        print(f"   • Original sentences: {result['original_sentences']}")
        print(f"   • Summary sentences: {len(result['summary_with_probabilities'])}")
        print(f"   • Method: {result['method']}")
        print()
        print("📄 Summary with Probabilities:")
        print("-" * 70)
        
        for i, item in enumerate(result['summary_with_probabilities'], 1):
            prob_percent = item['probability'] * 100
            sentence = item['sentence'].strip()
            
            # Show probability bar
            bar_length = int(prob_percent / 5)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            
            print()
            print(f"{i}. [{bar}] {prob_percent:.1f}%")
            print(f"   {sentence}")
        
        print()
        print("=" * 70)
        
    else:
        print(f"❌ Error: HTTP {response.status_code}")
        print(response.text)

except requests.exceptions.Timeout:
    print("❌ Request timed out (60 seconds)")
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to server. Make sure Flask is running on http://localhost:5000")
except Exception as e:
    print(f"❌ Error: {str(e)}")
