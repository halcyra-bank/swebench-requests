#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, '/testbed')

from requests.utils import to_native_string

print("Python version:", sys.version)

# Test cases
test_cases = [
    (b'GET', 'GET'),
    (b'POST', 'POST'),
    (b'PUT', 'PUT'),
    (b'DELETE', 'DELETE'),
    ('GET', 'GET'),  # Already a string
    ('POST', 'POST'),  # Already a string
]

print("\nTesting to_native_string function:")
for input_val, expected in test_cases:
    result = to_native_string(input_val)
    status = "✓" if result == expected else "✗"
    print(f"{status} Input: {repr(input_val):20} -> Output: {repr(result):20} (Expected: {repr(expected)})")

# Test the actual Session.request method
print("\nTesting Session.request with binary method:")
from requests import Session

session = Session()

# This should work now with binary string method
try:
    # We'll just test that the method gets converted properly
    # without actually making a request
    import requests.sessions
    import inspect

    # Get the source code to verify our change
    source = inspect.getsource(requests.sessions.Session.request)
    if 'to_native_string(method)' in source:
        print("✓ Fix verified: to_native_string is used for method conversion")
    else:
        print("✗ Fix not found: to_native_string not in source")
except Exception as e:
    print(f"Error during verification: {e}")
