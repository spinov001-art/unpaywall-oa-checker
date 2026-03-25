# Unpaywall Open Access Checker

Find free legal versions of paywalled research papers using the Unpaywall API. Checks 50,000+ open-access sources covering 30M+ articles. No API key needed.

## Features

- **Paywall bypass** — Find free legal copies of any paper by DOI
- **Batch checking** — Check multiple DOIs at once
- **OA classification** — Green, gold, hybrid, bronze
- **PDF links** — Direct links to free PDFs when available
- **No API key** — Just your email address

## Quick Start

```bash
pip install requests
python unpaywall_check.py --doi "10.1038/s41586-021-03819-2"
python unpaywall_check.py --batch dois.txt
```

## Usage

```python
import requests

doi = "10.1038/s41586-021-03819-2"
resp = requests.get(f"https://api.unpaywall.org/v2/{doi}", 
                    params={"email": "your@email.com"})
data = resp.json()

if data.get("is_oa"):
    best = data["best_oa_location"]
    print(f"FREE: {best.get('url_for_pdf') or best['url']}")
else:
    print("No free version found")
```

## Related Tools

- [Crossref DOI Tool](https://github.com/spinov001-art/crossref-doi-tool)
- [OpenAlex Research Tool](https://github.com/spinov001-art/openalex-research-tool)
- [CORE Research Tool](https://github.com/spinov001-art/core-research-tool)

## Tutorial

[Full tutorial on Dev.to](https://dev.to/0012303/unpaywall-has-a-free-api-find-open-access-versions-of-any-paywalled-paper-4ba7)

## License
MIT
