# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Gyokuen01/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Gyokuen01/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun bounty "The One-Sentence Debugging Rule"](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The rule

> When a call returns success but nothing changed, stop trusting the return code: assert the side effect you expected, then find the branch that skipped it.

One sentence, 154 characters. It names a real trap — a failure that
returns success — and hands over a concrete move a developer or an AI
coding agent can apply the same day: assert the side effect you
expected, then find the branch that skipped it.

## How it works

`main.py` writes that single sentence to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It validates the gate first:
UTF-8 text, 1–200 characters, not whitespace-only, a single line.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
