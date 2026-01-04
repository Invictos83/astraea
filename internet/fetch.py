import requests
from internet.policy import is_allowed

def fetch(url: str):
    if not is_allowed(url):
        raise PermissionError("Blocked")
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.text
