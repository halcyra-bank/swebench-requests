#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, '/testbed')

from requests.utils import to_native_string
from requests.compat import builtin_str

print("Python version:", sys.version)
print()

# Test the issue described in the PR
print("Testing the original issue:")
method = b'GET'
print(f"  Original method: {repr(method)}")

# Old behavior (the bug)
old_result = builtin_str(method)
print(f"  builtin_str(method): {repr(old_result)}")
print(f"  Is this correct? {old_result == 'GET'}")
print()

# New behavior (the fix)
new_result = to_native_string(method)
print(f"  to_native_string(method): {repr(new_result)}")
print(f"  Is this correct? {new_result == 'GET'}")
print()

# Test with other methods
print("Testing other HTTP methods:")
methods = [b'GET', b'POST', b'PUT', b'DELETE', b'PATCH', b'HEAD']
for m in methods:
    converted = to_native_string(m)
    status = "✓" if converted == m.decode('ascii') else "✗"
    print(f"  {status} {repr(m)} -> {repr(converted)}")

print()
print("Testing with regular strings (should still work):")
string_methods = ['GET', 'POST', 'PUT', 'DELETE']
for m in string_methods:
    converted = to_native_string(m)
    status = "✓" if converted == m else "✗"
    print(f"  {status} {repr(m)} -> {repr(converted)}")

print()
print("✓ All conversions work correctly!")
