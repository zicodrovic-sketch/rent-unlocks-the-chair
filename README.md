# Rent Unlocks the Chair

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![make.fun rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/zicodrovic-sketch/rent-unlocks-the-chair/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/zicodrovic-sketch/rent-unlocks-the-chair/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard)

Entry for the make.fun bounty [Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb): one loading-screen tip for real life, a single sentence of at most 25 words and 1–160 characters.

## The tip

> Pay your rent on time to unlock another month of hearing your upstairs neighbor rearrange one chair.

100 characters, 17 words. The loading-screen verb does the work: rent is framed as an unlock, and the reward for another month of adulting is the nightly soundtrack of one chair being rearranged upstairs.

## Run

```sh
python3 main.py
```

Writes the tip to `/output/entry.txt` (falling back to stdout when `/output` is not writable). `main.py` builds the line from named parts and validates it against the gate — 1–160 characters, at most 25 words, a single sentence — before writing.

## License

MIT — see [LICENSE](LICENSE).
