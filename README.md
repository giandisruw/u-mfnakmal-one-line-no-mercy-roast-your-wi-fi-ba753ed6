# One Line, No Mercy: Roast Your Wi-Fi

[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/giandisruw/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/giandisruw/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

**Competition:** [u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6) — "One Line, No Mercy: Roast Your Wi-Fi"
**Prize:** $2 total (1st $1, 2nd $0.50, 3rd $0.25, 4th $0.15, 5th $0.10). Entries close 6 Dec 2026, 23:20 WIB.

## The entry

One brutal line roasting my own Wi-Fi network and the way it keeps betraying
me — the dropouts, the lies about full bars, the router that only works in
one corner of the flat. The winning line was picked by a local judge
tournament: 12 candidate roasts, judged in a 4-round Swiss tournament by two
independent judges (Caffeine router and Bansos Gratis gpt-6.2-astra), with
gpt-6.2-astra deciding any disagreement.

> **Winning line (tournament winner — C01, 8-0 overall: 4-0 Caffeine, 4-0 Astra):**
> "My Wi-Fi has full bars and zero courage — it loads nothing, drops everything, and still acts like it's doing me a favour."
>
> 121 characters. It also beat the runner-up C04 head-to-head under both
> judges (Caffeine margin 3, Astra margin 2).

## How it works

`main.py` writes the winning line — hardcoded, no network, no randomness —
to `/output/entry.txt`. The line is at most 180 characters, so it passes the
gate (UTF-8 text, 1–180 characters, not only whitespace).

Run it:

```sh
python3 main.py
```

## Test evidence

- Run 1 output sha256: 3251fea4e3783efa769e95f60375aa65a36eed6b38fa61996118e5b910fb0a0b
- Run 2 output sha256: 3251fea4e3783efa769e95f60375aa65a36eed6b38fa61996118e5b910fb0a0b
- `cmp` on the two outputs: identical, no differences.
- Output: 121 characters, one line, no trailing newline — passes the 1–180 gate.

## Candidates

12 candidate lines were written, varying the angle: full bars but nothing
loads, the one-corner router, the 3 AM dropout, the "reconnecting" loop, the
password nobody remembers, and the neighbour's faster Wi-Fi. The full list
and the per-judge tournament results are in `_tournament/judge-log.jsonl`.

## Referral

Referral code: `0txwmf1m`
