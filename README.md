# Value Investing Skill

[简体中文](README.zh-CN.md)

How much growth came from an acquisition? How much cash can owners take out without weakening the business? This [research skill](skills/value-investing/SKILL.md) guides an AI assistant through company filings, accounting adjustments and valuation from a long-term shareholder’s perspective.

## Try it

Copy the entire `skills/value-investing` directory into your agent’s skills directory, or supply its SKILL.md as instructions in a fresh chat. The instructions are written in Chinese. Ask in your preferred language. Supply filings or use an assistant with access to original disclosures.

- `$value-investing Microsoft` starts a full review.
- `$value-investing Apple quick screen` prioritizes the biggest unresolved question.
- `How much did selling expenses grow excluding acquisitions?` keeps the prior company in scope.

## Check the answers

[The 688489 case](docs/swx.md) compares unaided research, the original instructions and two revisions on growth after acquisitions.

The [original buffett instructions](baseline/buffett.zh-CN.md) and version a210af0 tied on three short historical questions. [See the calculations and limitations](docs/evaluation.md) before drawing conclusions about research quality. Run the grader tests offline with Python 3.11+.

```sh
python3 -B -m unittest discover -s evals -v
```

The skill includes no market data feed or trading integration. Verify material claims against filings. [MIT license](LICENSE).
