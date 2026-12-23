#!/usr/bin/env python3
"""Write the elevator's one-line excuse to /output/entry.txt.

Entry for make.fun competition
u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83:
exactly one line of English, 160 characters or fewer, in the
elevator's own first-person voice, no wrapping quotation marks.
"""

import os

ENTRY = (
    "I stopped because Derek on 9 has hit my close-door button 47 mornings "
    "while Mrs. Alvarez crossed the lobby, so today he watches her cross "
    "from between 8 and 9."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160


def validate(entry: str) -> str:
    """Guard the gate rules before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 160 characters that is
    not only white space; the brief also demands one clean line with no
    quotation marks around the whole line. Fail loudly here rather than
    ship an entry the gate would silently zero.
    """
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARACTERS} cap"
        )
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if not entry.startswith("I "):
        raise ValueError("entry must speak in the elevator's first person")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
