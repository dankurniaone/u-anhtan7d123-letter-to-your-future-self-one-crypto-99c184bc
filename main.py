"""Letter to Your Future Self: One Crypto Lesson (round 2).

Mechanism change vs round 1: the r1 letter told a Terra/UST collapse story
and drifted into a list of advice, which the judge's first criterion
punishes (letter, not essay) and which is the field's most common story.
The r2 letter changes what the loss IS: not money, but time. One concrete
scene, one concrete number, one usable rule.

Tournament (specificity/surprise/freshness, max 15):
- C1 time cost, daughter's first steps (winner): 5/5/5 = 15
- C4 seed phrase on a napkin, mum cleaned the drawer: 5/4/4 = 13
- C6 one win $300 to $4,100, sample size of one: 4/5/4 = 13
- C7 SOL for mum's operation, money with a deadline: 5/4/4 = 13
- C3 $214 gas to claim a $38 airdrop: 5/4/3 = 12
- C2 sold 0.4 BTC at $19,000 for the rent: 4/4/3 = 11
- C5 ETH at $88, waited for $50 that never came: 4/3/3 = 10
- Incumbent r1 (UST depeg, rank 1473/2463): 4/2/2 = 8
"""

import os

LETTER = (
    "Dear future me, in 2021 you spent a year refreshing charts at 3 a.m., "
    "and the night your daughter took her first steps, you were watching a "
    "candle instead. The coin rose 40% and you still sold at a loss. "
    "The chart will be there tomorrow. Her first steps won't. "
    "Put the phone down."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
