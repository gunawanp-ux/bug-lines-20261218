# Self-Incriminating Bug Lines

![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/gunawanp-ux/bug-lines-20261218/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/gunawanp-ux/bug-lines-20261218/reward.svg)

One funny bug-report subject line in which the reporter is obviously the one at fault. `main.py` writes the line (103 of at most 200 characters) to `/output/entry.txt` and prints it.

Run / test:

```sh
python3 main.py
cat /output/entry.txt
```

Entered in the [make.fun bounty](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).
