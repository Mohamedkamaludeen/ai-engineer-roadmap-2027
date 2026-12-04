"""Safe URL fetch policy (task 16.p02)

The problem is described in assessments/coding/16-ai-security-governance.md
"""
import ipaddress
from urllib.parse import urljoin, urlsplit


def check_url(url, resolve, allow_hosts=None):
    raise NotImplementedError


def fetch(url, get, resolve, max_redirects=3, allow_hosts=None):
    raise NotImplementedError


if __name__ == "__main__":
    dns = {"news.example": ["93.184.216.34"], "printer.corp.example": ["10.1.2.3"]}
    lookup = lambda host: dns.get(host, [])
    for url in ["https://news.example/article", "http://printer.corp.example/", "ftp://news.example/file"]:
        print(f"{url:34}", check_url(url, lookup))
    pages = {"https://news.example/article": ("redirect", "http://printer.corp.example/admin")}
    print(fetch("https://news.example/article", pages.get, lookup))
