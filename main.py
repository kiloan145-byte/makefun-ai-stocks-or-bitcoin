#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"AI Stocks or Bitcoin: One Line, One Year Out" to /output/entry.txt.

Conviction thesis: over the next year, AI stocks win because intelligence
becomes rent-bearing infrastructure. Hospitals, banks, and factories will
pay recurring fees for models, compute, and automation the way they pay for
electricity — and that rent flows to the companies selling it. Bitcoin, by
contrast, collects rent from no one; its return depends entirely on a later
buyer paying more. Cash flow that compounds beats scarcity that waits.
"""

from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over the next year: every hospital, bank and "
    "factory will pay rent to intelligence — none of them pay rent to a coin."
)


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-180 characters, naming both sides."""
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(line)}")
    if "AI stocks" not in line:
        raise SystemExit("entry must name AI stocks")
    if "Bitcoin" not in line:
        raise SystemExit("entry must name Bitcoin")


def main() -> None:
    validate(LINE)

    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
    except OSError:
        target = Path("./entry.txt")

    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {target}:")
    print(LINE)


if __name__ == "__main__":
    main()
