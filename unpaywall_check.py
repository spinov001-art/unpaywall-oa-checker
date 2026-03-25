"""Unpaywall OA Checker — Find free versions of paywalled papers."""
import requests, argparse

def check_doi(doi, email):
    resp = requests.get(f"https://api.unpaywall.org/v2/{doi}", params={"email": email})
    d = resp.json()
    title = d.get("title", "Unknown")[:60]
    if d.get("is_oa"):
        best = d.get("best_oa_location", {})
        url = best.get("url_for_pdf") or best.get("url", "N/A")
        print(f"[FREE] {title}")
        print(f"  URL: {url}")
        print(f"  Type: {d.get('oa_status')} | Host: {best.get('host_type')}")
    else:
        print(f"[PAID] {title}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--doi", help="Single DOI to check")
    p.add_argument("--batch", help="File with DOIs (one per line)")
    p.add_argument("--email", default="user@example.com")
    args = p.parse_args()
    if args.doi:
        check_doi(args.doi, args.email)
    elif args.batch:
        with open(args.batch) as f:
            for line in f:
                doi = line.strip()
                if doi: check_doi(doi, args.email)
