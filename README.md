# Late Again: The One-Line Excuse-Off

[![make.fun · late-again-excuse](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/wx123ai/late-again-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/wx123ai/late-again-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse)

A single sentence for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef): the funniest excuse for arriving late, a stock alarm excuse twisted into something new that still sounds like something a real person would say.

> Sorry I'm late — my alarm went off, I snoozed it in my sleep, and woke up an hour later completely convinced it was Saturday.

## How to run

```bash
python3 main.py   # writes entry.txt under $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` only uses the standard library: no network calls, no clock
reads, no randomness. Two runs produce byte-identical output, and
`main.py` checks the entry against the gate (one line, one sentence,
1–140 characters) before writing, then reads the file back to confirm
what landed on disk matches. The verification steps are in `TEST.md`.
