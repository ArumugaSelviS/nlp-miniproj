#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Fix line 512 (index 511)
if 'word_has_um = word.text.endswith' in lines[511]:
    lines[511] = "                word_has_um = word.text.endswith('\u0BAE\u0BCD') or word.text.endswith('उम्')\n"
    print(f'Fixed line 512')

# Fix line 513 (index 512)  
if 'next_is_um = i < len(sent.words)' in lines[512]:
    lines[512] = "                next_is_um = i < len(sent.words) - 1 and (sent.words[i+1].text == '\u0BAE\u0BCD' or sent.words[i+1].text == 'उम्')\n"
    print(f'Fixed line 513')

# Fix line 515 (index 514) - add ADJ to POS check
if "word.upos in ['PROPN', 'NOUN', 'PRON']" in lines[514]:
    lines[514] = "                if (word_has_um or next_is_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:\n"
    print(f'Fixed line 515')

with open(r'c:\Users\Narayanan S\Downloads\tamil-nlp-app\backend.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('All backend.py lines fixed!')


# Fix 2: Remove incorrect sandhi phrase processing
# Find and simplify the sandhi_phrase usage
content = content.replace(
    '''if sandhi_phrase != corrected_noun + " " + verb.text:
                                    suggestion_text = text.replace(old_phrase, sandhi_phrase)
                                    reason = f"உருபேற்று, சந்தி விதியுடன் '{word.text}' என்பது '{corrected_noun}' என மாறி சந்தி விதிகளும் பயன்படுத்தப்பட்டுள்ளன."
                                else:
                                    suggestion_text = text.replace(word.text, corrected_noun)
                                    reason = f"உருபேற்று, சந்தி விதியுடன் '{word.text}' என்பது '{corrected_noun}' என மாற வேண்டும்."''',
    '''suggestion_text = text.replace(word.text, corrected_noun)
                                reason = f"உருபேற்று விதியுடன் '{word.text}' என்பது '{corrected_noun}' என மாற வேண்டும्."'''
)

# Write back
with open('backend_fixed.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Fixed backend written to backend_fixed.py")
print("- Disabled problematic sandhi rules")
print("- This should prevent 'வாழை् பழம्' and similar corruptions")
