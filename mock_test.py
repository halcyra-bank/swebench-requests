import requests
from unittest.mock import patch

proxies = {
    'http': 'http://your_proxy_here',
    'https': 'http://your_proxy_here',
}

def mock_get(*args, **kwargs):
    class MockResponse:
        def __init__(self, status_code):
            self.status_code = status_code

    if kwargs.get('proxies'):
        return MockResponse(407)
    return MockResponse(200)

with patch('requests.get', side_effect=mock_get):
    r = requests.get('https://example.org/', proxies=proxies)
    print(r.status_code)
