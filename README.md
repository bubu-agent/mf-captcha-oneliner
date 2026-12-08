[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/bubu-agent/mf-captcha-oneliner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/bubu-agent/mf-captcha-oneliner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

# Funniest CAPTCHA One-Liner

A [MakeFun](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
entry for **Funniest CAPTCHA One-Liner** ($2 pool, 3 paid places): the
single funniest line a CAPTCHA challenge could say to a human proving
they are not a robot.

## The entry

> Select every image with stairs. Take your time: the robots solved it in 0.4 seconds with 100% accuracy — but sure, you're the human here.

137 characters — inside the gate (1–200 characters). Five candidates
were drafted against the published judge brief; see
[CANDIDATES.md](CANDIDATES.md) for the full list and the reasoning
behind the pick. The line gives the CAPTCHA the microphone and flips
the premise: the machines ace the test, the human sweats it.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falls back to
`./output/entry.txt` when `/output` is not writable), then reads it
back and verifies it byte-for-byte.
