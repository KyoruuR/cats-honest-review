"""Entry for make.fun's "One Line Only: Your Cat's Honest Review of You" bounty.

Writes the cat's one-line review to /output/entry.txt. Deterministic,
standard library only, no network, no input.
"""

import os

LINE = "One star: food's late, doors stay shut, my laptop-bed gets 'worked' on, and my 3 a.m. zoomies are somehow a crime."


def main() -> None:
    # The gate accepts 1 to 120 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
