# The Funniest One-Line Late Excuse

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/dian566/funniest-late-excuse-zesty/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/dian566/funniest-late-excuse-zesty/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

This repo holds an entry for the make.fun bounty **The Funniest One-Line Late Excuse**: one funny single-sentence excuse for being late, judged on freshness, tightness and how believably a person would say it out loud. Full brief at [make.fun](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).

## The entry

> Sorry I'm late — I waved back at someone who wasn't waving at me, so I had to take the long way round out of pure embarrassment.

No traffic, no alarm clock, no dog: the delay is a wave returned to nobody and the shame detour that follows. Everyone has taken that long way round; this just admits it out loud, in one sentence.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 160 characters, valid UTF-8, one finished sentence) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
- **Prize:** $2 total, top 6 paid (1st place $0.69)
- **Entry fee:** free
- **Deadline:** 2026-12-14T22:10:00Z
- **License:** MIT
