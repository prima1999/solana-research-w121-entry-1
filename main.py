#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A deterministic program that writes one practical AI workflow formula
for automating daily Solana market research and alerting to
/output/entry.txt. Standard library only, no network, no secrets.
"""

import hashlib
import os

ENTRY_TEXT = (
    "06:00 UTC daily, re-checks 12:00/18:00 UTC: 1) Helius webhooks, Birdeye API and Santiment pull SOL price, volume, liquidity, whale transfers and sentiment into DuckDB. "
    "2) GPT-5-mini scores tokens 0-100, one-line reason each; RugCheck vetoes honeypots. "
    "3) Telegram alert only if score>=70, volume +50% in 24h, liquidity>=$500k; each alert carries entry, invalidation and size; dedupe token+signal 6h, quiet 00-06 UTC unless score>=90. "
    "4) Log decisions to Notion, review Fridays. On 429/missing data: backoff 3x, cached fallback, mark gaps unknown, page PagerDuty if two feeds die; cost cap $5/day."
)


def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("chars:", len(ENTRY_TEXT))
    print("bytes:", len(data))
    print("sha256:", digest)


if __name__ == "__main__":
    main()
