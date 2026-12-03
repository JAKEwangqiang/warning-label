"""The Most Honest Warning Label for Humans — one line on the box."""

import os


def line():
    """Return the entry line."""
    # The fine print nobody reads, written for the box a human comes in.
    return "WARNING: Contains one adult. Runs on caffeine and deadlines, leaks tears at 2 a.m., and will ignore the manual."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
