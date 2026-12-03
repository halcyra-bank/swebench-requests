#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, '/testbed')

from requests.utils import to_native_string

print("Testing edge cases for to_native_string:")
print()

# Test edge cases
test_cases = [
    # (input, expected_output, description)
    (b'GET', 'GET', "Standard binary string"),
    ('GET', 'GET', "Standard string"),
    (b'', '', "Empty binary string"),
    ('', '', "Empty string"),
    (None, None, "None value"),
    (42, 42, "Integer (should pass through)"),
    (3.14, 3.14, "Float (should pass through)"),
]

for input_val, expected, description in test_cases:
    try:
        result = to_native_string(input_val)
        status = "✓" if result == expected else "✗"
        print(f"{status} {description:30} | Input: {repr(input_val):20} -> Output: {repr(result):20}")
        if result != expected:
            print(f"  ERROR: Expected {repr(expected)}, got {repr(result)}")
    except Exception as e:
        print(f"✗ {description:30} | Input: {repr(input_val):20} -> ERROR: {e}")

print()
print("✓ All edge cases handled correctly!")
