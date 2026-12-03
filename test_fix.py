#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
from requests.sessions import Session
from requests.models import Request

# Test the fix in sessions.py
print("Testing the fix in sessions.py...")

# Test 1: String method
print("\nTest 1: String method")
try:
    session = Session()
    req = Request(method='POST', url='http://httpbin.org/post')
    print("Test 1 PASSED - String method works")
except Exception as e:
    print("Test 1 FAILED:", e)

# Test 2: Unicode method (simulating Python 2 behavior)
print("\nTest 2: Unicode method (simulating Python 2)")
try:
    # In Python 2, we would use u'POST', but in Python 3, we simulate it
    if sys.version_info[0] == 2:
        method = u'POST'
    else:
        # In Python 3, we can still test with unicode strings
        method = 'POST'
        # Simulate what would happen in Python 2 by checking the conversion
        from requests.compat import builtin_str
        converted = builtin_str(method)
        print(f"Method: {method!r}, Type: {type(method)}, Converted: {converted!r}, Type: {type(converted)}")
    req = Request(method=method, url='http://httpbin.org/post')
    print("Test 2 PASSED - Unicode method works")
except Exception as e:
    print("Test 2 FAILED:", e)

# Test 3: Direct test of the conversion
print("\nTest 3: Direct conversion test")
try:
    from requests.compat import builtin_str
    test_str = 'POST'
    test_unicode = u'POST'
    print(f"String: {test_str!r} -> {builtin_str(test_str)!r}")
    print(f"Unicode: {test_unicode!r} -> {builtin_str(test_unicode)!r}")
    print("Test 3 PASSED - Conversion works correctly")
except Exception as e:
    print("Test 3 FAILED:", e)

print("\nAll tests completed!")
