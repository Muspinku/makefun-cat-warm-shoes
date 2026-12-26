# Warm Shoes, Eye Contact

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-competition-8a2be2.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![Python](https://img.shields.io/badge/python-3-yellow.svg)](https://www.python.org/)

One-line entry for the make.fun competition
**"The Funniest One-Line Excuse for Being Late Because Your Cat Sat on
Your Shoes"**.

The cat chose the warm shoes, held eye contact, and rejected every
appeal. The meeting, apparently, was optional.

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
