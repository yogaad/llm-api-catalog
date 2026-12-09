#!/usr/bin/env python3
"""Browse and sanity-check the llm-api-catalog providers.json.

Usage:
    python3 check.py                      Summary: counts per category + free providers
    python3 check.py --free               List only free / trial providers
    python3 check.py --category image     List only providers in a category
                                          (chat | image | video | tts)
    python3 check.py --ping Groq          Lightweight GET to a provider's base URL
                                          and report the HTTP status / reachability

Pure standard library — no dependencies.
"""

import argparse
import json
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

DATA_FILE = Path(__file__).with_name("providers.json")
CATEGORIES = ("chat", "image", "video", "tts")


def load_providers():
    with DATA_FILE.open(encoding="utf-8") as fh:
        return json.load(fh)


def describe(entry):
    cats = ", ".join(entry["categories"])
    rate = entry["rate_limit"] or "rate limit not published"
    return f"- {entry['name']} [{entry['pricing']}] ({cats})\n  {entry['base_url']}\n  {rate}"


def show_summary(providers):
    counts = Counter()
    for entry in providers:
        for cat in entry["categories"]:
            counts[cat] += 1
    print(f"llm-api-catalog — {len(providers)} providers")
    for cat in CATEGORIES:
        print(f"  {cat:6s} {counts[cat]} providers")
    free = [e for e in providers if e["pricing"] == "free"]
    print(f"\nFree tier ({len(free)}):")
    for entry in free:
        print(f"  - {entry['name']} ({', '.join(entry['categories'])})")


def show_free(providers):
    picked = [e for e in providers if e["pricing"] in ("free", "trial")]
    print(f"Free / trial providers ({len(picked)}):")
    for entry in picked:
        print(describe(entry))


def show_category(providers, category):
    picked = [e for e in providers if category in e["categories"]]
    print(f"Providers in '{category}' ({len(picked)}):")
    for entry in picked:
        print(describe(entry))


def ping(providers, name):
    match = next((e for e in providers if e["name"].lower() == name.lower()), None)
    if match is None:
        print(f"Provider not found: {name}")
        return 1
    url = match["base_url"].replace("{ACCOUNT_ID}", "0")
    request = urllib.request.Request(url, method="GET",
                                     headers={"User-Agent": "llm-api-catalog-check/1.0"})
    print(f"Pinging {match['name']} — {url}")
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print(f"Reachable: HTTP {response.status}")
    except urllib.error.HTTPError as err:
        # Any HTTP status (even 401/404) proves the host is reachable.
        print(f"Reachable: HTTP {err.code} (host answered; an error status is expected without a key)")
    except Exception as err:  # DNS, TLS, timeout, connection errors
        print(f"Not reachable: {type(err).__name__}: {err}")
        return 1
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Browse the llm-api-catalog.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--free", action="store_true",
                       help="list only free / trial providers")
    group.add_argument("--category", choices=CATEGORIES,
                       help="list only providers in this category")
    group.add_argument("--ping", metavar="NAME",
                       help="GET a provider's base URL and report reachability")
    args = parser.parse_args(argv)

    providers = load_providers()
    if args.free:
        show_free(providers)
    elif args.category:
        show_category(providers, args.category)
    elif args.ping:
        return ping(providers, args.ping)
    else:
        show_summary(providers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
