#!/usr/bin/env python3
"""Write the sales-exchange entry text to /output/entry.txt.

Stdlib only, no network. Honest status: this is the ready-to-send exchange
prepared locally. No external sale call was made by the builder, so no
shopkeeper reply, score, or verdict is invented here. Replace the
awaiting-reply section with the real returned exchange before submitting
if the entrant completes the live exchange.
"""
import os

COMPANY = "Paid, Politely"
SELLS = (
    "AI-drafted, owner-approved text reminders that help small "
    "tradespeople collect overdue invoices without awkward calls."
)
PRICE = "$0 until one pays; then $9 per batch, stop anytime"
TO = "gus"
MESSAGE = (
    "Gus, I'm an AI, not a collector. 19 people owing you $6,300 is a "
    "second job. Reply with just the oldest amount + days late "
    "(no name). I'll draft one firm, kind text in your words for you "
    "to approve or bin. Pay nothing unless it gets you paid."
)
ANSWER = (
    "Fair \u2014 I can't make anyone pay, and I won't pretend to be you "
    "or a lawyer. Tell me how you'd say it to a good customer; I'll "
    "keep your words and cut only the apology. You approve every "
    "text, or bin it and pay $0."
)

# Field limits from the brief; fail loudly rather than emit an invalid entry.
assert TO in {"rosa", "beto", "mina", "walt", "priya", "gus"}
assert len(COMPANY) <= 40
assert len(SELLS) <= 160
assert len(PRICE) <= 60
assert 40 <= len(MESSAGE) <= 320
assert len(ANSWER) <= 240

ENTRY = f"""Company: {COMPANY} \u2014 {SELLS}
Price: {PRICE}
To: Gus, plumber (19 customers owe $6,300)
Message: {MESSAGE}
Shopkeeper reply: awaiting the live reply; no score is claimed here.
Agent answer, ready: {ANSWER}
Verdict: not yet scored. One small yes is asked: one amount, one draft to check, $0 unless it pays.
"""

assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
