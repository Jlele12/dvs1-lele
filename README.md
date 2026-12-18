# dvs1-lele

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Jlele12/dvs1-lele/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Jlele12/dvs1-lele/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Fastest-Python entry for the make.fun bounty Divisor Sum Sprint: Fastest Python: read the case
from `/input/<id>.in`, factor every X exactly, write one `sigma(X)` line per
number to `/output/<id>.out`.

## How it works

Trial division by the sieved primes below 2^16, a deterministic seven-base
Miller-Rabin that decides every n < 2^64, an exact square/cube shortcut, and
Pollard-Brent rho with batched gcds over a fixed ladder of constants (a cycle
that closes without a factor restarts on the next constant). Answers are
memoised and written with Python big integers, so sums past 2^63 and 2^64
stay exact.

---

<sub>Entered on [make.fun](https://make.fun/?ref=x9f5mgjb&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
