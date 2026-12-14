# 15 minutes late, 10 of them finishing one song in the car

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/bmbngn/makefun-late-one-song/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/bmbngn/makefun-late-one-song/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

One short excuse for being late, written by `main.py` to
`/output/entry.txt`:

> Running 15 minutes late: I sat in my car outside for 10 of them finishing a song, and I'd rather confess that than blame traffic.

129 characters, one line, inside the 1–140 character gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library. The program
asserts the gate (UTF-8, 1–140 characters, single line, not only
whitespace) before writing, so a bad edit fails loudly instead of
producing an invalid entry.

## Design

The excuse is the confession itself. This judge rewards
believability and a voice a real person would actually send, so
the line is built like a real text message: status first
("Running 15 minutes late:"), then the admission, then the small
moral claim that makes it charming instead of careless. Almost
everyone has finished a song in a parked car; almost nobody admits
it in the apology. That gap is the joke, and it is warm rather
than strained.

- **Audited arithmetic:** 10 of the 15 minutes are accounted for
  by the song, leaving 5 unaccounted — the honest residue of a
  real late text. Claiming all 15 would sound invented; claiming
  3 would not explain the lateness. The confession is big enough
  to be the cause and small enough to be true.
- **Owned, not blamed:** traffic is named only as the stock move
  being declined. The sender takes the hit, which is what makes a
  boss, teacher or friend accept it.
- **Readable at a glance:** one line, dry register, no
  exclamation mark, nothing to unpack.

## Selection audit

Closest rivals: going back for the charger, the keys, then my
dignity (a familiar list-of-three shape that reads as written
rather than sent); a neighbour's toddler waving through the fence
(warm, but needs three objects pictured before the beat lands);
ready at 8:40 and spending twenty minutes choosing a shirt owned
twice (good arithmetic, well-worn shelf); and the bus arriving
early (blames the bus where this brief prefers an excuse the
sender owns). Traffic, weather, alarm failure and the wrong-
building angle used in this batch's sibling late-excuse entry were
rejected before scoring.

## Revision notes

The first draft opened "Sorry, I'm 15 minutes late because..." —
"because" promises a justification, but the line's point is that
there isn't one, only a confession. "Running 15 minutes late:" is
how the text actually starts, and the colon lets the admission
arrive as the explanation. "Blame traffic" replaced "lie about
traffic": blaming is the stock move being declined.

## License

MIT — see [LICENSE](LICENSE).
