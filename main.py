#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes tomorrow's BTC call to /output/entry.txt: one coherent thesis in
two sentences — direction, price path, the single key catalyst, and an
exact invalidation level.

The call is fixed at build time from a live price check (CoinGecko,
8 Dec 2026 ~07:10 WIB):
  BTC $47,445 | 24h +2.8% (from $46,154) | 48h +10.2% (from $43,042)
  24h range $46,154-$48,563 | last 6h flat $47.4k-$47.7k after the
  $48,563 high was rejected.

Reading: a sharp V-shaped recovery off the $43k washout low, now
consolidating just under the $48.5k breakout level. Momentum and
short-covering favour continuation, not a fade, while the move's base
holds. The call commits to the long side with a $50,000 target and
dies on a daily close below the 24-hour low.
"""

import os

# Live snapshot at build time (8 Dec 2026 ~07:10 WIB, CoinGecko).
PRICE_NOW = 47445
PRICE_24H_AGO = 46154
PRICE_48H_AGO = 43042
HIGH_24H = 48563
LOW_24H = 46154
BREAKOUT = 48600
TARGET = 50000
INVALIDATION = 46150

CALL = (
    "Tomorrow BTC breaks $48,600 and runs to $50,000 as the V-shaped "
    "recovery off $43,000 keeps pulling in dip-buyers and squeezes shorts "
    "into the breakout. The call is dead on a daily close below $46,150, "
    "the 24-hour low that launched the move."
)


def build_call() -> str:
    """Assemble the call from the snapshot; the numbers must agree."""
    assert BREAKOUT > PRICE_NOW > LOW_24H
    assert TARGET > BREAKOUT
    assert 0 < LOW_24H - INVALIDATION <= 50  # just under the 24h low
    assert PRICE_48H_AGO < PRICE_24H_AGO < PRICE_NOW
    return CALL


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_call()
    # Write via a temp file in the same directory, then move it into
    # place, so the file the grader reads is complete. Only the file
    # itself is chmod-ed, never the output directory.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    # Read the file back and confirm it holds exactly the call: a
    # partial write must fail loudly here, not silently reach the judge.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt does not match the call"


if __name__ == "__main__":
    main()
