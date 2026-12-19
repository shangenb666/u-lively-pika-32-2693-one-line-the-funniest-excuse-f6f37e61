"""Entry for the make.fun bounty: one-line funniest excuse for being late.

A single line, at most 160 characters, excusing a late arrival at work.
The blame is entirely the speaker's own (badge, keys and lunch all
remembered, shoes forgotten), and the line closes on an already-happened
fact: the neighbour filmed the sock commute, timestamped 8:03.
"""

ENTRY = (
    "I left at 7:40 with my badge, keys and lunch, got halfway, "
    "realized I'd forgotten my shoes, and my neighbor had already "
    "filmed my sock commute at 8:03."
)


def main() -> None:
    """Write the entry line to /output/entry.txt and echo it to stdout."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
