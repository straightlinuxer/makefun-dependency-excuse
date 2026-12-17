"""Writes the make.fun bounty entry line to entry.txt."""

import os

ENTRY_LINE = (
    "Just one more: an experimental package, no tests, README says the API "
    "may change without notice - finally, a dependency that understands "
    "how I work."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as fh:
        fh.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
