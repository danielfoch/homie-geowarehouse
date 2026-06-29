#!/usr/bin/env python3
"""Extract common GeoWarehouse fields from a saved plain-text report.

This is a helper, not a scraper. Use only on report text obtained through an
authorized browser session. Never pass credentials, OTPs, cookies, or screenshots.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


FIELD_PATTERNS = {
    "matched_address": r"GeoWarehouse Address\s+(.+)",
    "pin": r"GeoWarehouse PIN\s+([0-9\-]+)",
    "legal_description": r"Legal Description\s+(.+)",
    "registered_owner": r"(?:Owner|Registered Owner)\s+(.+)",
    "last_sale_date": r"(?:Last Sale Date|Sale Date)\s+([A-Za-z0-9, /\-]+)",
    "last_sale_price": r"(?:Last Sale Price|Sale Price|Consideration)\s+\$?([0-9,]+)",
}


def first_match(text: str, pattern: str) -> str:
    match = re.search(pattern, text, flags=re.IGNORECASE)
    return match.group(1).strip() if match else ""


def extract(text: str, requested_address: str) -> dict:
    matched_address = first_match(text, FIELD_PATTERNS["matched_address"])
    data = {
        "requested_address": requested_address,
        "matched_address": matched_address,
        "match_status": "matched" if matched_address else "ambiguous",
        "confidence": "medium",
        "source": "GeoWarehouse via TorontoMLS/MLS Tools",
        "source_timestamp": "",
        "property": {
            "pin": first_match(text, FIELD_PATTERNS["pin"]),
            "arn_or_roll": "",
            "legal_description": first_match(text, FIELD_PATTERNS["legal_description"]),
            "property_type": "",
            "municipality": "",
            "lro": "",
            "lot_area": "",
            "frontage": "",
            "depth": "",
            "zoning": "",
            "assessment": "",
        },
        "ownership": {
            "registered_owner": first_match(text, FIELD_PATTERNS["registered_owner"]),
            "owner_mailing_address": "",
        },
        "sales": {
            "last_sale_date": first_match(text, FIELD_PATTERNS["last_sale_date"]),
            "last_sale_price": first_match(text, FIELD_PATTERNS["last_sale_price"]),
            "previous_sales": [],
        },
        "notes": ["Review extracted fields against the visible report before relying on them."],
        "blocked_reason": "",
    }
    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("report_text", type=Path)
    parser.add_argument("--address", required=True)
    args = parser.parse_args()

    text = args.report_text.read_text(encoding="utf-8", errors="replace")
    print(json.dumps(extract(text, args.address), indent=2))


if __name__ == "__main__":
    main()
