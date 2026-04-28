import stanza
import os
import re
from math import log
from flask import Flask, request, jsonify
from flask_cors import CORS

os.environ["PYTHONIOENCODING"] = "utf-8"

class GoTamilUltimateEngine:
    def __init__(self):
        print("[*] Initializing Final Tamil Linguistic Engine (Ver 18.0 - All 12 Rules Integrated)...")
        try:
            stanza_resources_dir = os.path.join(os.path.expanduser("~"), "stanza_resources")
            os.environ["STANZA_RESOURCES_DIR"] = stanza_resources_dir
            os.makedirs(stanza_resources_dir, exist_ok=True)

            local_ta_path = os.path.join(stanza_resources_dir, 'ta')
            
            # Always try to download fresh models to ensure compatibility
            try:
                print("[*] Downloading/updating Tamil Stanza models...")
                stanza.download('ta', model_dir=stanza_resources_dir, force_ssl=False)
            except Exception as download_error:
                print(f"[!] Download attempt failed: {download_error}")
                if not os.path.isdir(local_ta_path):
                    raise RuntimeError(
                        "Tamil Stanza models not available locally and automatic download failed. "
                        "Please verify your internet connection or download the model manually."
                    ) from download_error

            print("[OK] Loading Tamil NLP Pipeline...")
            self.nlp = stanza.Pipeline(
                'ta',
                processors='tokenize,pos,lemma,depparse',
                model_dir=stanza_resources_dir,
                download_method=stanza.DownloadMethod.NONE,
                use_gpu=False
            )
        except Exception as e:
            print(f"❌ Error initializing NLP engine: {e}")
            print("[>>] Continuing with limited offline functionality")
            self.nlp = None

        self.time_keywords = {
            'past': ['நேற்று', 'சென்ற', 'முன்பு', 'முந்தாநாள்', 'கடந்த', 'முன்னர்'],
            'future': ['நாளை', 'இனிமேல்', 'பிறகு', 'அடுத்த', 'மேற்கொண்டு']
        }

        # Suffixes with internal tense markers (Your Original)
        self.full_suffix_map = {
            'past': {
                'FirstPerson': 'தேன்', 'FirstPersonPlural': 'தோம்', 'Plural': 'தார்கள்', 'Honorific': 'தார்',
                'Fem': 'தாள்', 'Masc': 'தான்', 'Neut': 'து', 'NeutPlural': 'ன'
            },
            'present': {
                'FirstPerson': 'கிறேன்', 'FirstPersonPlural': 'கிறோம்', 'Plural': 'கிறார்கள்', 'Honorific': 'கிறார்',
                'Fem': 'கிறாள்', 'Masc': 'கிறான்', 'Neut': 'க்கிறது', 'NeutPlural': 'கின்றன'
            },
            'future': {
                'FirstPerson': 'வேன்', 'FirstPersonPlural': 'வோம்', 'Plural': 'வார்கள்', 'Honorific': 'வார்',
                'Fem': 'வாள்', 'Masc': 'வான்', 'Neut': 'உம்', 'NeutPlural': 'உம்'
            }
        }
        
        # Vowels for Numerical Adjective rules
        self.tamil_vowels = ['அ', 'ஆ', 'இ', 'ஈ', 'உ', 'ஊ', 'எ', 'ஏ', 'ஐ', 'ஒ', 'ஓ', 'ஔ']


        # Pure PNG suffixes for swapping within the same tense (Your Original)
        self.png_suffix_only = {
            'FirstPerson': 'ேன்', 'FirstPersonPlural': 'ோம்', 'Plural': 'ார்கள்', 'Honorific': 'ார்',
            'Fem': 'ாள்', 'Masc': 'ான்', 'Neut': 'து', 'NeutPlural': 'ன'
        }

        self.png_names = {
            'FirstPerson': 'தன்மை ஒருமை', 'FirstPersonPlural': 'தன்மை பன்மை', 'Plural': 'உயர்திணை பன்மை', 'Honorific': 'மரியாதை',
            'Fem': 'பெண்பால்', 'Masc': 'ஆண்பால்', 'Neut': 'அஃறிணை ஒருமை', 'NeutPlural': 'அஃறிணை பன்மை'
        }

        # --- ADDED: Rule 3 Data (Mayangoligal Mapping) ---
        self.mayangoli_pairs = {
            'வலி': 'வழி', 'மனம்': 'மணம்', 'பனி': 'பணி', 'அலை': 'அழை', 'கலை': 'களை',
            'கண்': 'கன்', 'பல்': 'பழ்', 'முள்': 'முழ்', 'கை': 'காய்', 'பொன்': 'போன்',
            'தண்': 'தன்', 'வண்': 'வன்', 'பண்': 'பன்', 'மண்': 'மன்', 'கரி': 'கறி'
        }

        # --- ADDED: Rule 4 Data (Semantic Object-Verb incompatibility) ---
        self.semantic_map = {
            'கல்லை': {'verb': 'குடித்தேன்', 'suggestion': 'தண்ணீர் குடித்தேன்'}, 
            'காற்றை': {'verb': 'சாப்பிட்டான்', 'suggestion': 'உணவு சாப்பிட்டான்'},
            'நாற்காலி': {'verb': 'நடந்தது', 'suggestion': 'நாற்காலி நகர்ந்தது'},
            'மேஜை': {'verb': 'பேசியது', 'suggestion': 'மனிதன் பேசினான்'},
            'மரம்': {'verb': 'ஓடியது', 'suggestion': 'குதிரை ஓடியது'},
            'தீ': {'verb': 'குளிர்ந்தது', 'suggestion': 'நீர் குளிர்ந்தது'}
        }


        # --- ADDED: Rule 9 Data (Adjectives Agreement) ---
        self.wrong_adjectives = {
            'பெரியவன்': 'பெரிய', 'நல்லவன்': 'நல்ல', 'சிறியவன்': 'சிறிய'
        }

        # --- ADDED: Verb root map for tense changes ---
        self.verb_root_map = {
            'சென்ற': 'செல்',
            'வந்த': 'வரு',
            'சொன்ன': 'சொல்',
            'இருந்த': 'இரு',
            'செ': 'சென்ற',
            'செல்': 'சென்ற',
            'செல': 'சென்ற'
            # Add more as needed
        }
        # --- ADDED: Neuter nouns that might be tagged as PROPN ---
        self.neuter_nouns = ['பசு', 'மாடு', 'பூ', 'மரம்', 'கல்', 'தண்ணீர்', 'பால்', 'அரிசி']
        # --- ADDED: Spelling Correction Rules ---
        self.spelling_corrections = {
            'வாழைபழம்': 'வாழைப்பழம்',
            'கொய்யாபழம்': 'கொய்யாப்பழம்',
            'அப்பிள்': 'ஆப்பிள்',
            'புளிபழம்': 'புளிப்பழம்',
            'நாவலபழம்': 'நாவற்பழம்',
            'பலாபழம்': 'பலாப்பழம்',
            'சுவர்ணா': 'சுவர்ணம்',
            'பொய்யை': 'பொய்',
            'செத்த': 'சாத்த',
            'போதையை': 'பூதையை',
            'வியாபாரம்': 'வியாபாரம்',
            'சொல்லுக': 'சொல்லுக்',
            'கொடு': 'கொடுக்',
            'பூக்கள்': 'பூக்கள்',
            'எதிர்பார்': 'எதிர்பார்',
            'நிரந்தரம்': 'நிரந்தரம்',
            'ஆலோசனை': 'ஆலோசனை',
            'சக்கரம்': 'சக்கரம்',
            'பள்ளி': 'பள்ளி',
            'கணக்கு': 'கணக்கு',
            'கெளரவம்': 'கெৌரவம்',
            'சங்கர': 'சங்கர்',
            'তेवை': 'தேவை',
            'விளக்கம்': 'விளக்கம்',
            'அக்ஷரம்': 'அக்ஷரம்',
            'கிட்டாப்पु': 'கிட்டப்பு',
            'மாயा': 'மாயா',
            'கொள்': 'கொள்',
            'தருங்': 'தருங்',
            'சாய்': 'சாய்',
            'பாவனை': 'பாவனை',
            'அளிப்': 'அளிப்',
            'உபாசனை': 'உபாசனை'
        }

        self.offline_pronoun_map = {
            'நான்': 'FirstPerson', 'நாங்கள்': 'FirstPersonPlural', 'நாம்': 'FirstPersonPlural',
            'அவன்': 'Masc', 'அவள்': 'Fem', 'அது': 'Neut',
            'அவர்கள்': 'Plural', 'அவை': 'NeutPlural', 'நீ': 'Masc', 'நீங்கள்': 'Plural'
        }

        self.offline_verb_endings = ['ஆன்', 'ஆள்', 'து', 'ார்கள்', 'ேன்', 'ாய்', 'ீன்', 'ீர்கள்', 'ைன்', 'ும்']
        self.offline_mode = self.nlp is None

        # --- ADDED: Stop words for extractive summarization ---
        self.tamil_stop_words = {
            'மற்றும்', 'அல்லது', 'ஆனால்', 'கூட', 'தான்', 'தர்', 'ள்', 'ன்', 'ம்', 'க்கு', 'இல்', 'உடன்',
            'என', 'அது', 'இது', 'அவன்', 'அவள்', 'நான்', 'நீ', 'அவர்கள்', 'நாங்கள்', 'நாம்', 'வந்த',
            'சென்ற', 'இருந்த', 'உள்ள', 'ஆகிய', 'போன', 'வரும்', 'செய்த', 'கொண்ட', 'பட்ட', 'வைத்த'
        }

        print("\n[OK] Engine Ready with All Rules!")

    def detect_name_gender(self, name):
        """Detect gender from Tamil name patterns"""
        if name.endswith('ம்மா') or name.endswith('ம்மை') or name.endswith('ி') or name.endswith('ா'):
            return 'Fem'
        elif name.endswith('ன்') or name.endswith('குமார்') or name.endswith('சாமி'):
            return 'Masc'
        else:
            return 'Neutral'  # Could be either

    def get_png_info(self, word):
        # (Your Original Logic Retained 100%)
        text = word.text
        feats = str(word.feats)
        if text == 'நான்': return 'FirstPerson'
        if text in ['நாங்கள்', 'நாம்']: return 'FirstPersonPlural'
        if text == 'அவை': return 'NeutPlural'
        if text == 'அது': return 'Neut'
        if 'Number=Plur' in feats or text.endswith('கள்') or text.endswith('ங்கள்'):
            if 'Gender=Neut' in feats or not (text.endswith('ர்கள்') or text in ['அவர்கள்']):
                return 'NeutPlural'
            return 'Plural'
        if 'Polite=Pol' in feats: return 'Honorific'
        
        # --- ADDED: Rule 12 Honorific extension without altering your if-tree ---
        if text in ['ஆசிரியர்', 'தலைவர்', 'அப்பா', 'அம்மா'] and 'Polite=Pol' not in feats:
            return 'Honorific'

        if 'Gender=Fem' in feats or text in ['தங்கை', 'அவள்', 'அம்மா']: return 'Fem'
        if text.endswith('ி') or text.endswith('ாள்'): return 'Fem'
        if 'Gender=Masc' in feats or text in ['தம்பி', 'அவன்', 'அப்பா']: return 'Masc'
        
        # For proper names, detect gender
        if word.upos == 'PROPN':
            if text in self.neuter_nouns:
                return 'Neut'
            gender = self.detect_name_gender(text)
            if gender != 'Neutral':
                return gender
            else:
                return 'Masc'  # Default to masculine for proper names
        # For common nouns that might be names
        if word.upos == 'NOUN':
            gender = self.detect_name_gender(text)
            if gender != 'Neutral':
                return gender
        
        return 'Neut'

    def fix_noun_predicate(self, noun_text, target_png):
        # Special cases for irregular plurals
        # Check for Tamil vowel markers (ු U+0BC1 or ూ U+0BC2)
        if (noun_text.endswith('\u0BC1') or noun_text.endswith('\u0BC2')) and target_png == 'NeutPlural':
            # Words like பூ (puu) -> பூக्कள् (double consonant for plural)
            return noun_text + 'க்கள்'
        
        # For nouns ending with consonant clusters (like म्, ന्, ള्) + NeutPlural
        # Handle Tamil m+virama (U+0BAE + U+0BCD) combinations
        if noun_text.endswith('\u0BAE\u0BCD') and target_png == 'NeutPlural':
            # Remove BOTH the consonant and virama (2 characters), then add ங்கள्
            # Example: मरम् -> मरङ्कल्
            return noun_text[:-2] + 'ங்கள்'
        
        # For nouns ending with ம (without virama) - direct plural
        if noun_text.endswith('ம') and target_png == 'NeutPlural':
            return noun_text + 'ங்கள்'
            
        # Check if word already has plural suffix - don't double-pluralize
        plural_suffixes = ['ர்கள்', 'கள்', 'ன்', 'ள்', 'ர்']
        for suffix in plural_suffixes:
            if noun_text.endswith(suffix):
                # Already plural, return as is
                return noun_text
        
        # For regular nouns, add the appropriate suffix
        mapping = {
            'Plural': 'ர்கள்',
            'NeutPlural': 'கள்',
            'Honorific': 'ர்',
            'Fem': 'ள்',
            'Masc': 'ன்'
            }
        return noun_text + mapping.get(target_png, '')

    def detect_tense(self, verb_text):
        if any(verb_text.endswith(s) for s in [
            'கிறேன்', 'கிறது', 'கிறாள்', 'கிறான்',
            'கிறார்கள்', 'கிறீர்கள்', 'கின்றேன்', 'கின்றாய்',
            'கின்றான்', 'கின்றாள்', 'கின்றனர்', 'கின்றன',
            'கின்றோம்', 'கின்றீர்கள்'
        ]):
            return 'present'
        if any(verb_text.endswith(s) for s in [
            'வேன்', 'வான்', 'வாள்', 'வார்கள்', 'வார்',
            'உம்', 'வோம்', 'வாய்', 'வீன்', 'வீர்கள்'
        ]):
            return 'future'
        return 'past'

    def offline_rule_check(self, text):
        words = text.split()
        
        # Rule: Check time keyword + tense mismatch
        future_keywords = ['நாளை', 'இனிமேல்', 'பிறகு', 'அடுத்த', 'மேற்கொண்டு']
        past_keywords = ['நேற்று', 'சென்ற', 'முன்பு', 'கடந்த', 'முன்னர்']
        
        has_future_keyword = any(kw in text for kw in future_keywords)
        has_past_keyword = any(kw in text for kw in past_keywords)
        
        for verb in words:
            verb_lower = verb.lower()
            
            # Detect tense from verb endings
            is_past = any(verb.endswith(s) for s in ['தேன்', 'தான்', 'தாள்', 'தது', 'தன', 'தார்கள்', 'தார்'])
            is_future = any(verb.endswith(s) for s in ['வேன்', 'வான்', 'வாள்', 'வது', 'வன', 'வார்கள்', 'வார்', 'உம்'])
            is_present = any(verb.endswith(s) for s in ['கிறேன்', 'கிறான்', 'கிறாள்', 'கிறது', 'கின்றன'])
            
            # Check for tense mismatch
            if has_future_keyword and is_past:
                # Future keyword with past tense - error!
                suggested_verb = verb.replace('தேன்', 'வேன்').replace('தான்', 'வான்').replace('தாள்', 'வாள்').replace('தது', 'வும்').replace('தன', 'வன').replace('தார்கள்', 'வார்கள்').replace('தார்', 'வார்')
                if suggested_verb != verb:
                    return {
                        'Original': text,
                        'Suggestion': text.replace(verb, suggested_verb),
                        'Reason': f"நாளையின் எதிர்கால அர্த்தத்துடன் கூடிய '{verb}' என்பது ভবিষ்যৎ காலத்தில் '{suggested_verb}' என இருக்க வேண்டும்."
                    }
            
            if has_past_keyword and is_future:
                # Past keyword with future tense - error!
                if verb.startswith('செ') and verb.endswith('வேன்'):
                    suggested_verb = 'சென்றேன்'
                elif verb.startswith('செ') and verb.endswith('வாள்'):
                    suggested_verb = 'சென்றாள்'
                elif verb.startswith('செ') and verb.endswith('வான்'):
                    suggested_verb = 'சென்றான்'
                elif verb.startswith('செ') and verb.endswith('வார்கள்'):
                    suggested_verb = 'சென்றார்கள்'
                elif verb.startswith('செ') and verb.endswith('வும்'):
                    suggested_verb = 'சென்றது'
                else:
                    suggested_verb = verb.replace('வேன்', 'தேன்').replace('வான்', 'தான்').replace('வாள்', 'தாள்').replace('வும்', 'தது').replace('வன', 'தன').replace('வார்கள்', 'தார்கள்').replace('வார்', 'தார்')
                if suggested_verb != verb:
                    return {
                        'Original': text,
                        'Suggestion': text.replace(verb, suggested_verb),
                        'Reason': f"நேற்றின் கடந்தகால அர্த்தத்துடன் கூடிய '{verb}' என்பது கடந்த காலத்தில் '{suggested_verb}' என இருக்க வேண்டும்."
                    }
        
        # Pronoun-verb agreement check (original logic)
        for pronoun, target_png in self.offline_pronoun_map.items():
            if pronoun not in text:
                continue
            for verb in words:
                if not any(verb.endswith(s) for s in self.offline_verb_endings):
                    continue
                current_tense = self.detect_tense(verb)
                suggested = self.conjugate_verb(verb, current_tense, target_png, current_tense)
                if suggested != verb:
                    return {
                        'Original': text,
                        'Suggestion': text.replace(verb, suggested),
                        'Reason': f"பெண்பால் அல்லது பன்மைக் குறைபாடு: '{pronoun}' என்பதால் வினை '{suggested}' எனவும் இருக்கும்."
                    }
        return None

    def fix_case_marking(self, noun_word, verb_word):
        text = noun_word.text
        verb_text = verb_word.text

        # --- ADDED: Rule 2 Complex Case Markers (Checking before movement check) ---
        if 'பார்' in verb_text and not text.endswith('ை'):
            return text + 'ை' # என்னை பார்த்தான்
        if 'வெட்டு' in verb_text and text in ['கத்தி', 'கோடரி'] and not text.endswith('ால்'):
            return text + 'ால்' # கத்தியால் வெட்டினான்
        if 'சென்' in verb_text and not any(text.endswith(s) for s in ['க்கு', 'கு', 'உடன்']):
            if 'நண்பன்' in text: return text + 'ுடன்'

        # (Your Original Logic Retained 100%)
        motion_roots = ['சென்', 'செல்', 'போ', 'வந்', 'வரு', 'நட', 'ஓடு', 'ஏறு']
        is_motion = any(root in verb_text for root in motion_roots)
        has_case = any(text.endswith(s) for s in ['க்கு', 'கு', 'ஐ', 'இல்', 'உடன்', 'இருந்து', 'ஆல்'])

        if is_motion and not has_case:
            if text == 'வீடு': stem = 'வீட்டு'
            elif text == 'காடு': stem = 'காட்டு'
            elif text == 'மாடு': stem = 'மாட்டு'
            elif text == 'ஆறு': stem = 'ஆற்று'
            elif text.endswith('ம்'): stem = text[:-1] + 'த்தி'
            else: stem = text
            dative = stem + 'க்கு' if not stem.endswith('ுக்கு') else stem
            sandhi = ''
            if verb_text.startswith('ப'): sandhi = 'ப்'
            elif verb_text.startswith('ச'): sandhi = 'ச்'
            elif verb_text.startswith('க'): sandhi = 'க்'
            elif verb_text.startswith('த'): sandhi = 'த்'
            return dative + sandhi
        return text

    def apply_full_sandhi(self, word1, word2):
        # --- IMPROVED: Rule 1 Full Sandhi Rules ---
        if not word1 or not word2: return word1 + " " + word2

        # Vallinam doubling after specific endings (Sandhi Rules)
        # Rule: Doubling of க், ச், த், ப் after 'ை', 'ா', 'ி', 'ீ', 'ூ', 'ே'
        sandhi_map = {'க': 'க்க', 'ச': 'ச்ச', 'த': 'த்த', 'ப': 'ப்ப'}
        
        # Check if word1 ends with ai, aa, i, ii, uu, ee
        if any(word1.endswith(s) for s in ['ை', 'ா', 'ி', 'ீ', 'ூ', 'ே']):
            for char, doubled in sandhi_map.items():
                if word2.startswith(char) and not word2.startswith(doubled):
                    # Special check: avoid doubling if it's already doubled in next char (e.g. ppa)
                    return word1 + doubled[1] + " " + word2

        # Glides (உடம்படுமெய்)
        vowels = self.tamil_vowels
        if word1.endswith('இ') or word1.endswith('ஈ') or word1.endswith('ஐ'):
            if word2[0] in vowels: return word1 + 'ய' + word2[1:]
        if word1.endswith('உ') or word1.endswith('அ'):
            if word2[0] in vowels: return word1 + 'வ' + word2[1:]

        # Demonstratives doubling
        if word1 in ['அந்த', 'இந்த', 'எந்த', 'அ', 'இ', 'எ']:
            for char, doubled in sandhi_map.items():
                if word2.startswith(char) and not word2.startswith(doubled):
                    return word1 + " " + doubled + word2[1:]

        # Case marker -ku doubling (Dative sandhi)
        if word1.endswith('கு') or word1.endswith('க்கு'):
            for char, doubled in sandhi_map.items():
                if word2.startswith(char) and not word2.startswith(doubled):
                    # Example: ஊருக்கு சென்றேன் -> ஊருக்குச் சென்றேன்
                    return word1 + doubled[1] + " " + word2

        return word1 + " " + word2


    def conjugate_verb(self, verb_text, target_tense, target_png, current_tense):
        # --- ADDED: Rule 10 Negative handling (அவள் வரவில்லை) ---
        if verb_text.endswith('வில்லை'): return verb_text

        # --- ADDED: Rule 11 Interrogative Form extraction (அவன் வந்தானா) ---
        is_question = verb_text.endswith('ா')
        clean_verb = verb_text[:-1] if is_question else verb_text

        # (Your Original Logic Retained 100%)
        # Handle Irregular Root: வரு / வா / வந்
        if any(x in clean_verb for x in ['வரு', 'வந்', 'வா']):
            if target_tense == 'past':
                if target_png == 'Neut': res = 'வந்தது'
                elif target_png == 'NeutPlural': res = 'வந்தன'
                elif target_png == 'Plural': res = 'வந்தார்கள்'  # ADDED: Plural handling
                else: res = 'வந்' + self.full_suffix_map['past'][target_png]
            elif target_tense == 'present':
                res = 'வரு' + self.full_suffix_map['present'][target_png]
            elif target_tense == 'future':
                res = 'வரு' + self.full_suffix_map['future'][target_png]
            return res + ('ா' if is_question else '')

        # Handle Irregular Root: செல் / செ
        if clean_verb.startswith('செ') and not any(x in clean_verb for x in ['வரு', 'இரு', 'வந்', 'வா']):
            if target_tense == 'past':
                if target_png == 'FirstPerson': res = 'சென்றேன்'
                elif target_png == 'Fem': res = 'சென்றாள்'
                elif target_png == 'Masc': res = 'சென்றான்'
                elif target_png == 'Honorific': res = 'சென்றார்'
                elif target_png == 'Plural': res = 'சென்றார்கள்'
                elif target_png == 'NeutPlural': res = 'சென்றன'
                else: res = 'சென்றது'
            elif target_tense == 'present':
                res = 'செல்' + self.full_suffix_map['present'].get(target_png, 'கிறது')
            elif target_tense == 'future':
                res = 'செல்' + self.full_suffix_map['future'].get(target_png, 'உம்')
            return res + ('ா' if is_question else '')


        # Handle Irregular Root: இரு
        if 'இரு' in clean_verb:
            if target_tense == 'past':
                res = 'இருந்தன' if target_png == 'NeutPlural' else 'இருந்த' + self.png_suffix_only[target_png] if target_png != 'Neut' else 'இருந்தது'
            elif target_tense == 'present':
                res = 'இருக்கி' + self.full_suffix_map['present'][target_png]
            return res + ('ா' if is_question else '')

        # Regular Verb Logic
        suffixes = ['கின்றன', 'ார்கள்', 'ீர்கள்', 'கிறேன்', 'கிறது', 'தேன்', 'து', 'ான்', 'ாள்', 'ன', 'ார்', 'ேன்', 'ோம்', 'வேன்', 'வான்', 'வாள்', 'வார்கள்', 'உம்', 'கிறான்', 'கிறாள்', 'கிறார்', 'கிறார்கள්']
        suffixes = sorted(suffixes, key=len, reverse=True)
        stem_without_png = clean_verb
        for s in suffixes:
            if clean_verb.endswith(s):
                stem_without_png = clean_verb[:-len(s)]
                break

        # --- ADDED: Use root for tense changes ---
        if target_tense != current_tense:
            stem_without_png = self.verb_root_map.get(stem_without_png, stem_without_png)

        if target_tense == current_tense:
            # Swap only PNG within the same tense
            if current_tense == 'past':
                res = stem_without_png + self.png_suffix_only.get(target_png, 'து')
            elif current_tense == 'present':
                res = stem_without_png + self.full_suffix_map['present'].get(target_png, 'கிறது')
            elif current_tense == 'future':
                res = stem_without_png + self.full_suffix_map['future'].get(target_png, 'உம்')
            else:
                res = stem_without_png + 'து'
        else:
            res = stem_without_png + self.full_suffix_map[target_tense].get(target_png, 'து')

        return res + ('ா' if is_question else '')

        return word1 + " " + word2

    def process_sentence(self, text, pronoun_context=None):
        # --- Rule 13 Spelling Correction ---
        for misspelled, correct in self.spelling_corrections.items():
            if misspelled in text:
                return {
                    "Original": text,
                    "Suggestion": text.replace(misspelled, correct),
                    "Reason": f"இலக்கணப் பிழை: '{misspelled}' என்பது '{correct}' என்று சரியாக எழுத வேண்டும்."
                }
        
        if pronoun_context is None:
            pronoun_context = {}
        
        if self.nlp is None:
            offline_result = self.offline_rule_check(text)
            if offline_result:
                return offline_result
            return None
        
        doc = self.nlp(text)
        all_words = [w for sent in doc.sentences for w in sent.words]
        
        for sent in doc.sentences:
            subject = None
            all_verbs = [w for w in sent.words if w.upos in ['VERB', 'AUX']]
            
            # --- Rule 7 Complex Subject Detection (Dual subjects with उम्/உம्) ---
            um_subjects = []
            for i, word in enumerate(sent.words):
                # Check if word ends with um marker (u-vowel + ma + virama)
                word_has_um = word.text.endswith('ும்')
                if not word_has_um:
                    # Also check with Tamil letter U representation
                    word_has_um = word.text.endswith('உம்')
                if not word_has_um:
                    word_has_um = word.text.endswith('उम्')
                
                # Check if next word is a particle containing um marker
                next_has_um = False
                if i < len(sent.words) - 1:
                    next_word = sent.words[i+1]
                    # Check if next word is PART and contains u-vowel or u-letter
                    if next_word.upos == 'PART':
                        # Check for both u-vowel and u-letter forms
                        if 'ு' in next_word.text or 'உ' in next_word.text:
                            next_has_um = True
                
                if (word_has_um or next_has_um) and word.upos in ['PROPN', 'NOUN', 'PRON', 'ADJ']:
                    um_subjects.append(word)
            
            um_texts = [w.text for w in um_subjects]
            um_count = len(set(um_texts))
            
            if um_count >= 2:
                # Multiple subjects with उम्/உம् marker = Plural form
                target_png_override = 'Plural'
                subject = um_subjects[0]
            else:
                target_png_override = None
                for word in sent.words:
                    if word.upos in ['NOUN', 'PRON', 'PROPN'] and 'Case=Gen' not in str(word.feats):
                        subject = word
                        break
            
            # Check for number agreement
            if subject:
                subject_index = sent.words.index(subject)
                has_num = any(w.upos == 'NUM' for w in sent.words[:subject_index])
                if has_num:
                    plural_png = 'NeutPlural' if self.get_png_info(subject) == 'Neut' else 'Plural'
                    plural_subject = self.fix_noun_predicate(subject.text, plural_png)
                    if plural_subject != subject.text:
                        suggestion = text.replace(subject.text, plural_subject)
                        for verb in all_verbs:
                            current_tense = self.detect_tense(verb.text)
                            plural_verb = self.conjugate_verb(verb.text, current_tense, plural_png, current_tense)
                            suggestion = suggestion.replace(verb.text, plural_verb)
                        return {
                            "Original": text,
                            "Suggestion": suggestion,
                            "Reason": f"எண்ணிக்கை ஒப்பந்தம்: எண்ணுடன் பயனிலை மற்றும் வினை பன்மை வடிவமாக அமைய வேண்டும்."
                        }
                
                # Handle plural subjects with உம्/உம् marker (without numerical adjective)
                if target_png_override == 'Plural' and all_verbs:
                    # Check if verb is singular
                    for verb in all_verbs:
                        current_tense = self.detect_tense(verb.text)
                        # Only suggest if verb is singular (Pure Tamil forms):
                        # ான் = ா (U+0BBE) + ன (U+0BA9) + ் (U+0BCD)
                        # াள் = ा (U+0BBE) + ள (U+0BB3) + ் (U+0BCD)
                        # து = த (U+0BA4) + ு (U+0BC1)
                        if verb.text.endswith('\u0BBE\u0BA9\u0BCD') or verb.text.endswith('\u0BBE\u0BB3\u0BCD') or verb.text.endswith('\u0BA4\u0BC1'):
                            plural_verb = self.conjugate_verb(verb.text, current_tense, 'Plural', current_tense)
                            if verb.text != plural_verb:
                                suggestion = text.replace(verb.text, plural_verb)
                                return {
                                    "Original": text,
                                    "Suggestion": suggestion,
                                    "Reason": f"பன்மை வினைச்சொல் மாற்றம्: இரண்டு அல்லது அதற்கு மேலான உயர்திணை பயனிலைகளுடன் வினையும் பன்மை வடிவத்தில் அமைய வேண்டும्।"
                                }
            
            # --- Rule 3 Mayangoligal Detection ---
            for w in sent.words:
                if w.text in self.mayangoli_pairs:
                    return {
                        "Original": text,
                        "Suggestion": text.replace(w.text, self.mayangoli_pairs[w.text]),
                        "Reason": f"மயங்கொலிப் பிழை: சூழலுக்கு ஏற்ப '{w.text}' என்பது '{self.mayangoli_pairs[w.text]}' என மாற வேண்டும்."
                    }

            # --- Rule 9 Adjective Agreement ---
            for i in range(len(sent.words)-1):
                if sent.words[i].text in self.wrong_adjectives and sent.words[i+1].upos in ['NOUN', 'PROPN']:
                    correct_adj = self.wrong_adjectives[sent.words[i].text]
                    return {
                        "Original": text,
                        "Suggestion": text.replace(sent.words[i].text, correct_adj),
                        "Reason": f"பெயரடைப் பிழை: '{sent.words[i].text}' என்பது தகுதியான பெயரடையாகிய '{correct_adj}' என மாற வேண்டும்."
                    }

            # --- EARLY TENSE CONSISTENCY CHECK (even without subject) ---
            # Check for time keyword + tense mismatch before subject requirement
            for verb in all_verbs:
                current_tense = self.detect_tense(verb.text)
                has_past_keyword = any(kw in text for kw in ['நேற்று', 'சென்ற', 'முன்பு', 'கடந்த', 'முன்னர்'])
                has_future_keyword = any(kw in text for kw in ['நாளை', 'இனிமேல்', 'பிறகு', 'அடுத்த'])
                
                # Past keyword with future tense = ERROR
                if has_past_keyword and current_tense == 'future':
                    target_tense = 'past'
                    suggestion = self.conjugate_verb(verb.text, target_tense, 'Masc', current_tense)
                    if verb.text != suggestion:
                        return {
                            "Original": text,
                            "Suggestion": text.replace(verb.text, suggestion),
                            "Reason": f"கால வழு: கடந்தகால அர்த்தம் கொண்ட வினைச்சொல்லுடன் வினைமுற்று '{suggestion}' என அமைய வேண்டும்."
                        }
                
                # Future keyword with past tense = ERROR
                if has_future_keyword and current_tense == 'past':
                    target_tense = 'future'
                    suggestion = self.conjugate_verb(verb.text, target_tense, 'Masc', current_tense)
                    if verb.text != suggestion:
                        return {
                            "Original": text,
                            "Suggestion": text.replace(verb.text, suggestion),
                            "Reason": f"கால வழு: எதிர்கால அர்த்தம் கொண்ட வினைச்சொல்லுடன் வினைமுற்று '{suggestion}' என அமைய வேண்டும்."
                        }

            if subject and all_verbs:
                target_png = target_png_override if target_png_override else self.get_png_info(subject)
                
                # --- ADDED: Check pronoun context for multi-sentence agreement ---
                # If subject is a pronoun we saw before, use its tracked PNG
                if subject.text in pronoun_context:
                    target_png = pronoun_context[subject.text]

                for verb in all_verbs:
                    # 1. Case and Sandhi
                    for word in sent.words:
                        if word.upos in ['NOUN', 'PROPN'] and word.id != subject.id:
                            corrected_noun = self.fix_case_marking(word, verb)
                            if word.text != corrected_noun:
                                # Simplified: just replace the noun, skip sandhi processing for now
                                suggestion_text = text.replace(word.text, corrected_noun)
                                reason = f"உருபேற்று விதியுடன் '{word.text}' என்பது '{corrected_noun}' என மாற வேண்டும்."
                                
                                return {
                                    "Original": text,
                                    "Suggestion": suggestion_text,
                                    "Reason": reason
                                }

                    # --- Rule 4 Semantic incompatibility check ---
                    for word in sent.words:
                        if word.text in self.semantic_map:
                            semantic_info = self.semantic_map[word.text]
                            if semantic_info['verb'] in verb.text:
                                suggestion_text = text.replace(word.text + " " + verb.text, semantic_info['suggestion'])
                                return {
                                    "Original": text,
                                    "Suggestion": suggestion_text,
                                    "Reason": f"பொருண்மைப் பிழை: '{word.text}' என்பது '{verb.text}' இயலாத ஒன்று. சரியான வடிவம்: '{semantic_info['suggestion']}'"
                                }


                    # 2. PNG and Tense
                    current_tense = self.detect_tense(verb.text)
                    target_tense = current_tense
                    time_keyword = None
                    for word in all_words:
                        for t, keys in self.time_keywords.items():
                            if word.text in keys: 
                                target_tense = t
                                time_keyword = word.text

                    # Rule 5 & Rule 12 Multi-clause tense consistency check
                    if any(kw in text for kw in ['நாளை', 'இனிமேல்', 'பிறகு', 'அடுத்த']) and current_tense == 'past':
                        target_tense = 'future'
                    if any(kw in text for kw in ['நேற்று', 'சென்ற', 'முன்பு', 'கடந்த', 'முன்னர்']) and current_tense == 'future':
                        target_tense = 'past'

                    suggestion = self.conjugate_verb(verb.text, target_tense, target_png, current_tense)
                    if verb.text != suggestion:
                        if time_keyword:
                            reason = f"கால வழு: '{time_keyword}' என்பது காலத்தைக் குறிப்பதால் வினைமுற்று '{suggestion}' என அமைய வேண்டும்."
                        elif target_png_override == 'Plural':
                            reason = f"எழுவாய் ஒப்பந்தம்: ஒன்றுக்கும் மேற்பட்ட எழுவாய்கள் (ராமும் சீதையும்...) வந்திருப்பதால் வினைமுற்று பன்மையாக '{suggestion}' என அமைய வேண்டும்."
                        else:
                            reason = f"எழுவாய் '{subject.text}' ({self.png_names[target_png]}) என்பதால் வினைமுற்று '{suggestion}' என அமைய வேண்டும்."
                            
                        return {
                            "Original": text,
                            "Suggestion": text.replace(verb.text, suggestion),
                            "Reason": reason
                        }

            elif subject and not all_verbs:
                last_word = sent.words[-1]
                if last_word.upos in ['NOUN', 'PROPN', 'ADJ'] and last_word.id != subject.id:
                    target_png = target_png_override if target_png_override else self.get_png_info(subject)
                    corrected_noun = self.fix_noun_predicate(last_word.text, target_png)
                    if last_word.text != corrected_noun:
                        if target_png_override == 'Plural':
                            reason = f"எழுவாய் ஒப்பந்தம்: பல எழுவாய்கள் இருப்பதால் பயனிலை '{corrected_noun}' என அமைய வேண்டும்."
                        else:
                            reason = f"எழுவாய் '{subject.text}' {self.png_names[target_png]} என்பதால், பயனிலை '{corrected_noun}' என அமைய வேண்டும்."
                        return {
                            "Original": text,
                            "Suggestion": text.replace(last_word.text, corrected_noun),
                            "Reason": reason
                        }

            # --- Rule 1 Sandhi execution across sentence neighbors ---
            # DISABLED: Sandhi rules causing script mixing issues  
            # TODO: Implement proper sandhi without mixing Tamil and Devanagari
            # for i in range(len(sent.words) - 1):
            #     w1, w2 = sent.words[i].text, sent.words[i+1].text
            #     sandhi_phrase = self.apply_full_sandhi(w1, w2)
            #     if sandhi_phrase != w1 + " " + w2:
            #         return {
            #             "Original": text,
            #             "Suggestion": text.replace(w1 + " " + w2, sandhi_phrase),
            #             "Reason": f"சந்தி விதியின்படி (வல்லெழுத்து மிகல்) '{w1} {w2}' என்பது '{sandhi_phrase}' என மாற வேண்டும்."
            #         }

            # --- Rule 5 Numerical Adjectives (ஒரு/ஓர், அது/அஃது, இது/இஃது) ---
            for i in range(len(sent.words) - 1):
                w1, w2 = sent.words[i].text, sent.words[i+1].text
                starts_with_vowel = w2[0] in self.tamil_vowels
                
                # ஒரு -> ஓர் before vowel
                if w1 == 'ஒரு' and starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('ஒரு ' + w2, 'ஓர் ' + w2),
                        "Reason": f"எண் பெயரடை விதி: உயிர் எழுத்தின் முன் 'ஒரு' என்பது 'ஓர்' என இருக்க வேண்டும்."
                    }
                # ஓர் -> ஒரு before consonant
                if w1 == 'ஓர்' and not starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('ஓர் ' + w2, 'ஒரு ' + w2),
                        "Reason": f"எண் பெயரடை விதி: மெய் எழுத்தின் முன் 'ஓர்' என்பது 'ஒரு' என இருக்க வேண்டும்."
                    }
                # அது -> அஃது before vowel
                if w1 == 'அது' and starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('அது ' + w2, 'அஃது ' + w2),
                        "Reason": f"சுட்டுப் பெயர் விதி: உயிர் எழுத்தின் முன் 'அது' என்பது 'அஃது' என இருக்க வேண்டும்."
                    }
                # அஃது -> அது before consonant
                if w1 == 'அஃது' and not starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('அஃது ' + w2, 'அது ' + w2),
                        "Reason": f"சுட்டுப் பெயர் விதி: மெய் எழுத்தின் முன் 'அஃது' என்பது 'அது' என இருக்க வேண்டும்."
                    }
                # இது -> இஃது before vowel
                if w1 == 'இது' and starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('இது ' + w2, 'இஃது ' + w2),
                        "Reason": f"சுட்டுப் பெயர் விதி: உயிர் எழுத்தின் முன் 'இது' என்பது 'இஃது' என இருக்க வேண்டும்."
                    }
                # இஃது -> இது before consonant
                if w1 == 'இஃது' and not starts_with_vowel:
                    return {
                        "Original": text,
                        "Suggestion": text.replace('இஃது ' + w2, 'இது ' + w2),
                        "Reason": f"சுட்டுப் பெயர் விதி: மெய் எழுத்தின் முன் 'இஃது' என்பது 'இது' என இருக்க வேண்டும்."
                    }

            # --- COMPOUND WORD JOINING (Sandhi vallinam doubling) ---
            # When word1 ends with 'ை' (ai) and word2 starts with vallinam (க, ச, த, ப)
            # They should be joined with doubled vallinam: வாழை + பழம् -> வாழைப्पழम्
            for i in range(len(sent.words) - 1):
                w1, w2 = sent.words[i].text, sent.words[i+1].text
                
                # Check if word1 ends with 'ை' (ai vowel = U+0BC8)
                if w1.endswith('\u0BC8'):
                    # Check if word2 starts with vallinam (க, ச, த, ப)
                    # Use Tamil characters: consonant + virama (U+0BCD) + consonant (no space)
                    vallinams = {
                        'க': 'க\u0BCDக',  
                        'ச': 'ச\u0BCDச',  
                        'த': 'த\u0BCDத',  
                        'ப': 'ப\u0BCDப'   
                    }
                    for single, doubled in vallinams.items():
                        if w2.startswith(single):
                            # Form the compound word by removing the space and doubling the vallinam
                            compound = w1 + doubled + w2[1:]
                            return {
                                "Original": text,
                                "Suggestion": text.replace(w1 + " " + w2, compound),
                                "Reason": f"சந्தி விதி (வல்லெழுத்து மிகல்): '{w1} {w2}' என்பது '{compound}' என ஒன்றாக இணைய வேண்டும்."
                            }

        return None

    def process(self, text):
        """Processes paragraph by splitting into sentences and processing each, with context tracking"""
        sentences = self.extract_sentences(text)
        corrected_sentences = []
        all_reasons = []
        has_changes = False
        # Track pronoun info from previous sentences for multi-sentence agreement
        pronoun_context = {}  # {'அவள்': 'Fem', 'அவை': 'NeutPlural', etc.}

        for sentence in sentences:
            current_sent = sentence
            sent_reasons = []
            max_sent_iters = 10
            iters = 0
            
            # First pass: extract pronouns from current sentence to build context
            for pronoun, png_type in self.offline_pronoun_map.items():
                if pronoun in current_sent:
                    pronoun_context[pronoun] = png_type
            
            while iters < max_sent_iters:
                result = self.process_sentence(current_sent, pronoun_context)
                if not result:
                    break
                
                new_sent = result['Suggestion']
                if new_sent == current_sent:
                    break
                
                current_sent = new_sent
                if result['Reason'] not in sent_reasons:
                    sent_reasons.append(result['Reason'])
                iters += 1
                has_changes = True
                # CRITICAL: For now, process ONE correction at a time to avoid cascading issues
                break
            
            corrected_sentences.append(current_sent)
            all_reasons.extend(sent_reasons)

        if has_changes:
            return {
                "Original": text,
                "Suggestion": ". ".join(corrected_sentences) + ".",
                "Reason": list(set(all_reasons))
            }
        return None

    def extract_sentences(self, text):
        """Extract sentences from text"""
        # Replace common sentence terminators with a delimiter
        text = text.replace('।', '|').replace('॥', '|').replace('!', '|').replace('?', '|').replace('.', '|')
        # Split by the delimiter and filter empty strings
        sentences = [s.strip() for s in text.split('|') if s.strip() and len(s.strip()) > 2]
        # If no sentences found, return the original text as one sentence
        if not sentences:
            sentences = [text.strip()]
        return sentences

    def calculate_word_frequencies(self, sentences):
        """Calculate frequency of words in the text"""
        word_freq = {}
        total_words = 0

        for sentence in sentences:
            words = sentence.split()
            total_words += len(words)
            for word in words:
                # Remove punctuation
                word = re.sub(r'[.।॥!?!\-—–]', '', word)
                if word and word not in self.tamil_stop_words:
                    word_freq[word] = word_freq.get(word, 0) + 1

        # Normalize frequencies
        if total_words > 0:
            for word in word_freq:
                word_freq[word] = word_freq[word] / total_words

        return word_freq

    def score_sentences(self, sentences, word_freq):
        """Score sentences based on word frequencies - extractive summarization"""
        sentence_scores = []

        for sentence in sentences:
            words = sentence.split()
            score = 0
            word_count = 0

            for word in words:
                # Remove punctuation
                clean_word = re.sub(r'[.।॥!?!\-—–]', '', word)
                if clean_word and clean_word not in self.tamil_stop_words:
                    score += word_freq.get(clean_word, 0)
                    word_count += 1

            # Average score per word to account for sentence length
            if word_count > 0:
                score = score / word_count
            else:
                score = 0

            # Convert to probability (0-1 range)
            probability = min(score * 2, 1.0)  # Scale up and cap at 1.0
            sentence_scores.append({
                'sentence': sentence,
                'score': score,
                'probability': round(probability, 3)
            })

        return sentence_scores

    def extract_summary(self, text, compression_ratio=0.4):
        """Extract summary using extractive method with probability values"""
        if not text or len(text.strip()) == 0:
            return None

        sentences = self.extract_sentences(text)
        
        if len(sentences) <= 1:
            return {
                'original_sentences': len(sentences),
                'summary_sentences': sentences,
                'summary': text,
                'with_scores': [{'sentence': text, 'probability': 1.0}],
                'method': 'extractive'
            }

        word_freq = self.calculate_word_frequencies(sentences)
        sentence_scores = self.score_sentences(sentences, word_freq)

        # Sort by score and select top sentences
        num_sentences = max(1, int(len(sentences) * compression_ratio))
        top_sentences = sorted(sentence_scores, key=lambda x: x['score'], reverse=True)[:num_sentences]

        # Maintain original order
        summary_with_scores = sorted(
            [s for s in sentence_scores if s in top_sentences],
            key=lambda x: sentence_scores.index(x)
        )

        summary_text = ' '.join([s['sentence'] for s in summary_with_scores])

        return {
            'original_sentences': len(sentences),
            'summary_sentences': [s['sentence'] for s in summary_with_scores],
            'summary': summary_text,
            'with_scores': summary_with_scores,
            'method': 'extractive'
        }

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Initialize the engine
engine = GoTamilUltimateEngine()

@app.route('/api/check-grammar', methods=['POST'])
def check_grammar():
    try:
        data = request.json
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'உரை உள்ளிடவும்'}), 400
        
        original_text = text
        current_text = text
        reasons = []
        
        max_iterations = 50
        iterations = 0
        
        while iterations < max_iterations:
            result = engine.process(current_text)
            if not result:
                break
                
            new_text = result['Suggestion']
            if new_text == current_text:
                break
                
            current_text = new_text
            if result['Reason'] not in reasons:
                reasons.append(result['Reason'])
            iterations += 1
        
        if current_text != original_text:
            if isinstance(reasons, list):
                reasons_list = reasons
            else:
                reasons_list = [reasons]
            
            reasons_html = "<ul>" + "".join(f"<li>{r}</li>" for r in reasons_list) + "</ul>"
            return jsonify({
                'status': 'error',
                'original': original_text,
                'suggestion': current_text,
                'reason': reasons_html
            }), 200
        else:
            return jsonify({
                'status': 'success',
                'message': '✅ எந்த பிழையும் கண்டறியப்படவில்லை. உள்ளூர் சரிபார்ப்புகள் இயங்குகின்றன.'
            }), 200
    except Exception as e:
        return jsonify({'error': f'பிழை: {str(e)}'}), 500

@app.route('/api/summarize', methods=['POST'])
def summarize():
    try:
        text = ''
        
        # Check if file is uploaded
        if 'file' in request.files:
            file = request.files['file']
            if file and file.filename != '':
                # Read file content
                try:
                    text = file.read().decode('utf-8')
                except:
                    text = file.read().decode('utf-8', errors='ignore')
        
        # Check if text is provided in request
        if not text:
            data = request.json or {}
            text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'உரை அல்லது கோப்பை உள்ளிடவும்'}), 400
        
        # Get compression ratio from request (default 0.4)
        compression_ratio = 0.4
        if request.json and 'compression_ratio' in request.json:
            try:
                compression_ratio = float(request.json['compression_ratio'])
                compression_ratio = max(0.1, min(compression_ratio, 0.9))
            except:
                pass
        
        result = engine.extract_summary(text, compression_ratio)
        
        # Get top keywords
        word_freq = engine.calculate_word_frequencies(engine.extract_sentences(text))
        top_keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
        keywords = [k for k, v in top_keywords]
        
        if result:
            return jsonify({
                'status': 'success',
                'original_text': text,
                'original_sentences': result['original_sentences'],
                'summary': result['summary'],
                'summary_with_probabilities': result['with_scores'],
                'keywords': keywords,
                'method': result['method'],
                'message': '✅ சுருக்கம் வெற்றிகரமாக தொகுக்கப்பட்டது'
            }), 200
        else:
            return jsonify({'error': 'சுருக்கத்தை செயல்படுத்த முடியவில்லை'}), 500
    
    except Exception as e:
        return jsonify({'error': f'பிழை: {str(e)}'}), 500

if __name__ == '__main__':
    print("\n" + "="*50)
    print("TAMIL LINGUISTIC ENGINE API (VER 18.0)")
    print("="*50)
    print("Flask server starting on http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=False, port=5000)
