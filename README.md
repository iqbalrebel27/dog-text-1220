# Greg the Raccoon Pays No Rent

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/iqbalrebel27/dog-text-1220/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/iqbalrebel27/dog-text-1220/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

Entry for the make.fun bounty "The Funniest Text Your Dog Would Send You".
The program writes one line (157 characters, gate: at most 160) — the text
the dog sends after guarding the house from safely behind the window:

> you left at 8:03 and greg the raccoon opened our trash like he pays rent here. i guarded the window for 40 minutes. greg has the chicken bones. i did my best

The line won a fourteen-candidate tournament documented in `main.py`,
avoiding the field's saturated clusters (shoe hostage, cheese, corporate
bark memos, vacuum, squirrel). A named raccoon, a clock time, forty
minutes of window-guarding, and a consequence still standing: the bones
are gone.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic, always exits 0. Writes `entry.txt` to
`$MAKEFUN_OUTPUT_DIR`, `/output/`, `output/`, and the working directory,
tolerating any location that is not writable.
