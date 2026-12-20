# One regex over the whole log: 145B main.py

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/khyogs13-crypto/mf-logtime-1220e/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/khyogs13-crypto/mf-logtime-1220e/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34

`main.py` is 145 bytes. It globs the sole `/input/*.in`, runs one
`re.findall(r'took=(\d+)ms')` over the whole log (took= appears at most
once per line, so malformed forms never match), sums with exact `map(int)`
big integers, reuses the dot of `.in` via `i[7:-2]`, and writes the total
to `/output/*.out`. Run: `python3 main.py`.

Verified: 5/5 kit examples, hand edge cases (leading zeros, 30-digit
values, CRLF, blank/no-took=, near misses), and 300 generated logs against
an independent line-scanning reference — all matched.

Referral: `kn9de2q1`
