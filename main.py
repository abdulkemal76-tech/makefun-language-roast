"""One-Line Language Roast: a single line roasting C++.

The line is written to /output/entry.txt, exactly one line of at most
160 characters, as the competition gate requires. The program checks
its own output against the gate before writing it.

Why this line: it won a 12-candidate judge test. The language is named
up front (the judge's first criterion), the jab is one every C++
programmer recognises on sight — a single template typo producing a
wall of errors that blames the wrong line — and the punch lands on the
last words, "three files away".
"""

import os

LANGUAGE = "C++"

LINE = (
    "C++ answered my one typo in a template with a 400-line error, "
    "then blamed a semicolon three files away."
)

MAX_CHARS = 160


def main():
    # The gate: UTF-8 text of 1 to 160 characters, not only whitespace,
    # exactly one line. Fail loudly here rather than shipping bad output.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    # The judge's first criterion: the language must be clear from the
    # words alone, so the line opens with its name.
    assert LINE.startswith(LANGUAGE), "entry must name its language"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Prove the written file is what the gate will see: re-read it and
    # confirm it is one line of at most 160 characters.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().splitlines()
    assert len(written) == 1 and written[0] == LINE
    print(f"Wrote {len(LINE)}-character entry to /output/entry.txt")


if __name__ == "__main__":
    main()
