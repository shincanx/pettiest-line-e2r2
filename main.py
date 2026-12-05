"""The Pettiest Line a Program Ever Delivered.

Writes a single line — the pettiest thing a piece of software has
ever done to a person — to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "The cloud backup finished, deleted my local files to save space, then forgot the password to the cloud."


def validate_line(text):
    """The gate: 1-140 characters of UTF-8 text, not only whitespace."""
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1-140 characters, got %d" % len(text))
    return text.encode("utf-8")


def main():
    text = LINE.strip()
    encoded = validate_line(text)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars (%d bytes) to %s" % (len(text), len(encoded), out_path))


if __name__ == "__main__":
    main()
