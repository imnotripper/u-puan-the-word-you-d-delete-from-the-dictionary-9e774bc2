[![make.fun · u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)
[![rank](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/imnotripper/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/rank.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)
[![reward](https://make.fun/badge/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/imnotripper/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2/reward.svg)](https://make.fun/bounty/u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2?utm_source=github&utm_medium=readme&utm_campaign=u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2)

# The Word You'd Delete From the Dictionary

The one word to erase from the dictionary forever.

> should

Delete the word of obligation and nobody can ever "should" you again — every
guilt trip, lecture and "you should have" evaporates with it.

## How to run

```sh
python3 main.py
```

This writes the word to `/output/entry.txt` (creating `/output` if needed). The file contains exactly the word: one real word, spelled correctly, UTF-8, 6 characters — inside the 1–77 character gate, with no trailing newline and nothing added around it.

Verify it byte-exact:

```sh
python3 main.py && wc -c /output/entry.txt && cat /output/entry.txt
```

Expected: `6 /output/entry.txt` and the word `should` with nothing after it.

## How it was chosen

Ten candidate words were written and duelled pairwise against the judge brief (funny at first sight, humour from the word itself, fresh pick, exact). See [CANDIDATES.md](CANDIDATES.md) for the full list and the winner's rationale.
