#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re

with open('backend.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

line512 = lines[511]
print('Line 512 string:')
print(repr(line512))
print()
print('Character codes in the endswith calls:')
matches = re.findall(r"endswith\('([^']+)'\)", line512)
for match in matches:
    codes = [hex(ord(c)) for c in match]
    print(f'  {match!r} -> {codes}')
