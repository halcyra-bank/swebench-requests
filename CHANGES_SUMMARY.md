# Summary of Changes to Fix Unicode Method Names Issue

## Problem
In Python 2.7, when a unicode string was passed as the `method` parameter (e.g., `method=u'POST'`), it caused a `UnicodeDecodeError` because the method was not being converted to a regular string before being used in HTTP operations.

## Root Cause
The issue occurred in two places:
1. `requests/sessions.py` line 313: `method.upper()` was called directly on the method parameter
2. `requests/models.py` line 310: `self.method.upper()` was called in the `prepare_method` function

In Python 2, when `.upper()` is called on a unicode string, it returns a unicode string. When this unicode string is passed to the underlying HTTP library (httplib), it causes encoding issues.

## Solution
Convert the method to a regular string using `builtin_str()` before calling `.upper()`:

1. **requests/sessions.py**:
   - Added `builtin_str` to the imports from `compat`
   - Changed `method.upper()` to `builtin_str(method).upper()`

2. **requests/models.py**:
   - Changed `self.method.upper()` to `builtin_str(self.method).upper()`

The `builtin_str` function from `requests.compat` ensures Python 2/3 compatibility:
- In Python 2: `builtin_str` is the regular `str` type, converting unicode to str
- In Python 3: `builtin_str` is the same as `str`, so no conversion is needed

## Files Modified
1. `requests/sessions.py` - Line 14 (import) and Line 313 (fix)
2. `requests/models.py` - Line 310 (fix)

## Testing
All tests pass, including:
- String method parameters
- Unicode method parameters
- Request creation
- PreparedRequest creation
- Session.request() calls
