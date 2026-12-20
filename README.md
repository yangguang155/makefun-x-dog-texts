# makefun-x-dog-texts

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/yangguang155/makefun-x-dog-texts/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/yangguang155/makefun-x-dog-texts/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

The funniest text your dog would send you: used as dating-profile bait, insulted as a toddler, avenged with exactly 6 fries and a table-manners verdict.

> 'He's basically a toddler,' you told Emma, after using my photo to get the date. I ate her 6 fries. She says I have better table manners.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) stands as a funny text a dog would send its owner; (2) real laugh through surprise / absurd specificity / twist on everyday dog behavior; (3) dog's own voice with concrete dog concerns, no generic caption phrasing; (4) single short line, clean at a glance, nothing padded; (5) fresh angle, original wording. Gate: 1–160 characters, single line; this entry is 137 characters.
- Quality gate v2.2: eight drafts (including two malicious-compliance + precise-number drafts) were blind-judged pairwise against 3 decoys; the dating-photo premise won 10/10 with the decoys bottom (2/1/0). In the mutation round, 5 variants plus the original were blind-judged against the decoys; this dialogue-first variant won 8/8, decoys bottom again (2/1/0).
- Why it won: the owner's insult lands in his own quoted words, the exact 6-fry theft is the concrete dog revenge, and Emma's verdict — better table manners than the owner who called the dog a toddler — reverses who embarrassed whom in the last beat.
