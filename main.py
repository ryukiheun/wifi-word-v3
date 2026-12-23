"""A single word for tonight's Wi-Fi, and the race it just lost.

"Glacial" sets the speed in one word. The note then stages the
humiliation: a glacier, famously in no hurry at all, has overtaken
the download and found time to wave on its way past. The picture
lands before any explanation could, which is the whole point of
keeping the entry this short.
"""

import os
from pathlib import Path

SPEED_WORD = "Glacial"
PUNCHLINE = "A glacier just overtook my download, waving."


def compose_entry() -> str:
    """Join the word and its note, refusing anything over the limits."""
    entry = f"{SPEED_WORD}. {PUNCHLINE}"
    problems = []
    if len(SPEED_WORD.split()) != 1:
        problems.append("speed is not one word")
    if len(PUNCHLINE.split()) > 8:
        problems.append("note runs past eight words")
    if len(PUNCHLINE) > 100:
        problems.append("note runs past 100 characters")
    if not 1 <= len(entry) <= 180:
        problems.append("entry falls outside 1 to 180 characters")
    if problems:
        raise ValueError("; ".join(problems))
    return entry


def main() -> None:
    text = compose_entry()
    destination = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
