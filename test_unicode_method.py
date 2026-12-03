#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

# Test case 1: This should work (string method)
print("Test 1: Using string method...")
try:
    files = {u'file': open('/usr/bin/diff', 'rb')}
    response = requests.request(method='POST', url='http://httpbin.org/post', files=files)
    print("Test 1 PASSED")
    files[u'file'].close()
except Exception as e:
    print("Test 1 FAILED:", e)

# Test case 2: This should fail with UnicodeDecodeError (unicode method)
print("\nTest 2: Using unicode method...")
try:
    files = {u'file': open('/usr/bin/diff', 'rb')}
    response = requests.request(method=u'POST', url='http://httpbin.org/post', files=files)
    print("Test 2 PASSED")
    files[u'file'].close()
except Exception as e:
    print("Test 2 FAILED:", e)
