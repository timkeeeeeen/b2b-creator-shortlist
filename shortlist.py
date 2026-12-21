"""Export matching B2B creator profiles as CSV. Python 3.9+, standard library."""
import argparse
import csv
import json
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://b2binfluencer.marketing/api/creators"
FIELDS = ("name", "url", "platforms", "linkedin_url", "linkedin_followers", "followers", "latest", "items_summarised", "topics")


def cell(value):
    if isinstance(value, list):
        value = ", ".join(value)
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def export(filters, limit, output):
    writer = csv.DictWriter(output, fieldnames=FIELDS)
    writer.writeheader()
    seen = set()
    offset = 0
    while len(seen) < limit:
        params = dict(filters, limit=min(50, limit - len(seen)), offset=offset)
        request = Request(API + "?" + urlencode(params), headers={"User-Agent": "B2B-Creator-Shortlist/1.0", "Accept": "application/json"})
        with urlopen(request, timeout=25) as response:
            page = json.load(response)
        rows = page["results"]
        before = len(seen)
        for row in rows:
            if row["url"] not in seen:
                writer.writerow({key: cell(row.get(key)) for key in FIELDS})
                seen.add(row["url"])
        offset += len(rows)
        if offset >= page["total"] or len(seen) == before:
            break


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", help="Topic ID, e.g. cybersecurity")
    parser.add_argument("--platform", choices=["linkedin", "youtube", "x"])
    parser.add_argument("--q", help="Search words")
    parser.add_argument("--has-rates", action="store_const", const="true",
                        help="Only include profiles with published prices")
    parser.add_argument("--limit", type=int, default=20)
    args = vars(parser.parse_args())
    limit = args.pop("limit")
    if not 1 <= limit <= 500:
        parser.error("Choose a limit from 1 to 500")
    try:
        export({k: v for k, v in args.items() if v}, limit, sys.stdout)
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Export incomplete. Discard the CSV and retry. {error}")
