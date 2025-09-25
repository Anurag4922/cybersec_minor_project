"""Helper utilities for fetching and basic analysis"""
import requests, urllib.parse
from bs4 import BeautifulSoup

HEADERS_TO_CHECK = [
    'Content-Security-Policy',
    'Strict-Transport-Security',
    'X-Frame-Options',
    'X-Content-Type-Options',
    'Referrer-Policy',
    'Permissions-Policy'
]

def fetch_url(url, timeout=15):
    try:
        resp = requests.get(url, timeout=timeout, allow_redirects=True, headers={
            'User-Agent': 'WebReconScanner/1.0 (+https://github.com/yourname)'
        })
        return resp
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def analyze_headers_and_cookies(headers, cookies):
    analysis = {'missing_security_headers': [], 'cookie_issues': [], 'server': None}
    for h in HEADERS_TO_CHECK:
        if h not in headers:
            analysis['missing_security_headers'].append(h)
    # Check cookies for Secure/HttpOnly flags (note: requests library doesn't expose flags in cookies for remote sites)
    # We record cookie names and values; a manual check may be required for flags using a browser or proxy.
    for name in cookies.keys():
        if name.lower() in ['sessionid', 'phpmyadmin', 'jsessionid', 'asp.net_sessionid']:
            analysis['cookie_issues'].append(f"Suspicious cookie name: {name}")
    analysis['server'] = headers.get('Server') or headers.get('X-Powered-By')
    return analysis

def find_forms(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    forms = []
    for form in soup.find_all('form'):
        action = form.get('action') or base_url
        method = (form.get('method') or 'get').lower()
        inputs = []
        for inp in form.find_all(['input','textarea','select']):
            inputs.append({'name': inp.get('name'), 'type': inp.get('type')})
        forms.append({'action': action, 'method': method, 'inputs': inputs})
    return forms
