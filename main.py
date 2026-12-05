#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry, @airdrop-menn.

Writes exactly one emoji to /output/entry.txt: nothing else, no words,
no trailing newline.

Why this glyph, decided from live market data checked 6 Dec 2026 ~00:25 WIB:
- BTC flash-crashed to $41,666 intraday on 4 Dec (lowest since Feb 2024),
  -65% from its $126,080 ATH (6 Oct 2025); ~$42,900 when this was built.
- $3.6-4.0B of leveraged positions liquidated in 24h; ~500,000 traders
  wiped out, ~84% of them longs; a single $52.4M BTC long closed on Binance.
- Crypto Fear & Greed hit a record low (2-9 across indices); Glassnode
  recorded ~$4-5B of realized losses — the largest capitulation day ever.
- Worst week for BTC since the FTX collapse (Nov 2022).

Every headline called it a bloodbath. The market didn't just fall — it bled.
One drop of blood says all of that at a glance, and it could only be the
pick for a day like this one.

Deterministic: stdlib only, no network, no clock, no randomness.
Two runs therefore write byte-identical output.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

# U+1FA78 DROP OF BLOOD — the bloodbath of 5 Dec 2026.
EMOJI = "\U0001fa78"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")

    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    if not EMOJI.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

    # Read-back verification: the gate rejects anything but exactly one
    # emoji, so fail loudly here instead of shipping a bad entry.
    with open(target, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError(f"entry.txt holds {written!r}, expected exactly one emoji")
    print(f"wrote {target}: 1 emoji (verified)")


if __name__ == "__main__":
    main()
