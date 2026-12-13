"""Write one funny line about working with an AI coworker.

The joke is built around a fair-sounding division of labour that
quietly reverses itself: the machine gets the speed, the human gets
the verification, and the punchline questions whether the fast work
described anything real at all.
"""

import os
import shutil


# Tightened after the first draft ran over the 120-character gate:
# "Fair split" carries the setup in two words, the semicolon sets up
# the reversal, and "happened" lands the punchline at the very end.
LINE = (
    "Fair split: my AI coworker writes the report in seconds; "
    "I spend hours checking if any of it happened."
)

MAX_CHARS = 120


def checked_line(text):
    """Return the line stripped, refusing anything outside the gate."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("the line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the line must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "the line is %d characters; the limit is %d"
            % (len(cleaned), MAX_CHARS)
        )
    return cleaned


def prepare_output_dir(path):
    """Create the output directory and clear only its children.

    The directory itself is never removed: in the grader it may be a
    mount point, where removing it would fail.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        child = os.path.join(path, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)


def main():
    line = checked_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    prepare_output_dir(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
