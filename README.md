# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/laowu199377/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/laowu199377/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that surprises: the birthday paradox, computed exactly.
In a room of just 23 strangers, two of them share a birthday more often
than not.

```python
print(f"23 strangers share a birthday with probability {1-__import__('math').prod(1-i/365 for i in range(23)):.1%}")
```

Running it prints:

```
23 strangers share a birthday with probability 50.7%
```

The trick is `math.prod` over `(1 - i/365)` for `i` in `0..22`: the
probability that all 23 birthdays are different is the product of each
newcomer dodging every birthday already taken. One minus that product is
the chance of a match — and it crosses 50% at just 23 people. The line
is 116 characters, inside the competition's 1–500 character gate, and it
runs as written with nothing but the standard library.

## Run

```sh
python3 main.py
```

`main.py` (stdlib only) writes the entry line to `/output/entry.txt`
(`OUTPUT_DIR` overrides the output directory).

Referral: golden-panda-13-3529
