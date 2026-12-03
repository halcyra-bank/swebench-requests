#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

print("Testing the exact scenario from the PR description...")
print("=" * 60)

# Test case 1: This should work (string method)
print("\nTest 1: Using string method (should work)")
try:
    files = {'file': open('/usr/bin/diff', 'rb')}
    response = requests.request(method='POST', url='http://httpbin.org/post', files=files)
    print("✓ Test 1 PASSED")
    files['file'].close()
except Exception as e:
    print(f"✗ Test 1 FAILED: {e}")
    if 'file' in locals() and 'file' in files:
        files['file'].close()

# Test case 2: This should now work with our fix (unicode method)
print("\nTest 2: Using unicode method (should now work with fix)")
try:
    files = {'file': open('/usr/bin/diff', 'rb')}
    response = requests.request(method=u'POST', url='http://httpbin.org/post', files=files)
    print("✓ Test 2 PASSED - Unicode method now works!")
    files['file'].close()
except Exception as e:
    print(f"✗ Test 2 FAILED: {e}")
    if 'file' in locals() and 'file' in files:
        files['file'].close()

print("\n" + "=" * 60)
print("Testing completed!")
