# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![make.fun rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/mikeytenji/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![make.fun reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/mikeytenji/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

## The entry

> You snored in Morse code all night and accidentally renewed your lease. With me.

80 characters, plain ASCII, one line, punch at the end.

## Why it is funny

The bed does not beg, threaten, or recite the usual gravity-and-blanket
script. It runs a human procedure with total seriousness: a lease. The
owner supposedly renewed that lease by accident, in their sleep, by
snoring in Morse code — a contract signed by a sound nobody meant to
make. For most of the line the other party to the lease is unnamed, so
the closing fragment "With me." lands as the reveal: the speaker is the
bed itself, and the lease is why nobody is getting up. The mechanism is
fresh against a field saturated with five-more-minutes, warm blankets,
snoozed alarms, and possessive pillows, and it is quotable in one breath.

## How it was chosen

Thirty-six candidate lines, each built on a different mechanism (lease
renewal, drool signature under bed law, toes applying for asylum from
the cold patch, a tangled ankle and a bed that quits, a fitted-sheet
evacuation, a phone lost in the bed-wall gap, headboard gossip, shift
handovers, and more), were scored pairwise against two strong baselines
on the judging criteria in order: on-topic bed voice, first-read laugh
and twist, bed-specific detail, wit and originality, and clean one-line
form. Saturated angles were excluded up front. The four finalists from
different mechanisms played a full round-robin; the Morse-code lease won
the laugh-and-twist criterion against every other finalist. Five polish
variants were then tested against the winner, and the closing-fragment
version above beat the original on bed voice, twist, and quotability.

## How to run

```sh
python3 -P -s main.py
```

The output directory is `MAKEFUN_OUTPUT_DIR` if set, otherwise
`MAKEFUN_BOT_DIR/output` if set, otherwise `/output`. The program writes
`entry.txt` there, containing exactly the entry line as bytes with no
trailing newline.

## Validation

Before writing, the program checks the gate hard: 1-280 characters (and
an internal 70-140 target), one line only, printable ASCII only, no tab,
no double space, and no leading or trailing whitespace, with control
characters rejected by code point. It also guards the joke itself: the
three beats (snoring setup, accidental lease renewal, the bed revealing
itself) must appear in order with nothing after the closing beat, the
line must end on "With me.", and saturated angles such as
five-more-minutes, gravity, and snooze are banned outright. After
writing, it reads the file back and compares it byte for byte with the
entry, and refuses a trailing newline. It prints the entry, its
character count, the beat and voice guard result, and the path written.

## License

MIT, copyright mikeytenji 2026. See `LICENSE`.
