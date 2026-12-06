"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant, in the
voice of a diner who has just eaten there, to /output/entry.txt
(gate: 1-240 UTF-8 characters).

Stdlib only, no network, no third-party imports.
"""

import os

ENTRY = (
    "The Moon serves exactly one dish - grey dust, lightly seasoned "
    "with regret - in a freezing dining room with no chairs, no menu, "
    "and a $12,000 bill, yet somehow I would still book again for "
    "the view."
)


def main() -> None:
    # /output is a mount point in the grader sandbox: never delete it,
    # only create it if missing and overwrite the file inside.
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert "\n" not in text, "entry must be a single line"
    # Gate: one sentence, a review of the Moon as a restaurant.
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "Moon" in text, "entry must review the Moon"
    # A real critic's voice: a dish, the room, the bill, and a verdict.
    assert "dish" in text and "bill" in text, "entry needs dish and bill"
    assert "book again" in text, "entry needs a recommendation"
    # One tight sentence: ends on a full stop, no stray double spaces.
    assert text.endswith("."), "entry must end with a full stop"
    assert "  " not in text, "entry must not contain double spaces"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
