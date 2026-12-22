import csv
import sys
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


def audit_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return {"url": url, "status_code": "invalid_url", "title": "",
                "meta_description": "", "h1_count": 0, "canonical": "", "robots": ""}
    try:
        response = requests.get(
            url, timeout=15,
            headers={"User-Agent": "VartikaPortfolioSEOAudit/1.0 (educational use)"}
        )
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else ""
        desc = soup.find("meta", attrs={"name": "description"})
        robots = soup.find("meta", attrs={"name": "robots"})
        canonical = soup.find("link", rel="canonical")
        return {
            "url": url, "status_code": response.status_code, "title": title,
            "meta_description": desc.get("content", "").strip() if desc else "",
            "h1_count": len(soup.find_all("h1")),
            "canonical": canonical.get("href", "") if canonical else "",
            "robots": robots.get("content", "") if robots else "",
        }
    except requests.RequestException as exc:
        return {"url": url, "status_code": f"request_error: {type(exc).__name__}",
                "title": "", "meta_description": "", "h1_count": 0,
                "canonical": "", "robots": ""}


def main(input_file):
    with open(input_file, newline="", encoding="utf-8") as handle:
        urls = [r["url"].strip() for r in csv.DictReader(handle) if r.get("url", "").strip()]
    fields = ["url", "status_code", "title", "meta_description", "h1_count", "canonical", "robots"]
    with open("seo_audit_results.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for url in urls:
            writer.writerow(audit_url(url))
    print(f"Audited {len(urls)} URL(s). Results: seo_audit_results.csv")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python audit.py urls.csv")
    main(sys.argv[1])
