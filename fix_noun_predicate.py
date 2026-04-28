#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('backend.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the fix_noun_predicate method
old_method = '''    def fix_noun_predicate(self, noun_text, target_png):
        # Special cases for irregular plurals
        # Check for Tamil vowel markers (ු U+0BC1 or ූ U+0BC2)
        if (noun_text.endswith('\u0BC1') or noun_text.endswith('\u0BC2')) and target_png == 'NeutPlural':
            # Words like பூ (puu) -> பூக್கள் (double consonant for plural)
            return noun_text + 'க్కள්'
        
        # For nouns ending with consonant clusters (like म्, ന्, ള्) + NeutPlural
        # Handle Tamil m+virama (U+0BAE + U+0BCD) combinations
        if noun_text.endswith('\u0BAE\u0BCD') and target_png == 'NeutPlural':
            # Remove BOTH the consonant and virama (2 characters), then add ང್కල्
            # Example: मरम् -> मरങ्കल्
            return noun_text[:-2] + 'ங્கල్'
        
        # For nouns ending with ம (without virama) - direct plural
        if noun_text.endswith('ம') and target_png == 'NeutPlural':
            return noun_text + 'ங్కள్'
            
        stem = noun_text
        for s in ['ર્કલ્', 'कल्', 'ન્', 'ள्', 'ར्']:
            if noun_text.endswith(s):
                stem = noun_text[:-len(s)]
                break
        mapping = {
            'Plural': 'ર્கल्',
            'NeutPlural': 'कल्',
            'Honorific': 'ར्',
            'Fem': 'ള्',
            'Masc': 'ન्'
            }
        return stem + mapping.get(target_png, '')'''

new_method = '''    def fix_noun_predicate(self, noun_text, target_png):
        """
        Pluralize nouns based on target_png form.
        Handles both regular pluralization and special cases.
        """
        # Special cases for nouns ending with vowels
        if noun_text.endswith('\u0BC1') and target_png == 'NeutPlural':  # ු vowel
            return noun_text + 'ក្កល្'
        
        if noun_text.endswith('\u0BC2') and target_png == 'NeutPlural':  # ូ vowel  
            return noun_text + 'ក្កល្'
        
        # Special cases for nouns ending with consonant+virama (e.g., ම्)
        if noun_text.endswith('\u0BAE\u0BCD') and target_png == 'NeutPlural':
            # Remove virama+consonant and add ང្កល्
            return noun_text[:-2] + 'ང្កល्'
        
        if noun_text.endswith('ម') and target_png == 'NeutPlural':
            return noun_text + 'ង្កល្'
        
        # If word already has plural suffix, don't double-pluralize
        plural_suffixes = ['ර්කල્', 'កល්', 'ន්', 'ល्', 'ර්']
        for suffix in plural_suffixes:
            if noun_text.endswith(suffix):
                return noun_text  # Already plural, no change needed
        
        # For regular nouns without plural markers, add appropriate suffix
        mapping = {
            'Plural': 'ර්කල්',       # High noun plural
            'NeutPlural': 'កល්',     # Neuter plural
            'Honorific': 'ර්',       # Honorific
            'Fem': 'ល्',             # Feminine
            'Masc': 'ន්'             # Masculine
        }
        
        suffix = mapping.get(target_png, '')
        if suffix:
            return noun_text + suffix
        
        return noun_text'''

if old_method in content:
    content = content.replace(old_method, new_method)
    print("✓ Fixed fix_noun_predicate method")
else:
    print("✗ Could not find old method")

with open('backend.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
