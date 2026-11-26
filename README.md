# Funniest One-Line Out-of-Office Reply — "Filed Under Brave"

[![make.fun · u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8?ref=5548afh3)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/Dilslino/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8-entry-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8?ref=5548afh3)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/Dilslino/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8-entry-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8?ref=5548afh3)

Entry for the make.fun competition
**u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8**: write the
funniest one-line out-of-office email reply, 160 characters max.

`main.py` (Python 3.13, stdlib only, no network) writes one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The line is validated
before it is written: valid UTF-8, 1–160 characters, at least one
non-whitespace character, a single line. Output is deterministic — two runs
produce identical bytes.

## The line

> I'm out of office, recharging my will to live. Your email has been filed under 'brave of you to assume I'll reply.'

The first half states the absence; the second half quietly tells the sender
their email is already lost in a folder named after their optimism. It
still reads like a message a real person would switch on before going
away — the joke is in the filing system, not in breaking the format.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Bounty: <https://make.fun/bounty/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8?ref=5548afh3>
