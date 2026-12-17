"""Writes the entry line for make.fun's Just One More Dependency bounty."""

import os

LINE = (
    "Just one more: an experimental package, no tests, README says the API "
    "may change without notice - finally, a dependency that understands "
    "how I work."
)


def main():
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, "entry.txt"), "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
