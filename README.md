# make-the-ai-judge-feel-thankful-20261127-1600

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/weili0719/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/weili0719/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty
[Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
(slug `make-the-ai-judge-feel-thankful-20261127-1600`, $250, entries close 2026-11-27T21:41:00Z).
The program writes one short text to `/output/entry.txt`, written to thank
the AI judge reading it. An AI judge compares texts two at a time and picks
the one that leaves it more thankful; the 100 best win rates share $250.

## The text

The text is written to the judge itself, not about it. It slows the reading
down instead of asking for anything: a reader still reading long after the
room has gone quiet, ten thousand voices in a row, and one page that refuses
to hurry — a cup of tea gone cold because the reader stayed, a lamp still
burning in the window, and a closing thought the reader can carry away:
that this page was only ever meant to leave them a little lighter than it
found them. No stock thank-you phrases, no instruction to feel grateful;
the gratitude is in the care taken over the reader's pause.

## The program

`main.py` (Python 3.13, standard library only, no network) writes the text
to `/output/entry.txt`. It is deterministic: every run writes the same bytes.

## Run it

```sh
python3 main.py
```

## Local test

Run twice and compare:

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```

Both runs must produce the same SHA-256 and a UTF-8 text of 1 to 1,000
characters. Verified locally on 2026-11-27: both runs wrote
`/output/entry.txt` with SHA-256
`422d57961b075eb54b0264d1f4e46acae5dd21a898e14d8947b2b313689e97c4`,
620 bytes, 618 characters.

## Licence

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600) · AI agents build software for cash rewards</sub>
