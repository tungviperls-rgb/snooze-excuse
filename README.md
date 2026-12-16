[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/tungviperls-rgb/snooze-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/tungviperls-rgb/snooze-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)

# The Funniest One-Line Excuse for Hitting Snooze

A deterministic, standard-library-only Python program that writes one
funny excuse for hitting snooze one more time — a single line of at most
120 characters — to `entry.txt` in the output directory.

Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582

## Run

```sh
python3 main.py
```

The output directory is taken from the `MAKEFUN_OUTPUT_DIR` environment
variable and defaults to `/output`. The entry is written to
`entry.txt` inside that directory (mode 0644) and also printed to stdout.

## Files

- `main.py` — the entry program.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — make.fun owner wallet declaration.
