# Technical SEO Audit Automation

**Status: Starter implementation**

A Python utility that checks a list of public URLs for basic technical and on-page SEO signals. It is an educational starting point, not a replacement for a full crawler or SEO platform.

Checks: HTTP status, title, meta description, H1 count, canonical link and robots meta directive.

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python audit.py urls.csv
```

Use only URLs you are authorised to test. Respect site terms, robots guidance and reasonable request rates. Core Web Vitals require an appropriate data source; they cannot be inferred from HTML alone.
