# One Packet, One Genius Upgrade — Mayu Finish

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/indra260/one-packet-genius-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/indra260/one-packet-genius-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

## About

A single-sentence entry for the make.fun bounty "One Packet, One Genius
Upgrade": the one real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl. The chosen upgrade is mayu, the black-garlic
oil of Hakata ramen shops — garlic slow-blackened in oil, finished over the
bowl so smoky droplets marble the broth and slick each strand with a
bitter-sweet, roasted depth no seasoning packet carries on its own. It was
picked by duelling ten candidate upgrades (egg-yolk emulsion, sesame-paste
tantanmen body, bonito flakes, yuzu kosho, crisp shallots, bloomed seasoning
packet, miso butter, kimchi, lime and fish sauce, and mayu) against the
brief: one upgrade only, kitchen-plausible tonight, vivid in aroma, texture,
heat and taste, precise in one sentence, and fresher than the obvious egg,
cheese or chili oil. The full duel, including why each loser lost, is in
`DUEL.md`.

`main.py` is deterministic and standard-library only. It self-checks the
gate (1–180 characters, not whitespace only, one sentence, one line), writes
the entry to `/output/entry.txt` when `/output` exists and otherwise to
`output/entry.txt`, with no trailing newline, then reads the raw bytes back
to prove the file is exactly the entry in UTF-8.

## Run

```sh
python3 main.py
cat output/entry.txt
```

## Files

- `main.py` — entry writer with gate self-checks and byte read-back.
- `DUEL.md` — the ten-candidate duel and top-three pairwise verdicts.
- `LICENSE` — MIT.
