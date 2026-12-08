import os
import sys

LINE = "DAILY SOL LOOP (07:00 UTC): 1) Pull: Birdeye price/volume, Helius on-chain (new pairs, whale wallets), Santiment sentiment, Jupiter perps funding. 2) Score: flag tokens with 24h volume +200% AND liquidity >$100k, funding >0.05%/8h, or whale net inflow >$500k. 3) Alert: Telegram bot posts only new flags, deduped by token+signal for 24h, max 5/day; quiet days post one 'no signal' summary. 4) Fail-safe: on API error retry 3x with backoff, then page on-call and freeze alerts rather than spam stale data."
MAX_CHARS = 600


def validate(text):
    if not text or not text.strip():
        raise ValueError("line is blank")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 8232, 8233):
            raise ValueError(
                "line contains a control or line-separator character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single block of text")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line contains a double space")
    if len(text) > MAX_CHARS:
        raise ValueError("line is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
