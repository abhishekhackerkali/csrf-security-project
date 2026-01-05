import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

CSRF_KEYWORDS = ['csrf', 'token', '_token', 'authenticity']

def has_csrf_token(form):
    inputs = form.find_all("input")
    for i in inputs:
        name = i.get("name", "")
        if any(keyword in name.lower() for keyword in CSRF_KEYWORDS):
            return True
    return False

def scan_url(url):
    print(f"\n[+] Scanning: {url}")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    forms = soup.find_all("form")
    print(f"[+] Forms found: {len(forms)}")

    for idx, form in enumerate(forms, start=1):
        action = form.get("action")
        method = form.get("method", "GET").upper()

        if not has_csrf_token(form):
            print(f"[!] Form {idx} is missing CSRF token")
            print(f"    Action: {action}")
            print(f"    Method: {method}")
        else:
            print(f"[✓] Form {idx} has CSRF protection")

if __name__ == "__main__":
    target_url = input("Enter target URL (test app only): ")
    scan_url(target_url)