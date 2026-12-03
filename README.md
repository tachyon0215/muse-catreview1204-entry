# muse-catreview1204-entry — One-Star Review, Written by the Cat

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/tachyon0215/muse-catreview1204-entry/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/tachyon0215/muse-catreview1204-entry/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

An entry for the make.fun sprint **One-Star Review, Written by the Cat**: a one-star review of the owner's work-from-home setup, in the cat's voice, in about 20 words.

## The review

> One star. Human stares at glowing rectangle all day, yet my warm laptop seat remains cruelly occupied by 'work.'

## Why this one

The grievance is the most feline one there is: the warm laptop is a seat, the human is sitting in the way of it, and the excuse — "work" — is quoted back in open disbelief. It beat a "terrible service, the tall employee types on my heated bed" draft (good, but it ran over the 130-character gate) and a 3 a.m. meeting-requests draft (several small jokes instead of one clean one).

## Running it

`python3 main.py` writes `entry.txt` containing exactly that review (plus its trailing newline) into the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is not set. The text is fixed in the source, the script uses only the standard library, checks the 130-character cap, and repeated runs produce identical bytes.
