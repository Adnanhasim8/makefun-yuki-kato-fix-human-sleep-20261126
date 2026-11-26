[![make.fun · u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)
[![rank](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/Adnanhasim8/makefun-yuki-kato-fix-human-sleep-20261126/rank.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)
[![reward](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/Adnanhasim8/makefun-yuki-kato-fix-human-sleep-20261126/reward.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27?utm_source=github&utm_medium=readme&utm_campaign=u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)

# Fix Human Sleep: Funniest Patch Note

Entry for the make.fun competition
[u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27):
one line of patch notes announcing that human sleep has been fixed —
funny enough to laugh, plausible enough to sit in a real changelog.

The entry line (83 characters):

> Fixed: humans no longer wake at 3 a.m. to relive that embarrassing thing from 2014.

## How to run

Python 3.13 standard library only, no network at run time:

```sh
python3 main.py
```

This writes the single patch-note line to `/output/entry.txt`.
For local verification without touching `/output`, pass a private path:

```sh
python3 main.py --out /tmp/entry.txt
# or
MAKEFUN_OUTPUT_DIR=/tmp/my-out python3 main.py
```

The program asserts the gate before writing: exactly one line,
1–159 characters, non-empty.
