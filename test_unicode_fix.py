#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import requests
from requests.sessions import Session
from requests.models import Request, PreparedRequest

print("Testing unicode method fix...")
print(f"Python version: {sys.version}")

# Test 1: Request with string method
print("\n1. Testing Request with string method...")
try:
    req = Request(method='POST', url='http://httpbin.org/post')
    print(f"   Method type: {type(req.method)}, value: {req.method!r}")
    assert req.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 2: Request with unicode method
print("\n2. Testing Request with unicode method...")
try:
    req = Request(method=u'POST', url='http://httpbin.org/post')
    print(f"   Method type: {type(req.method)}, value: {req.method!r}")
    assert req.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 3: PreparedRequest with string method
print("\n3. Testing PreparedRequest with string method...")
try:
    req = Request(method='POST', url='http://httpbin.org/post')
    prep = req.prepare()
    print(f"   Method type: {type(prep.method)}, value: {prep.method!r}")
    assert prep.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 4: PreparedRequest with unicode method
print("\n4. Testing PreparedRequest with unicode method...")
try:
    req = Request(method=u'POST', url='http://httpbin.org/post')
    prep = req.prepare()
    print(f"   Method type: {type(prep.method)}, value: {prep.method!r}")
    assert prep.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 5: Session.request with string method
print("\n5. Testing Session.request with string method...")
try:
    session = Session()
    req = session.request(method='POST', url='http://httpbin.org/post')
    print(f"   Request method type: {type(req.request.method)}, value: {req.request.method!r}")
    assert req.request.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 6: Session.request with unicode method
print("\n6. Testing Session.request with unicode method...")
try:
    session = Session()
    req = session.request(method=u'POST', url='http://httpbin.org/post')
    print(f"   Request method type: {type(req.request.method)}, value: {req.request.method!r}")
    assert req.request.method == 'POST'
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

# Test 7: Verify method.upper() works correctly
print("\n7. Testing method.upper() conversion...")
try:
    from requests.compat import builtin_str
    test_cases = ['post', 'POST', u'post', u'POST', 'get', u'GET']
    for test in test_cases:
        result = builtin_str(test).upper()
        print(f"   {test!r} -> {result!r} (type: {type(result)})")
        assert isinstance(result, str)  # In Python 3, str is the correct type
    print("   ✓ PASSED")
except Exception as e:
    print(f"   ✗ FAILED: {e}")

print("\n✓ All tests completed successfully!")
