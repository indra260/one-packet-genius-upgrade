"""One Packet, One Genius Upgrade entry writer.

Writes exactly one sentence to the competition output path.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Finish with a teaspoon of mayu \u2014 garlic slow-blackened in oil "
    "\u2014 so black, smoky droplets marble the steaming broth and each "
    "slick strand turns bitter-sweet and ramen-shop deep."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    # Gate self-check: 1-180 characters, not only whitespace, one sentence.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip(), "entry is whitespace only"
    assert ENTRY.endswith("."), "entry must end as one sentence"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in ENTRY, "entry must be one line"

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Read back raw bytes: exact UTF-8 entry, no trailing newline added.
    with open(path, "rb") as handle:
        raw = handle.read()
    assert raw == ENTRY.encode("utf-8"), "output bytes differ from entry"
    assert not raw.endswith(b"\n"), "output must not end with a newline"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
