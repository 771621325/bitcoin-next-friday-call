"""Bitcoin Next Friday: one number, one reason.

Spot reference when written (2026-12-14): BTC about $46,801 at
09:41 UTC (Finnhub/Binance BTC-USDT), down about 3% on the day,
after briefly rising above $50,000 on Dec 9 and spot ETFs shedding
$238M across Thu-Fri following the Fed's Dec 9 rate hike.
"""

import os

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $46,350: spot ETFs shed $238M "
    "Thu\u2013Fri after the Dec 9 Fed hike, so the failed $50,000 test "
    "keeps sellers in control."
)


def check_entry(text: str) -> str:
    # One number, one reason, inside the 160-character cap.
    assert 1 <= len(text) <= 160, len(text)
    assert "$46,350" in text
    return text


def main() -> None:
    entry = check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
