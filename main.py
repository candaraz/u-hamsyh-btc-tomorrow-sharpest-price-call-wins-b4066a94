#!/usr/bin/env python3
"""BTC Tomorrow v2: Powell press-conference squeeze call for 9 December."""

from pathlib import Path

CALL = (
    "Bitcoin rallies to $50,000 on 9 December as Powell's 19:30 GMT press conference "
    "confirms the 25bp hike, priced at 99%, with no hawkish dot-plot surprise, "
    "igniting a short squeeze out of the $4.5B liquidation flush. "
    "Invalidated by a daily close below $45,000."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
