# Even-Square Sum

Reads space-separated integers from standard input and writes the sum of the
squares of the even integers as a single decimal number. Odd integers are
ignored; `0` and negative even integers count.

Parity is decided by each token's last digit, so odd values are skipped
without parsing them, and even values are summed with Python's exact
big integers — inputs with hundreds of thousands of numbers, each up to
1,000 digits, stay fast and exact.

Run it with Python 3.13:

```sh
printf '1 2 3 4\n' | python3 main.py
# 20
```

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Tienne0809/even-square-entry-dec20/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Tienne0809/even-square-entry-dec20/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
