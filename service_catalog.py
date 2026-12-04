#!/usr/bin/env python3
"""Service catalog lister for larpgirl-monetization.

Reads the README and TIP_JAR and prints the service catalog sections.
Useful for quick overview without opening markdown files.
"""

import os
import sys
import re

BASE = os.path.dirname(os.path.abspath(__file__))


def read_markdown(filename):
    path = os.path.join(BASE, filename)
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_sections(text):
    """Extract top-level service catalog headings from README markdown."""
    if not text:
        return []
    sections = re.findall(r"^## (.+)$", text, re.MULTILINE)
    return sections


def main():
    readme = read_markdown("README.md")
    tipjar = read_markdown("TIP_JAR.md")

    print("=== larpgirl-monetization Service Catalog ===\n")

    if readme:
        sections = extract_sections(readme)
        for s in sections:
            print(f"- {s}")
    else:
        print("WARNING: README.md not found")

    print("\n--- Tip-Jar ---")
    if tipjar:
        # Print first 3 lines of tip-jar
        lines = tipjar.split("\n")[:3]
        for line in lines:
            print(line)
    else:
        print("WARNING: TIP_JAR.md not found")

    # Validate wallet placeholder
    if tipjar:
        if "WALLET_ADDRESS" in tipjar and "placeholder" in tipjar.lower():
            print("\n✓ Wallet address placeholder detected in TIP_JAR.md")
        else:
            print("\n! WARNING: Wallet address placeholder may be missing or invalid")

    print("\n=== End of catalog ===")


if __name__ == "__main__":
    main()
