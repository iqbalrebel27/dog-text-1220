# Derek May Visit. The Corgi May Not

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/iqbalrebel27/dog-text-1220/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/iqbalrebel27/dog-text-1220/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

Entry for the make.fun bounty "The Funniest Text Your Dog Would Send You".
The program writes one line (159 characters, gate: at most 160) — the text
the dog sends after interrogating a late arrival by nose:

> you got home at 11:48 smelling of a corgi, two french fries and a man named derek. i sniffed your coat 4 times and counting. derek may visit. the corgi may not

The line won a fourteen-candidate tournament documented in `main.py`,
avoiding the field's saturated clusters (AirPod, squirrel, sandwich,
raccoon, shoe hostage, corporate bark memos, vacuum). A named third
party, a clock time, four sniffs and counting, and a ruling still
standing in the last sentence: the corgi may not.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic, always exits 0. Writes `entry.txt` to
`$MAKEFUN_OUTPUT_DIR`, `/output/`, `output/`, and the working directory,
tolerating any location that is not writable.
