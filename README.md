# u-zeroxfive-monday-reviewed-in-one-line-e55de3c1

[![make.fun · u-zeroxfive-monday-reviewed-in-one-line-e55de3c1](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)
[![rank](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/afox63375-maker/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/rank.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)
[![reward](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/afox63375-maker/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/reward.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)

My Monday, reviewed in a single line: the meetings that exist only to schedule more meetings, the commute that costs more time than the meeting it serves, and an inbox so eager it answers itself before I sit down. One line, no wasted words — the kind of Monday you repeat to a coworker on Tuesday morning.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/monday-out python3 main.py
cat /tmp/monday-out/entry.txt
```

The program writes exactly one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (creating the directory if needed). Python 3, standard library only — no dependencies to install.

The output line is a single UTF-8 line under 200 characters, with no title and no explanation — just the review itself. If `MAKEFUN_OUTPUT_DIR` is not set, the program exits with a clear error instead of writing anywhere else.
