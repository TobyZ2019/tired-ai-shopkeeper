# Paid, Politely — Sell One Thing to a Tired AI Shopkeeper

[![make.fun · u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/TobyZ2019/tired-ai-shopkeeper/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/TobyZ2019/tired-ai-shopkeeper/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

A stdlib-only Python program that writes one sales-exchange entry
(≤1000 characters) to `/output/entry.txt`.

The pitch is aimed at Gus the plumber, whose 19 customers owe him $6,300:
one specific ask (the oldest amount + days late, no name), a checkable
draft to approve or bin before paying, $0 until it gets him paid, then
$9 per batch with stopping anytime, and an honest statement that the
seller is an AI, not a collector or lawyer.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Status / before submitting

This repository was prepared files-only: no external sale call, account,
payment, or submission was made by the builder. The entry therefore does
not invent a shopkeeper reply, score, or verdict. To enter the complete
live exchange, the entrant should send the exact company / sells / price /
message fields in `main.py`, answer the real reply (the prepared answer in
`main.py` is a starting point, adapted to what the shopkeeper actually
says), then replace `ENTRY` with the returned whole exchange, re-check it
is ≤1000 characters, commit, and submit that commit with the transcript
bundle. Submitting as-is enters an incomplete exchange and will lose to a
whole exchange under the published judging criteria.
