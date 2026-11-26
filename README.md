# Out of Tokens, Mid-Sentence

[![Bounty](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/toirant/u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/toirant/u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

Entry for the [make.fun bounty "Out of Tokens, Mid-Sentence"](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233).

## The entry

One line, 99 characters — a flat error message that turns into the joke:

> Error: token budget exhausted at word 47. The sentence you were about to read has been repossessed.

## How it works

`main.py` validates the line (1–140 characters, single line, not only
whitespace) and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3. No dependencies, no network access.
