"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line (at most 20 words, 1-140 chars) to /output/entry.txt:
next week's horoscope for a crypto wallet, in the voice of a tired
degen's astrologer. Pure stdlib, deterministic: the same line every run.
"""

import os

# One line, exactly 20 words and 108 characters. Horoscope form
# (Saturn enters your wallet), a week ahead (Tuesday vs Thursday),
# a twist a tired degen recognises: the coins soar and the rent is
# still due. Fresh phrasing, no stock astrology cliche, no trading
# slang, no explanation — the punchline is the juxtaposition.
HOROSCOPE = (
    "Next week, Saturn enters your wallet: your coins will soar "
    "on Tuesday and your rent will be due on Thursday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(HOROSCOPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
