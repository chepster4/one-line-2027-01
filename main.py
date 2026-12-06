#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold prediction about Bitcoin in 2027 to
/output/entry.txt. Python standard library only, no network access.

Anchor (checked 2026-12-06): Bitcoin fell to ~$43,000 after peaking near
$126,000 in October 2025 — down roughly two-thirds, eight straight weekly
red candles, record spot-ETF outflows in November. Gold, meanwhile, sits
near $3,750/oz after topping $5,400 in January 2026. The line bets on the
recovery everyone is too bruised to say out loud.
"""

import os

ENTRY = (
    "Bitcoin reclaims $100,000 in 2027 \u2014 proof the only thing that "
    "crashed in 2026 was everyone's nerve."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
