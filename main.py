"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Entry for the make.fun competition
u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.
The program writes one funny line, in the router's own voice,
to entry.txt in the output directory.
"""

import os


def wifi_router_excuse_for_dropping() -> str:
    """The router explains itself: microwave interference on its channel."""
    return (
        "Sorry — the neighbour's microwave shares my channel. "
        "Every time they reheat soup, I get waterboarded at 2.4GHz. "
        "Blame the soup, not me."
    )


ENTRY_CHARACTER_LIMIT = 200


def main() -> None:
    excuse = wifi_router_excuse_for_dropping()
    assert len(excuse) <= ENTRY_CHARACTER_LIMIT, "excuse exceeds 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
