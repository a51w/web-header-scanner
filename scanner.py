# scanner.py
# Simple Web Security Header Scanner
# Usage: python scanner.py urls.txt
# Output: results.json

import sys
import requests
import json
from concurrent.futures import ThreadPoolExecutor

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Strict-Transport-Security",
    "X-XSS-Protection",
    "Permissions-Policy",
]

TIMEOUT = 8

def scan_url(url):
    result = {"url": url, "status": None, "missing_headers": [], "present_headers": {}}
    try:
        if not url.startswith("http"):
            url = "http://" + url
        resp = requests.get(url, timeout=TIMEOUT, allow_redirects=True)
        result["status"] = resp.status_code
        hdrs = {k: v for k, v in resp.headers.items()}
        for h in SECURITY_HEADERS:
            if h in hdrs:
                result["present_headers"][h] = hdrs[h]
            else:
                result["missing_headers"].append(h)
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage: python scanner.py urls.txt")
        sys.exit(1)
    infile = sys.argv[1]
    with open(infile, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    results = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        for r in ex.map(scan_url, urls):
            results.append(r)

    out = "results.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"Done. Results saved to {out}")

if __name__ == "__main__":
    main()
