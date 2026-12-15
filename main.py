"""Write a one-line excuse for missing the 9 AM call.

The gate accepts UTF-8 text of 1 to 120 characters in
/output/entry.txt.  The excuse avoids the worn alarm-clock,
traffic, and oversleeping standards: the speaker was ready on
time, just waiting in last week's meeting link.
"""

import os

ENTRY = (
    "Sorry I missed 9 AM \u2014 I sat in last week's Zoom link "
    "for 12 minutes, camera-ready, wondering why you'd all "
    "ghosted me."
)


def output_path():
    """Return the entry path, honouring OUTPUT_DIR when set."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate(text):
    """Check the gate locally before anything is written.

    The sealed scorer requires 1 to 120 characters of UTF-8
    text that is not only white space; the brief also asks
    for a single line, so reject embedded line breaks too.
    Failing loudly here beats shipping an invalid entry.
    """
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
