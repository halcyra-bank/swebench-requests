#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, '/testbed')

from requests.compat import builtin_str

print("Testing builtin_str with edge cases:")
print()

test_cases = [
    (b'GET', "b'GET'"),
    ('GET', 'GET'),
    (None, 'None'),
    (42, '42'),
    (3.14, '3.14'),
]

for input_val, expected in test_cases:
    try:
        result = builtin_str(input_val)
        status = "✓" if str(result) == expected else "✗"
        print(f"{status} Input: {repr(input_val):20} -> Output: {repr(result):20} (Expected: {repr(expected)})")
    except Exception as e:
        print(f"✗ Input: {repr(input_val):20} -> ERROR: {e}")

print()
print("Note: builtin_str is just str in Python 3, so it converts everything to string representation")
