#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from backend import GoTamilUltimateEngine

engine = GoTamilUltimateEngine()

# Test what conjugate_verb returns for plural
verb = '\u0bb5\u0ba8\u0bcd\u0ba4\u0bbe\u0ba9\u0bcd'  # வந்தான्
result = engine.conjugate_verb(verb, 'past', 'Plural', 'past')

output = f"Verb: {verb}\nPlural result: {result}\nEnds with ான्: {verb.endswith('ான్')}\n"
sys.stdout.buffer.write(output.encode('utf-8'))
