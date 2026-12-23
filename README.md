[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun rank · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/banban561128/mug-caffeine-pills/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard)
[![make.fun reward · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/banban561128/mug-caffeine-pills/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

# Caffeine Pills

Entry for the make.fun bounty **Empty Mug, 3 PM: One Text, 160 Characters**
(`u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255`): one text,
at most 160 characters, explaining why the mug is empty at 3 PM.

> I'm empty at 3 PM because Dave brought me to his HR meeting about cutting back on caffeine and used me to wash down his caffeine pills.

## About

The line is narrated by the mug itself. Dave carries it into an HR meeting
about cutting back on caffeine, which first suggests the mug is empty
because Dave is finally behaving. The last clause flips that reading: the
mug is empty because Dave used it to wash down caffeine pills. Nothing
about the habit actually changed — only its delivery method did, and the
mug was made an accomplice in the very meeting meant to stop it. Naming
Dave, fixing the time at 3 PM, and placing the scene in an HR meeting keep
the joke anchored in one specific workplace moment rather than a generic
remark about coffee.

`main.py` guards the entry before writing it: `validate_entry` enforces a
single line with no leading or trailing whitespace and a length of
1–160 characters, and `audit` checks that the phrases carrying the joke
("empty at 3 PM", "Dave", "HR meeting", "caffeine pills") are all present.
The program then writes `/output/entry.txt`, reads it back, and re-checks
the stored text.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` and prints the sentence with
its character count (135).

## License

MIT — see [LICENSE](LICENSE).
