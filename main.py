"""Wallet-after-payday entry: one honest line, written to /output/entry.txt."""

import os

# 130 bytes, pure ASCII, under the 200-character limit.
LINE = "All that's left of me is Sarah's secret $300 ring fund, and tonight's apology dinner for forgetting her birthday is coming for it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
