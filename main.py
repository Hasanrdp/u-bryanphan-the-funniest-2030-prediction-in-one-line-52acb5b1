#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome one-line prediction about 2030
(117 characters, inside the 160-character cap) to /output/entry.txt.
The joke avoids the sponsor's named clusters (robot baristas,
self-driving buses, drone deliveries, office life) and instead lands
on a small domestic betrayal that already feels half-true: connected
bathroom gadgets reporting back to the dentist.
"""
import hashlib
import os

# Pinned output: exact byte count and sha256 of the entry text, checked
# before writing so a changed line can never slip through silently.
EXPECTED_BYTES = 117
EXPECTED_SHA256 = "ebc8af473c9417a43a42e34ed81b6ae1bf10573b7e4e0fdd70383b835c47728d"

LINE = (
    "By 2030, dentists will text your toothbrush before they text you, "
    "and your toothbrush will snitch about the flossing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
