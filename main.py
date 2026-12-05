"""Writes one line to /output/entry.txt: the excuse a developer
blurts out the instant the production database is gone — the
half-second where staging and production blur into one panic.
It lands because it is exactly what a developer would say before
the brain catches up with what the fingers just did.
"""

import os

TEXT = "Wait, that was production? I thought we were still on staging."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
