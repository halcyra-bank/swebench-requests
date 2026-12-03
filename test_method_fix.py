#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, '/testbed')

from requests.sessions import Session
from requests.models import PreparedRequest
from unittest.mock import Mock, patch

print("Python version:", sys.version)

# Test that the method is properly converted from binary string
def test_binary_method_conversion():
    """Test that binary method strings are properly converted to native strings."""

    session = Session()

    # Create a mock adapter to avoid actual network requests
    mock_adapter = Mock()
    mock_adapter.send = Mock(return_value=Mock(status_code=200, headers={}, raw=Mock()))

    session.mount('http://', mock_adapter)

    # Test with binary string method (simulating what neutronclient does)
    test_cases = [
        (b'GET', 'GET'),
        (b'POST', 'POST'),
        (b'PUT', 'PUT'),
        (b'DELETE', 'DELETE'),
        ('GET', 'GET'),  # Regular string should still work
        ('POST', 'POST'),
    ]

    for input_method, expected_method in test_cases:
        # Create a PreparedRequest with the method
        req = PreparedRequest()
        req.method = input_method
        req.url = 'http://example.com'
        req.headers = {}
        req.body = None

        # Mock the adapter's send to capture the request
        captured_request = None
        def capture_send(request, **kwargs):
            nonlocal captured_request
            captured_request = request
            return Mock(status_code=200, headers={}, raw=Mock())

        mock_adapter.send = capture_send

        # This should convert the method properly
        try:
            session.send(req)
            # Check that the method was properly converted
            if captured_request:
                result_method = captured_request.method
                status = "✓" if result_method == expected_method else "✗"
                print(f"{status} Input: {repr(input_method):20} -> Output: {repr(result_method):20} (Expected: {repr(expected_method)})")
                if result_method != expected_method:
                    print(f"  ERROR: Method was not converted correctly!")
                    return False
        except Exception as e:
            print(f"✗ Input: {repr(input_method):20} -> ERROR: {e}")
            return False

    print("\n✓ All tests passed!")
    return True

if __name__ == '__main__':
    success = test_binary_method_conversion()
    sys.exit(0 if success else 1)
