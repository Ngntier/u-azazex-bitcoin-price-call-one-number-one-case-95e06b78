"""Bitcoin Price Call: One Number, One Case.

Writes a single BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026 to /output/entry.txt. Stdlib only, deterministic.
"""

import os

FORECAST = (
    "BTC $54,000 at 21:00 WIB 5 Dec. The NSA-encryption crash drove BTC "
    "to a 28-month low near $51,000; now $52,400 with daily RSI 19.9, "
    "deeply oversold. Bounce toward $55,000 resistance stalls just below "
    "it, at $54,000. A daily close under $51,000 breaks the call, "
    "opening $49,500."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"wrote {len(FORECAST)} chars to {path}")


if __name__ == "__main__":
    main()
