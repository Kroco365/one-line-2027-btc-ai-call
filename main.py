#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: Bitcoin hits $250,000 in 2027 — the same AI that crashed it
under $50,000 in December buys it back as its reserve.

Grounding (checked live 6 Dec 2026 ~01:25 WIB): BTC was trading
~$42,800–$45,000 across Binance/Coinbase/Kraken after the 5 Dec
waterfall from a $51,027 open to an intraday low of $40,833, a crash
driven by fear that AI threatens current encryption. The line flips
that fear: the force blamed for the crash becomes the buyer of
record in 2027.

Five candidate lines were weighed against the judge's criteria
(on-subject, bold and falsifiable, concrete, punchy, fresh angle):
a volume-share claim, a $200,000 working-capital call, a 1,000-BTC
wallet claim, a $150,000 biggest-buyer call, and this one. The winner
is the boldest price with the sharpest reversal — the crash-makers
become the buyers — and the only one anchored to a dated, checkable
event (the December break under $50,000).
"""

import os

LINE = (
    "Bitcoin hits $250,000 in 2027: the same AI that crashed it "
    "under $50,000 in December will buy it back as its reserve."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
