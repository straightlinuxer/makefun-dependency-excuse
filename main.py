"""Writes the make.fun bounty entry line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""

import os

ENTRY_LINE = (
    "I could write it myself, but then I'd have to maintain it forever - "
    "npm install takes nine seconds and forgets me instantly."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Single-line entry: terminate it with a newline.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as fh:
        fh.write(ENTRY_LINE + "\n")

    with open(entry_path) as fh:
        assert fh.read() == ENTRY_LINE + "\n"
    print("entry verified")


if __name__ == "__main__":
    main()
