#!/usr/bin/env python3
"""Quickly triage an Ontario legal description for easement/ROW signals."""

from __future__ import annotations

import argparse
import json
import re


SIGNALS = [
    r"\bS\s*/\s*T\b",
    r"\bSUBJECT\s+TO\b",
    r"\bSUBJ\.?\s+TO\b",
    r"\bRIGHT(?:S)?\s+OF\s+WAY\b",
    r"\bR\.?\s*O\.?\s*W\.?\b",
    r"\bEASEMENT(?:S)?\b",
]


def triage(description: str) -> dict:
    normalized = " ".join(description.upper().split())
    matched = []

    for pattern in SIGNALS:
        if re.search(pattern, normalized):
            matched.append(pattern)

    if not normalized:
        return {
            "status": "unknown",
            "matched_terms": [],
            "reason": "Legal description is missing.",
            "title_search_recommended": True,
        }

    if matched:
        return {
            "status": "likely",
            "matched_terms": matched,
            "reason": "Legal description contains subject-to/easement/right-of-way language.",
            "title_search_recommended": True,
        }

    return {
        "status": "not_visible",
        "matched_terms": [],
        "reason": "No subject-to/easement/right-of-way signal is visible in the legal description.",
        "title_search_recommended": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("legal_description", nargs="*", help="Legal description text to triage.")
    args = parser.parse_args()

    description = " ".join(args.legal_description)
    print(json.dumps(triage(description), indent=2))


if __name__ == "__main__":
    main()
