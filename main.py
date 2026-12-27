"""Write the one-line password excuse entry.

Design: the excuse is built around a password hint that sounds helpful
until it is read at the login screen. The hint points at the family dog
by name, but demands a formal version of him, so the speaker is left
staring at a real, specific pet who cannot supply the missing surname.
That gives the line a setup (the hint), a believable personal detail
(Biscuit, ten minutes of staring), and a punchline (the dog will not
reveal his surname) inside the 140-character gate.
"""

import os

# The setup names the useless hint; the punchline is that Biscuit, the
# one witness who could help, is keeping his surname to himself.
ENTRY = (
    "Sorry, I forgot again: my hint is 'the dog, but formal,' and Biscuit "
    "has stared at me for ten minutes without revealing his surname."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
