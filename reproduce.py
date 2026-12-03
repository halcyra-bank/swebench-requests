import requests

proxies = {
    'http': 'http://your_proxy_here',
    'https': 'http://your_proxy_here',
}

r = requests.get('https://example.org/', proxies=proxies)  # You will need a proxy to test with, I am using a paid service.
print(r.status_code)
