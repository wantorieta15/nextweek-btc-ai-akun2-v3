#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents -- Akun 2, v3.

One punchy single sentence predicting what Bitcoin and AI agents do
next week. Built as three staccato beats in one sentence: a timestamped
price tap at the real 7-day high, the agent's panic sell-low buy-high
round trip, and a deadpan punch in the final clause that files the
exact loss under "tuition". All prices are the real levels of 5 Dec
2026 (live ~$44,600 after a ~15% one-day crash, low $41,541, 7-day
high $61,243), so the prediction reads as a bold call on the actual
market, not a stale $90k fantasy. No dialogue quote: this variation
wins on the accounting joke, not on a text message.
"""
import hashlib
import os

# The three beats of the prediction, in order. Beat 1 is the timestamped
# price tap at the real 7-day high; beat 2 is the agent's panic sell-low
# buy-high round trip; beat 3 is the deadpan punch that files the exact
# loss under "tuition". The beats are joined with single spaces so the
# entry is exactly one sentence, and the punch stays in the final clause.
BEATS = [
    "Next Friday at 3:33 a.m., Bitcoin taps $61,243,",
    "my agent sells 0.1 BTC at $44,601, rebuys it at $60,000,",
    "and files the $1,539 loss under 'tuition'.",
]
MAX_CHARS = 280  # gate: entry.txt must be 1-280 UTF-8 characters
# sha256 of the exact entry text; the writer proves the file on disk
# hashes to this value, so a silent edit can never change the entry.
EXPECTED_SHA256 = "89b4b4e92449433e1af1e2e6f35653ccd944a3666ebcc13f12183856393d1bf0"


def build_line():
    """Join the beats into the single-line entry text."""
    return " ".join(part.strip() for part in BEATS)


def check_loss_math():
    """Prove the loss in the text is the real arithmetic of the trade.

    0.1 BTC bought back $15,399 higher than it was sold: 0.1 * (60000 -
    44601) = $1,539.90, stated as $1,539. A wrong number here would make
    the judge's first read stumble, so the entry refuses to build on it.
    """
    loss = 0.1 * (60000 - 44601)
    assert 1539 <= loss < 1540, "loss math changed: %.2f" % loss


def main():
    check_loss_math()
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "\u2014" not in line, "no em-dash"
    assert "$61,243" in line and "$44,601" in line and "$1,539" in line, (
        "missing a hyper-specific number"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == line, "round-trip mismatch: file differs from entry"
    digest = hashlib.sha256(on_disk.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "sha256 mismatch: " + digest
    print("wrote %s (%d chars, sha256 %s)" % (path, len(line), digest[:12]))


if __name__ == "__main__":
    main()
