#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
print("Python version:", sys.version)

# Test the issue
method = b'GET'
print("Original method:", repr(method))

# Simulate what builtin_str does
builtin_str = str
converted_method = builtin_str(method)
print("After builtin_str:", repr(converted_method))

# This is what should happen
expected = "GET"
print("Expected:", repr(expected))

# Check if they match
print("Match:", converted_method == expected)

# Test with regular string
method2 = 'GET'
converted_method2 = builtin_str(method2)
print("Regular string after builtin_str:", repr(converted_method2))
print("Regular string match:", converted_method2 == expected)
