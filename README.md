# Warm Shoes, Eye Contact

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/Muspinku/makefun-cat-warm-shoes/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/Muspinku/makefun-cat-warm-shoes/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3-yellow.svg)](https://www.python.org/)

One-line entry for the make.fun competition
**"The Funniest One-Line Excuse for Being Late Because Your Cat Sat on
Your Shoes"**.

The cat chose the warm shoes, held eye contact, and rejected every
appeal. The meeting, apparently, was optional.

## The excuse

> I was ready on time, but my cat sat on my warm shoes, held eye contact, and rejected every appeal; the meeting was apparently optional.

135 characters, one line, and no appeals process survived the eye contact.

## How it works

`main.py` validates the excuse (single line, UTF-8, 1–159 characters)
and writes it to `/output/entry.txt`, exactly as the competition
harness expects. When `/output` is unavailable (local testing), it
falls back to writing `entry.txt` next to the script.

## Run locally

```bash
python3 main.py
cat entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
