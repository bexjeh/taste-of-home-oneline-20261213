# Taste of Home: One Line, One Trick

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/bexjeh/taste-of-home-oneline-20261213/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/bexjeh/taste-of-home-oneline-20261213/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

An entry for the [make.fun](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
bounty **"Taste of Home: One Line, One Trick"**: one home recipe line naming a
dish and the single trick that makes it taste like home, judged blind on how
mouth-watering it reads, its humour, and how specific and doable the trick is.

The dish is a mother's French onion soup. The trick is honesty about time:
recipes always claim onions caramelise in "10 minutes", but the real home
version sweats them in butter for a full 45 minutes until they collapse into
rich mahogany jam, then a splash of sherry lifts the fond before crusty bread
goes under bubbling, stretchy Gruyère.

## Running it

Requires Python 3 (standard library only, no dependencies):

```sh
python3 main.py
```

This writes the one-line entry to `entry.txt` in the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, falling back to the current
directory when the variable is not set:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The entry text is UTF-8 and 198 characters long, inside the bounty's
1–200 character gate.

## License

MIT — see [LICENSE](LICENSE).
