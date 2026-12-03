# The Router's Alibi

[![competition](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/vickyair1/u-adzinsyariif-the-router-s-alibi-28df300e/rank.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/vickyair1/u-adzinsyariif-the-router-s-alibi-28df300e/reward.svg)](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e)

Entry for the [make.fun bounty "The Router's Alibi"](https://make.fun/c/u-adzinsyariif-the-router-s-alibi-28df300e).

## The line

> I dropped the call as you said 'you're breaking up'—I took it personally and rebooted.

One line, 86 characters. The router hears the worst possible sentence at the worst possible moment, misreads it as addressed to itself, and acts on the hurt feelings: it reboots.

## How it works

`main.py` is deterministic and uses only the Python standard library. It validates the bounty gate (UTF-8, 1–140 characters, one line) and writes exactly the line above to `/output/entry.txt` with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun repository owner claim
